"""Publish one bounded, JSON-producing check to a fresh path."""
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import runpy
import sys
import tempfile


def main():
    target = Path(sys.argv[1])
    if target.exists():
        raise FileExistsError(target)
    sys.argv = sys.argv[2:]
    script = Path(sys.argv[0]).resolve()
    sys.path.insert(0, str(script.parent))
    with io.StringIO() as capture:
        with redirect_stdout(capture):
            runpy.run_path(str(script), run_name="__main__")
        data = capture.getvalue()
    json.loads(data)
    with tempfile.NamedTemporaryFile(mode="w", dir=target.parent, prefix=".publish-", delete=False) as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(stream.name, target)
    print(f"Published {target.name}, {len(data.encode())} bytes")


if __name__ == "__main__":
    main()
