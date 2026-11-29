import json,platform
import phase_field_v1 as pf
m=pf.orbit
am=pf.am
src=pf.src

def main():
    cases=[]
    for h in range(6):
        frame=list(m.ONE)
        frame[h]=(1,2,6)
        marks=m.Marks(tuple(frame))
        assert marks.frames[h] and marks.read(marks.menu(h))==(h,)
        cases.append(len(marks.frames[h]))
    section=src.src.phase_marker(0,0,1)
    marks=m.Marks(m.high(tuple(a for a in section if a%4!=2)))
    tested=0
    for n in (2,4,8):
        field=src.native_field.Field(n)
        for pair in ((0,1),(1,0),(2,3)):
            raw=pf.corrected_word(n,pair,marks,section)
            val=field.word_left(marks.read(raw),src.IDENTITY)
            assert val==src.native_field.companion(*pair)
            tested+=1
    print(json.dumps(dict(forced_nonidentity_frame_lengths=cases,compensated_companions=tested,
                          python=platform.python_version()),sort_keys=True))

if __name__=="__main__":
    main()
