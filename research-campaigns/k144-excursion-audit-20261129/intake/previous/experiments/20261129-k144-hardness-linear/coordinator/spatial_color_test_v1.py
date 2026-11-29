"""Unused field marking and the public large-degree trace test on native words."""
import spatial_complete_v2 as spatial

orbit = spatial.nt.orbit
am = spatial.am
field_source = spatial.nt.field
MENU_MAX = 2 * 6 * 167 + 5


class UnusedMarks(orbit.Marks):
    """Choose six crossing edges away from all B visits of the primary menus."""

    def __init__(self, primary):
        words = orbit.high_words()
        bases = sorted({tuple(sorted(g)) for g in words})
        avoided = set()
        for h, frame in enumerate(primary.frames):
            middle = frame + (am.lit.ID[h, 1, 2, "I"],)
            avoided.update((orbit.color(orbit.high(frame)), orbit.color(orbit.high(middle))))
        self.axes = {}
        self.frames = []
        for h in range(6):
            for base in bases:
                coordinates = [base] * 6
                coordinates[h] = orbit.E
                frame = tuple(am.lit.ID[v, i, j, "I"]
                              for v, matrix in enumerate(coordinates)
                              for i, j in words[matrix])
                left = orbit.color(orbit.high(frame))
                right = orbit.color(orbit.high(frame + (am.lit.ID[h, 1, 2, "I"],)))
                if left == right or left in avoided or right in avoided:
                    continue
                self.axes[right] = h
                self.frames.append(frame)
                avoided.update((left, right))
                break
            else:
                raise ArithmeticError("exhausted high frames for unused marking")


def secondary_degree(geo, m):
    if geo.s < 17:
        return 0
    slot = sum(2 * len(w) + MENU_MAX + 5 for w in geo.reps)
    ticks = m // (16 * MENU_MAX)
    bound = min(m // ((1 << 60) * slot * 144**slot), ticks // (1 << 115))
    return 1 << (bound.bit_length() - 1) if bound >= 2 else 0


def large_trace(s, word):
    """True on a constant-positive part of U_s; caller supplies an actual bridge word."""
    if s < 15 or len(word) != 36 * s:
        raise ValueError("expected a frozen-parameter word")
    geo = am.Geometry(s)
    y, r = geo.value(word)
    n = secondary_degree(geo, len(word))
    if r or not n:
        return False
    marks = UnusedMarks(orbit.Marks(orbit.ONE))
    field = field_source.native_field.Field(n)
    matrix = field.word_left(marks.read_y(geo, y), field_source.IDENTITY)
    trace = field_source.coefficients(field, matrix)[0]
    return field.polynomial(trace).bit_length() > n // 2
