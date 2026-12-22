# Clipes mudos do #9 em bonecos de madeira (motor do #8)
import sys,os; sys.path.insert(0,'/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video'); import anima_m as A
C={
'a1':(4,"He looks up at the huge door, walks up and knocks on it with his wooden fist; nothing happens; his shoulders drop. Slow tilt up."),
'c2':(3,"She lets go of the sheet with a tiny gesture and it floats down out of frame while she keeps staring at the camera, unimpressed, and shakes her head once."),
'd2':(4,"She wiggles her open palm, asking for something; the two men look at each other, shake their empty pockets and gulp."),
'd3':(4,"Dry leaves blow past, the little bird on his head pecks him once; he sighs and blinks slowly. Slow pull back."),
'e2':(3,"The principal presses the stamp with one strong thump, lifts it, and he raises both arms, delighted."),
'h3':(4,"He pumps both fists above the green line and hops once in place on the top crate, wobbling and recovering."),
'k1':(5,"The big door keeps opening wide, daylight comes in, he lifts the key in triumph and starts walking in."),
}
if __name__=='__main__': os.chdir(os.path.dirname(os.path.abspath(__file__))); print('segundos',sum(c[0] for c in C.values())); A.roda(C,sys.argv[1:])
