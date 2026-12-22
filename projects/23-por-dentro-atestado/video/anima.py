# Clipes mudos do #9 (Omni, blocos de cinema). uso: python3 anima.py [planos]   Cota: 40 videos/dia.
import sys,os; P8='/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video/'; exec(open(P8+'anima_b.py').read().split('\nC={')[0].replace("'../../10-ads","P8+'../../10-ads"))
C={
'a1':(4,"He looks up at the giant door, walks two steps and knocks on it with his block hand; nothing happens; he looks at the key behind the glass and his shoulders drop. Slow tilt up."),
'a2':(3,"He slides slowly down the glass with his face still squashed against it, eyes locked on the glowing key."),
'b1':(4,"The client hands over the sheet with an enthusiastic nod; he takes it with both hands and looks at it proudly."),
'c1':(3,"He finishes pinning the lime medal, pats it twice and lifts his chin very proudly."),
'c2':(3,"She lets go of the sheet with a tiny gesture and it floats down out of frame while she keeps staring at the camera, unimpressed, and slowly shakes her head once."),
'd1':(4,"The man with sunglasses signs with a big flourish and grins; the owner behind him looks quickly left and right, nervous."),
'd2':(4,"She wiggles her open palm, asking for something; the two men look at each other, pat their empty pockets and gulp, cube sweat drops falling."),
'd3':(4,"The long beard grows a little more, block leaves blow past, the little bird on his head pecks once; he sighs and blinks slowly. Slow pull back."),
'e1':(4,"He turns around with open arms, touches the nearest table proudly and pats its top twice. Slow dolly in between the tables."),
'e2':(3,"The principal stamps the sheet with one strong thump, lifts the stamp, and he raises both arms, delighted."),
'f1':(3,"The hands put the sheet and the small slip in the folder and close the lime green cover firmly."),
'g1':(4,"The camera tilts up along the endless tower that sways slightly, while he leans back so far that he almost falls and steps back."),
'g2':(3,"He jumps twice on the small step stretching his arm, far below the glowing beam, and lands disappointed."),
'h1':(3,"The chef hands over the sheet with a proud nod; he takes it and hugs it to his chest."),
'h2':(3,"The manager slides the sheet across the desk; he grabs it fast and grins."),
'h3':(4,"He pumps both fists above the glowing beam and jumps in place on the top step while cube confetti falls."),
'i1':(4,"He looks at the huge padlocked door, scratches his head, then notices the small open door, points at it and walks toward it happily."),
'j1':(4,"He walks to the row, puts the last bench down beside the others with a satisfied thump and wipes his forehead."),
'j2':(4,"She hands over the sheet with the glowing seal; he takes it with both hands, looks at it, moved, and nods gratefully to her."),
'k1':(4,"The giant door keeps opening wide, the light floods in, and he lifts the big key in triumph and starts walking in."),
'l1':(4,"He walks toward the camera, waves and lifts the lime folder with a confident happy nod."),
}
G.C=C; G.img.__globals__['IMG']={k:'q/'+k for k in C}
if __name__=='__main__':
    os.makedirs('omni',exist_ok=True); tot=0
    with ThreadPoolExecutor(3) as e:
        for r in e.map(G.gera,sys.argv[1:] or C): print(*r,flush=True); tot+=r[2]
    print('tokens',tot,'US$ %.2f'%(tot*12/1e6))
