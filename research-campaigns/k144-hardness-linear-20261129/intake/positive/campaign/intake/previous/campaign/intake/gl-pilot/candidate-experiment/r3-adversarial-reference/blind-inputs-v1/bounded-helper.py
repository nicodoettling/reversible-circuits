"""Bounded local jobs, not a sandbox.

RLIMIT_AS is a *per-process virtual address-space* limit, not an RSS or an
aggregate process-tree limit. The attempt adapter supplies aggregate cgroup
memory containment. Linux subreaping is used in a separate supervisor so even
double-forked/setsid descendants are cleaned without reaping the caller's jobs.
"""

from __future__ import annotations

import argparse
import ctypes
import json
import math
import os
from pathlib import Path
import resource
import selectors
import signal
import subprocess
import sys
import time

DEFAULT_MEMORY = 16 * 1024**3


class BoundedError(RuntimeError):
    """Base error for bounded-job admission, resource or supervision failures."""


class AdmissionError(BoundedError):
    """The job was rejected before any child command was launched."""


class OutputLimitError(BoundedError):
    """Captured output exceeded its budget; all descendants were cleaned."""


OUTPUT_LIMIT_EXIT = 123


def _positive(value: float, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive")


def run_bounded(argv, *, timeout, memory_bytes=DEFAULT_MEMORY, cwd=None, env=None,
                input=None, max_output_bytes=1024 * 1024):
    """Run an argv (never a shell), then kill/reap *all* job descendants.

    Returns CompletedProcess[str]. TimeoutExpired and OutputLimitError require
    confirmed cleanup; BoundedError takes precedence if cleanup is unconfirmed.
    Linux /proc and prctl are required. Output is bounded across both streams.
    """
    _positive(timeout, "timeout")
    for value, name in ((memory_bytes, "memory_bytes"), (max_output_bytes, "max_output_bytes")):
        _positive(value, name)
        if not isinstance(value, int):
            raise ValueError(f"{name} must be an integer")
    if isinstance(argv, (str, bytes)) or not argv or any(not isinstance(a, str) or "\0" in a for a in argv):
        raise ValueError("argv must be a nonempty sequence of strings")
    if input is not None and not isinstance(input, str):
        raise ValueError("input must be text")
    if (sys.platform != "linux" or not Path("/proc/self/task").is_dir()
            or not hasattr(os, "pidfd_open") or not hasattr(signal, "pidfd_send_signal")):
        raise BoundedError("bounded descendant supervision requires Linux /proc and pidfds")
    request = {"argv": list(argv), "timeout": timeout, "memory_bytes": memory_bytes,
               "cwd": str(cwd) if cwd is not None else None, "env": env,
               "input": input, "max_output_bytes": max_output_bytes, "parent": os.getpid()}
    process = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "_supervise"],
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               text=True, start_new_session=True)
    try:
        output, _ = process.communicate(json.dumps(request), timeout=timeout + 12)
    except BaseException:
        # The supervisor handles TERM by cleaning adopted descendants. Never
        # silently call a process-group kill proof of cleanup of setsid children.
        process.send_signal(signal.SIGTERM)
        try:
            process.communicate(timeout=7)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.communicate()
            raise BoundedError("supervisor unresponsive; descendant cleanup unconfirmed") from None
        raise
    try:
        result = json.loads(output)
    except (ValueError, TypeError):
        raise BoundedError("supervisor did not return a valid cleanup receipt") from None
    if process.returncode or result.get("clean") is not True:
        raise BoundedError("bounded job cleanup could not be confirmed")
    if result.get("error"):
        raise BoundedError("bounded job setup failed")
    if result["reason"] == "timeout":
        raise subprocess.TimeoutExpired(list(argv), timeout, output=result["stdout"], stderr=result["stderr"])
    if result["reason"] == "output-limit":
        raise OutputLimitError("bounded job output limit exceeded; descendants cleaned")
    if result["reason"] != "completed":
        raise BoundedError("bounded job interrupted; descendants cleaned")
    return subprocess.CompletedProcess(list(argv), result["returncode"], result["stdout"], result["stderr"])


def _children(pid):
    try:
        return [int(n) for n in Path(f"/proc/{pid}/task/{pid}/children").read_text().split()]
    except FileNotFoundError:
        return []


