"""Plant DSD in j-adaptive intrinsic field coefficients at any supplied true phase."""
from secrets import randbits
import phase_orbit_v1 as orbit
import cyclic_field_v1 as src

am=orbit.am


def corrected_word(n,pair,marks,section):
    # All prefixed menus are true and have formal phase e.
    field=src.native_field.Field(n)
    tokens=tuple(field.navigate(src.native_field.companion(*pair)))
    tokens+=marks.read(section)[::-1]
    return tuple(a for h in tokens for a in marks.menu(h))+tuple(section)


def degree(s,geo):
    # One uniform bound covers the six shortest finite high-frame words
    # on each of six axes and all physically realizable bounded phases.
    G=2*6*167+5
    L=sum(2*len(rep)+G+5 for rep in geo.reps)
    reserve=max(len(w) for w in am.src.sections(geo).values()) if hasattr(am,"src") else max(
        len(w) for w in src.src.sections(geo).values())
    bound=min((36*s-5-(G+1)*reserve)//(G*29700),
              (36*s)//((1<<60)*L*144**L))
    return 1<<(bound.bit_length()-1) if bound>=2 else 0


def plant(s,geo,lift,n,H,z,section,bits=randbits):
    j=src.src.phase(geo,section)
    marks=orbit.Marks(orbit.high(geo.reps[j]))
    if n:
        w=corrected_word(n,src.encode(n,H,z,bits),marks,section)
    else:
        w=tuple(section)
    if len(w)%2:
        w+=am.owner.short_menu()[0]
    if len(w)>36*s:
        raise ValueError("unbudgeted section or field degree")
    w+=(0,)*(36*s-len(w))
    return src.cyclic.pack(lift,geo.value(w)[0])


def observed(geo,lift,n,core):
    j=lift.kernel_phase(core)
    if not n:
        return j,()
    marks=orbit.Marks(orbit.high(geo.reps[j]))
    field=src.native_field.Field(n)
    return j,src.coefficients(field,field.word_left(marks.read_y(geo,core),src.IDENTITY))