def _descendants():
    found, pending = set(), _children(os.getpid())
    while pending:
        pid = pending.pop()
        if pid not in found:
            found.add(pid)
            pending.extend(_children(pid))
    return found


def _kill(pid):
    # A pidfd pins identity across PID reuse. This supervisor owns every PID it
    # discovers, and does not reap until after sending signals.
    try:
        fd = os.pidfd_open(pid)
    except ProcessLookupError:
        return
    try:
        # A descendant may have exited and been reaped by its own parent since
        # enumeration. Check ancestry after pinning so a recycled, unrelated PID
        # is never targeted by this supervisor.
        current, visited = pid, set()
        while current not in {0, os.getpid()} and current not in visited:
            visited.add(current)
            try:
                current = int(Path(f"/proc/{current}/stat").read_text().rsplit(")", 1)[1].split()[1])
            except FileNotFoundError:
                return
        if current == os.getpid():
            try:
                signal.pidfd_send_signal(fd, signal.SIGKILL)
            except ProcessLookupError:
                pass
    finally:
        os.close(fd)


def _reap():
    while True:
        try:
            pid, _ = os.waitpid(-1, os.WNOHANG)
        except ChildProcessError:
            return
        if not pid:
            return


def _cleanup():
    until = time.monotonic() + 5
    while True:
        for pid in _descendants():
            _kill(pid)
        _reap()
        if not _children(os.getpid()):
            return True
        if time.monotonic() >= until:
            return False
        time.sleep(.01)


def _supervise():
    request = json.load(sys.stdin)
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.prctl(36, 1, 0, 0, 0) != 0 or libc.prctl(1, signal.SIGTERM, 0, 0, 0) != 0:
        raise BoundedError("prctl supervision unavailable")
    interrupted = False

    def stop(_signal, _frame):
        nonlocal interrupted
        interrupted = True

    for number in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(number, stop)
    if os.getppid() != request["parent"]:
        interrupted = True
    result = {"stdout": "", "stderr": "", "reason": "interrupted", "returncode": -1}
    process = None
    streams = {"stdout": bytearray(), "stderr": bytearray()}
    try:
        if interrupted:
            return

        def limits():
            # preexec_fn is confined to this single-threaded disposable process.
            resource.setrlimit(resource.RLIMIT_AS, (request["memory_bytes"],) * 2)
            seconds = max(1, math.ceil(request["timeout"]))
            resource.setrlimit(resource.RLIMIT_CPU, (seconds, seconds))
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))

        process = subprocess.Popen(request["argv"], cwd=request["cwd"], env=request["env"],
                                   stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   start_new_session=True, preexec_fn=limits)
        selector = selectors.DefaultSelector()
        for name in streams:
            pipe = getattr(process, name)
            os.set_blocking(pipe.fileno(), False)
            selector.register(pipe, selectors.EVENT_READ, name)
        source = (request["input"] or "").encode()
        offset = 0
        if source:
            os.set_blocking(process.stdin.fileno(), False)
            selector.register(process.stdin, selectors.EVENT_WRITE, "stdin")
        else:
            process.stdin.close()
        deadline = time.monotonic() + request["timeout"]
        while True:
            if interrupted:
                break
            if time.monotonic() >= deadline:
                result["reason"] = "timeout"
                break
            if process.poll() is not None:
                result.update(returncode=process.returncode, reason="completed")
                # A daemon keeping stdout open must not keep the job alive.
                if not _cleanup():
                    raise BoundedError("descendant cleanup failed")
            events = selector.select(.02)
            for key, _mask in events:
                if key.data == "stdin":
                    try:
                        offset += os.write(key.fd, source[offset:offset + 65536])
                    except BrokenPipeError:
                        offset = len(source)
                    if offset >= len(source):
                        selector.unregister(key.fileobj)
                        key.fileobj.close()
                    continue
                chunk = os.read(key.fd, 65536)
                if not chunk:
                    selector.unregister(key.fileobj)
                    key.fileobj.close()
                    continue
                streams[key.data].extend(chunk)
                if sum(len(data) for data in streams.values()) > request["max_output_bytes"]:
                    result["reason"] = "output-limit"
                    break
            if result["reason"] == "output-limit":
                break
            if process.returncode is not None and not selector.get_map():
                break
        selector.close()
    except BaseException:
        result["error"] = "setup-or-supervision-failed"
    finally:
        try:
            result["clean"] = _cleanup()
        except BaseException:
            result["clean"] = False
        if process is not None and result["clean"]:
            process.wait()
        for name, data in streams.items():
            result[name] = data[:request["max_output_bytes"]].decode("utf-8", "replace")
        print(json.dumps(result), flush=True)


def _live_attempt(run_file, timeout):
    try:
        from . import attempt_adapter as adapter
    except ImportError:  # Direct script entrypoint from a campaign prompt.
        import attempt_adapter as adapter
    manifest = adapter.read_manifest(Path(run_file).absolute())
    status = adapter.read_json(manifest["cap"]["status_file"])
    group = status.get("cgroup", "")
    if (not group.startswith("/") or group == "/" or ".." in Path(group).parts
            or Path(group).name != manifest["cap"]["service"]
            or status.get("state") != "running" or status.get("kernel_memory_verified") is not True
            or status.get("service") != manifest["cap"]["service"]
            or not status.get("invocation_id") or type(status.get("service_worker_pid")) is not int
            or status["service_worker_pid"] <= 0):
        raise BoundedError("attempt does not have verified live containment")
    if manifest["harness"].get("job_validation") == "host-lease-v1":
        try:
            from . import containment
        except ImportError:
            import containment
        try:
            containment.validate(manifest, status)
        except containment.LeaseError as exc:
            raise AdmissionError(str(exc)) from None
    else:
        expected = "0::" + group
        if (Path("/proc/self/cgroup").read_text().strip() != expected
                or Path(f"/proc/{status['service_worker_pid']}/cgroup").read_text().strip() != expected):
            raise AdmissionError("caller_cgroup_mismatch")
    for name, value in (("memory.max", adapter.MEMORY_MAX), ("memory.high", adapter.MEMORY_HIGH), ("memory.swap.max", 0)):
        if Path("/sys/fs/cgroup" + group, name).read_text().strip() != str(value):
            raise BoundedError("attempt kernel memory controls differ")
    started = status.get("started_monotonic")
    runtime = manifest["cap"].get("runtime_max_seconds")
    if (isinstance(started, bool) or not isinstance(started, (int, float)) or not math.isfinite(started)
            or not 0 < started <= time.monotonic() or type(runtime) is not int or runtime <= 0
            or time.monotonic() + timeout + 6 > started + runtime
            or Path(run_file).with_name("STOP").exists()):
        raise BoundedError("job does not fit inside the live attempt shutdown envelope")


def main(argv=None):
    """Public experiment entrypoint; API callers can run isolated local fixtures."""
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["_supervise"]:
        _supervise()
        return 0
    parser = argparse.ArgumentParser(description="Bound an in-attempt job; memory is per-process address space, not RSS.")
    parser.add_argument("--run-file", required=True, help="This live attempt's sealed run.json")
    parser.add_argument("--timeout", type=float, required=True, help="Wall-clock seconds, including job execution")
    parser.add_argument("--memory-gib", type=float, default=16, help="Per-process RLIMIT_AS, greater than zero and at most 16 GiB")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- followed by an argv; no shell is used")
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    try:
        _positive(args.timeout, "timeout")
        _positive(args.memory_gib, "memory-gib")
        if args.memory_gib > 16 or not command:
            raise ValueError("memory-gib must be at most 16 and a command is required")
        try:
            _live_attempt(args.run_file, args.timeout)
        except AdmissionError:
            raise
        except Exception:
            raise AdmissionError("containment_evidence_unavailable") from None
        result = run_bounded(command, timeout=args.timeout, memory_bytes=int(args.memory_gib * 1024**3))
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        return result.returncode if result.returncode >= 0 else 128 - result.returncode
    except AdmissionError as exc:
        print(f"bounded admission rejected: {exc} (job not launched)", file=sys.stderr)
        return 125
    except subprocess.TimeoutExpired:
        print("bounded job timed out; descendants cleaned", file=sys.stderr)
        return 124
    except OutputLimitError:
        print("bounded output limit exceeded; descendants cleaned; job incomplete; write detailed results to an artifact file", file=sys.stderr)
        return OUTPUT_LIMIT_EXIT
    except Exception:
        print("bounded job refused or cleanup unconfirmed; intervention required", file=sys.stderr)
        return 125


if __name__ == "__main__":
    raise SystemExit(main())
