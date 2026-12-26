"""Oyama Jinja, the memorial in Kenroku-en and Myoryuji."""
from castle import *

VERDIGRIS="527b72"
TEAK="51372e"
GYAMAN=91


def torii(b,p,span=7.612,height=8.318,tint=VERDIGRIS):
    with b.at(p):
        H=height;W=span
        for s in TWO:
            x=s*W*.5
            b.lathe([x,.001,0],[(0,.676),(.181,.723),(.273,.628),(.766,.591),(.897,.52)],"999994",GRANITE,26)
            b.rod([x,.684,0],[x*.906,H-.726,0],.417,tint,METAL,s=.356,m=28,cap=True)
            for y in [1.278,H*.697,H-.953]:
                t=x*(1.-.094*(y-.684)/(H-1.41))
                b.rod([t-.019*s,y+.057,0],[t+.021*s,y-.106,0],.456,tint,METAL,s=.467,m=26,cap=True)
            b.box([s*W*.514,H*.712,0],[.471,.473,.358],C(tint)*.84,METAL)
        b.box([0,H*.761,0],[W*1.266,.354,.317],tint,METAL,bevel=.031)
        t=np.linspace(-1,1,69)
        pts=np.c_[t*W*.751,H-.35+.429*t**6,t*0]
        for i in range(3):
            y=i*.219-.365
            row=pts+[0,y,0]
            w=[.359,.582,.696][i]
            for j in range(len(t)-1):
                b.beam(row[j],row[j+1],w,.271,C(tint)*(.89+.063*i),METAL,Y)
        for z in [-.217,.217]:
            b.box([0,H*.847,z],[1.263,1.97,.161],C(tint)*.628,METAL,bevel=.021)
        b.label([0,H*.846,.309],.473,1.766,"尾山神社","efc982",vertical=True,ts="brush")


def stone_arch(b,p,r,h,depth,tone="86786b"):
    """Three centred arches with individual voussoirs, set into the battered stone gate."""
    with b.at(p):
        u=1.327
        y0=2.614
        for j in range(17):
            t0=j*pi/17+.002;t1=(j+1)*pi/17-.002
            t=np.linspace(t0,t1,5)
            pts=[]
            for rr,dy in [(r,0),(r+.441,.334)]:
                pts.append(np.stack([np.cos(t)*rr,y0+(u+dy)*np.sin(t),t*0],1))
            s=U(.837,1.217)
            face=U(.002,.05)
            b.grid(A(pts)+Z*face,C(tone)*s,GRANITE)
            b.grid([pts[0]+Z*face,pts[0]-Z*depth],C(tone)*.731,GRANITE)
            b.grid([pts[1]+Z*face,pts[1]-Z*.21],C(tone)*.857,GRANITE)
            b.grid([pts[1]-Z*.077,np.stack([pts[1][:,0],t*0+h,t*0-.076],1)],C(tone)*.951,GRANITE)
            for z in [0,-1]:
                b.grid([[row[z]+Z*face for row in pts],[row[z]-Z*.172 for row in pts]],C(tone)*.748,GRANITE)
        for s in TWO:
            b.box([s*(r+.218),y0+.017,.007],[.661,.231,.238],C(tone)*1.05,STONE,bevel=.025)
            b.box([s*(r+.226),y0+.127,.03],[.75,.112,.237],C(tone)*1.171,GRANITE,bevel=.014)
            for i in range(6):
                b.box([s*(r+.237),y0*(i+.5)/6,-.036],[.481,y0/6-.008,.139],
                      C(["aa967e","8a8a77"][i%2])*U(.93,1.051),GRANITE)
        b.box([0,y0+u+.153,.099],[.429,.462,.313],"b2a691",STONE,bevel=.048)
        with b.at([0,y0+u+.174,.257],rx(pi*.5)):medallion(b,O,.154,"bfa57e",5)


def detail_glass(b,p,r):
    # The leaded lights use five coloured panes and a small roundel at every bar junction.
    with b.at(p):
        height=1.324
        outline=[(-r,0),(r,0)]+[(r*cos(a),height+r*.692*sin(a))for a in np.linspace(0,pi,51)]
        area=Polygon(outline)
        with b.at(O,rx(pi*.5)):
            c="5c4741"
            b.polygon(affinity.scale(area,1,-1,origin=(0,0)),.01,c,METAL)
            inks=["ca3038","cc9b34","43806a","3970aa","a96797"]
            step=r*.367
            for j in range(-5,6):
                for i in range(-1,8):
                    x=j*step;y=i*step
                    dh=step*.941
                    shape=Polygon([(x,y-dh),(x+dh,y),(x,y+dh),(x-dh,y)]).intersection(area)
                    if (i+j)%2 or shape.area<.004:continue
                    tint=inks[(j*2+i*3)%5]
                    b.polygon(affinity.scale(shape,1,-1,origin=(0,0)),.029,tint,GYAMAN)
                    if area.buffer(-.032).contains(Point(x,y)):
                        b.rod([x,.031,-y],[x,.058,-y],.05,"f3d576",GYAMAN,m=10,cap=True)
        for x in np.linspace(-r,r,9):
            top=height+.692*r*sqrt(max(0,1-(x/r)**2))
            b.box([x,top/2,.071],[.023,top,.053],TEAK,WOOD)
        for y in [0,height*.497,height]:
            b.box([0,y,.081],[r*2,.046,.068],TEAK,WOOD)
        line=[[-r,0,.038]]+[[r*cos(a),height+.695*r*sin(a),.043]for a in np.linspace(pi,0,39)]+[[r,0,.038]]
        b.tube(line,.099,"745043",WOOD,m=12)
        b.tube(A(line)*[1.071,1.04,1.1],.046,"ac8966",BRASS,m=9)


def shinmon(b):
    # Roughly 18 m architecture plus a slender lightning rod above the roof lantern.
    wh=6.348;d=4.017
    for left,right in [(-6.361,-5.413),(-3.111,-2.139),(2.139,3.111),(5.413,6.361)]:
        x=(left+right)/2
        b.box([x,2.281,0],[right-left,4.562,d*2],"857669",GRANITE)
        for t in TWO:
            ashlar(b,x,.0,d*t,right-left,4.357,"9b866e",GRANITE,.685,.116)
        b.box([x,.197,0],[right-left+.3,.382,d*2+.441],"887d73",GRANITE,bevel=.037)
        for i in range(8):
            b.box([x,.313+i*.563,0],[right-left+.026,.538,d*2-.317],C("8b8172")*U(.88,1.146),GRANITE,bevel=.027)
    for t in TWO:
        with b.at([0,0,d*t],0 if t==1 else pi):
            for x,r in [(0,2.139),(-4.262,1.151),(4.262,1.151)]:
                stone_arch(b,[x,0,.121],r,4.491,d+.141,"9a8776")
            ashlar(b,0,4.253,.0,12.695,.646,"a08a72",GRANITE,1.075,.142)
            for i in range(4):
                b.box([0,4.39+i*.166,.093],[12.883+.123*i,.174,.311+.138*i],C("8f8172")*(1+.052*i),GRANITE,bevel=.013)
            for x in np.linspace(-6.19,6.19,43):
                b.box([x,5.118,.194],[.163,.316,.573],"578777",METAL,rx(.348))
            b.box([0,5.337,.224],[13.771,.197,.898],"41635b",METAL)
            for y in [5.562,6.124]:
                b.box([0,y,0],[12.652,.113,.121],VERDIGRIS,METAL)
            for i,x in enumerate(np.linspace(-6.21,6.21,36)):
                b.box([x,5.845,0],[.079,.644,.087],VERDIGRIS,METAL)
                if i%5==0:
                    b.box([x,5.882,0],[.164,.792,.163],VERDIGRIS,METAL)
                    b.ellipsoid([x,6.354,0],[.089,.127,.091],"a0aa87",BRASS,12,6)
            for x in [-2.153,2.153,-5.497,5.497]:
                b.box([x,1.289,-1.341],[.172,2.557,1.934],"524332",WOOD)
                for z in np.arange(-2.163,-.471,.132):
                    b.box([x,1.359,z],[.197,2.359,.114],C("5d4839")*U(.876,1.031),WOOD)
    for y,w,dep,c in [(4.72,12.893,8.224,"897769"),(5.01,13.25,8.619,"406459"),(5.261,13.934,9.204,"4b776d")]:
        b.box([0,y,0],[w,.344,dep],c,STONE if y<5 else METAL)
    for i in range(8):b.box([0,4.096,(i-3.5)*1.011],[4.346,.207,.179],"4c3528",WOOD)
    for y,W,H,span in [(5.461,7.52,4.83,2.173),(11.049,5.184,4.284,1.361)]:
        b.box([0,y+H/2,0],[W,H,W],"f7efda",60)
        for j in range(4):
            with b.at([0,y,0],j*pi/2):
                with b.at([0,0,W/2+.013]):
                    if y>10:detail_glass(b,[0,.373,.028],span)
                    else:
                        b.box([0,1.823,.026],[span*2.16,2.793,.157],"49382e",WOOD,bevel=.063)
                        lattice(b,[0,1.843,.117],span*2,2.617,"614036",.168,.066,.039,5)
                        for x in np.linspace(-span,span,4):
                            b.box([x,1.871,.165],[.093,2.861,.113],"362a29",WOOD)
                        b.box([0,.619,.17],[span*2.181,.201,.197],"a26844",WOOD)
                    for s in TWO:
                        b.box([s*(W/2-.376),H*.476,.044],[.759,H*.941,.177],"6e5547" if y<10 else "846551",METAL)
                        b.box([s*(W/2-.711),H*.51,.165],[.043,H*.931,.088],"a7846c",BRASS)
                    b.box([0,H-.299,.128],[W+.173,.467,.449],"533f35",WOOD)
                    b.box([0,H-.594,.196],[W-.317,.108,.387],IVORY,60)
                    for x in np.arange(-W*.46,W*.483,.232):
                        b.box([x,H-.033,.392],[.082,.149,.856],DARK,WOOD,rx(.433))
                    if y<10:
                        for v in [.277,1.057]:b.box([0,v,.437],[W+.448,.114,.136],"79513c",WOOD)
                        for x in np.linspace(-W*.49,W*.49,27):
                            b.box([x,.696,.429],[.065,.912,.081],"73513e",WOOD)
        tile_roof(b,[0,y+H-.136,0],W+1.521,W+1.521,1.031 if y<10 else 1.991,1.,VERDIGRIS,
                  wood="534438",lift=.124,finials=False)
    b.lathe([0,17.034,0],[(0,.418),(.243,.26),(.47,.237),(.784,.198),(.896,.144),(1.012,.121),(1.132,.086)],"68806d",METAL,24)
    b.rod([0,18.021,0],[0,25.714,0],.057,"6f6b5e",METAL,s=.021,m=10,cap=True)
    for i in range(5):
        b.ring([0,17.33+i*.127,0],.277-i*.024,.039,"617964",METAL,24,7)
    for x in [-4.24,0,4.24]:
        b.light([x,2.746,1.243],5.721,"ffe4b7",1.362)
    b.light([-.361,13.782,4.622],7.636,"fff6d7",2.58)
    b.light([.432,8.38,6.544],7.274,"ffe8cc",2.131)
    for x in [-4.623,4.623]:b.light([x,2.759,8.417],9.311,"ffdda1",1.823)
    for x in [-5.417,5.417]:
        b.light([x,-1.214,17.683],6.918,"ffdead",.984)
    b.roof(0,0,12.941,8.36)


def toro(b,p,h=2.462):
    with b.at(p):
        s=h/2.462;c="9b9889"
        for y,w,t in [(0,.856,.157),(.193,.723,.115),(.297,.553,.096),(1.41,.617,.131),(1.523,.859,.086),(2.031,.935,.091)]:
            b.box([0,s*(y+t/2),0],[s*w,t*s,w*s],c,GRANITE,bevel=.019)
        b.lathe([0,.343*s,0],[(v*s,r*s)for v,r in [(0,.276),(.154,.189),(.96,.147),(1.04,.273),(1.138,.321)]],c,STONE,m=8)
        b.box([0,1.813*s,0],[.458*s,.504*s,.458*s],"ffe0a6",LIT)
        for a in np.arange(4)*pi/2:
            with b.at(O,a):
                b.box([s*.265,1.803*s,s*.257],[s*.103,.525*s,.115*s],c,GRANITE)
                for j in range(3):
                    b.box([(j-1)*s*.101,1.808*s,.25*s],[.024*s,.428*s,.057*s],c,GRANITE)
        b.lathe([0,s*2.054,0],[(u*s,r*s)for u,r in [(0,.721),(.063,.663),(.196,.299),(.239,.168),(.323,.118),(.394,.018)]],
                c,GRANITE,m=4,a=pi/4)
        b.barrier(0,0,1.032*s,1.032*s)
        b.light([0,h*.724,0],4.928*s,"ffd497",1.159)


def shrine_rope(b,p,w):
    with b.at(p):
        for i in range(3):
            t=np.linspace(-1,1,157)
            phase=t*61+tau*i/3
            yy=.364*t*t+.053*np.sin(phase)
            b.tube(np.stack([w*.5*t,yy,.053*np.cos(phase)],1),.055,["c6a062","ae804a","e5be7d"][i],ROPE,m=8)
        for i in range(9):
            t=(i-4)*.212
            with b.at([w*.5*t,.364*t*t-.064,0]):
                if i%2==0:
                    for j in range(16):
                        b.rod([U(-.043,.047),0,U(-.027,.033)],[U(-.087,.079),U(-.522,-.411),U(-.041,.052)],
                              .011,choose(["b48752","cfab6c","d5b475"]),ROPE,m=4)
                    b.rod([0,-.016,0],[0,-.136,0],.079,"a87346",ROPE,s=.051,m=9)
                else:
                    for j in range(4):
                        b.box([.07*(j%2),-.104-j*.114,.015*j],[.14,.217,.017],"f8f0d8",PAPER,rz(.563*(-1)**j))


def temple_front(b,p,w,y,h,temple=False):
    # The porch, roof brackets and front lattice are separate solids.
    tone="64422c" if not temple else "4e3428"
    with b.at(p):
        for s in TWO:
            width=(w-4.417)*.5;x=s*(2.21+width*.5)
            b.box([x,h*.5+y,-.192],[width,h,.377],"f6ead0",60)
            b.box([x,y+.562,.029],[width,1.114,.145],"674329",WOOD)
            b.box([x,y+1.926,.122],[width,1.668,.056],"2f2524",WOOD)
            lattice(b,[x,y+1.924,.192],width,1.732,tone,.109,.069,.049,9)
            for dx in np.linspace(2.249,w/2-.114,max(3,round(width/2.346))):
                for j in [0,1]:
                    z=.185+j*1.546
                    b.box([s*dx,y+h*.5,z],[.253,h,.245],tone,WOOD,bevel=.012)
                    b.box([s*dx,y+.142,z],[.331,.274,.321],"726e64",STONE,bevel=.019)
                    for k in range(4):
                        b.box([s*dx,y+h-.951+.167*k,z+.114*k],[.492+k*.074,.143,.334+k*.187],
                              tone if k%2 else "7c5236",WOOD,bevel=.011)
            for j in [1.133,2.801,h-.931,h-.52]:
                b.box([x,y+j,.157],[width+.119,.146,.158],tone,WOOD)
        for x in np.arange(-w*.489,w*.5,.243):
            b.box([x,y+h-.091,1.852],[.116,.161,1.734],tone,WOOD,rx(.277))
        for y1 in [h-.644,h-.239]:
            b.box([0,y+y1,1.651],[w+.61,.238,.351],tone,WOOD)
        b.box([0,y+h-.443,0],[w,.762,.252],tone,WOOD)
        for x in [-2.374,2.374]:
            b.box([x,y+h*.5,2.947],[.362,h,.353],tone,WOOD,bevel=.031)
            b.box([x,y+.418,2.947],[.391,.778,.393],"473b35",METAL,bevel=.038)
            b.box([x,y+h-.865,2.367],[.404,.312,2.245],tone,WOOD,bevel=.024)
            b.beam([x,y+2.918,2.98],[x,y+h-.38,1.153],.156,.233,tone,WOOD,up=X)
            for j in range(4):
                b.box([x,y+h-.573+j*.177,2.934],[.546+.215*j,.138,.615+.126*j],tone,WOOD)
                disc(b,[x,y+.461+j*.206,3.154],.045,.024,"948158",BRASS,12)
            if not temple:
                lamp(b,[x*.694,y+h-.986,2.091],.286,.583,"ffebb7","梅")
        roof_crest(b,[0,y+h-.128,1.634],8.275 if not temple else 6.61,1.863 if not temple else .619,2.187,tone,"5b5b5c")
        b.box([0,y+h-.641,3.285],[3.067,1.416,.206],DARK,WOOD,bevel=.051)
        b.box([0,y+h-.647,3.397],[2.813,1.167,.034],"34241f",WOOD)
        b.label([0,y+h-.617,3.427],2.397,.72,"正久山" if temple else "尾山神社","e5bc6b",ts="brush")
        if not temple:
            shrine_rope(b,[0,y+2.649,2.137],4.667)
            b.box([0,y+2.087,-.133],[4.416,4.191,.197],"362b28",WOOD)
            lattice(b,[0,y+1.813,.012],4.373,3.71,tone,.088,.096,.031,8)
            b.box([0,y+.421,2.213],[2.435,.832,1.02],"82522e",WOOD)
            for i in np.arange(-1.156,1.181,.083):
                b.box([i,y+.896,2.213],[.054,.14,.998],"a3774b",WOOD,rz(.259))
            for t in TWO:b.box([0,y+.789,2.213+t*.511],[2.491,.132,.134],"5e3824",WOOD)
            for i in range(3):
                x=(i-1)*.763
                with b.at([x,y+.415,2.739],rx(pi/2)):medallion(b,O,.172,"c9a569",5)
            for s in TWO:
                b.box([s*w*.439,y+.468,2.231],[w*.121,.956,.073],tone,WOOD)
        b.roof(float(p[0]),float(p[2])+1.373,w,6.93)


def haiden(b):
    w=24.22;deep=16.53;h=5.176;floor=1.211
    z=-48.373
    b.box([0,.479,z-6.017],[w+.234,1.126,deep+4.313],"817260",STONE)
    paneled(b,0,z+1.741,w+1.113,4.641,y=floor,c="8f644c")
    b.box([0,3.647,z-deep/2],[w-.419,5.26,deep],TEAK,WOOD)
    temple_front(b,[0,0,z],w,floor,h)
    tile_roof(b,[0,6.024,z-6.121],27.874,18.748,5.712,.702,"525659",wood=TEAK,lift=.845)
    tile_roof(b,[0,5.953,z-.62],9.167,14.446,3.915,.103,"585b60",wood=TEAK,lift=.557)
    for s in TWO:
        for j in range(2):
            with b.at([s*(w*.5+.016),floor,z-7.149-j*12.166],s*pi*.5):
                castle_facade(b,O,13.584,h*.816,.0,5)
                for x in np.linspace(-6.6,6.6,7):b.box([x,2.273,.19],[.251,5.114,.214],TEAK,WOOD)
        rail(b,[s*4.714,1.253,z+2.461],[s*11.876,1.253,z+2.461],.859,1.612,TEAK,"6e4830")
    steps(b,[0,0,-41.975],0,9.357,7,floor/7,.399,c="989086",k=GRANITE,base=True,rails=True)
    b.walk(rect(-4.154,-45.204,4.126,-44.703),floor)
    for s in TWO:
        b.walk(rect(min(s*3.116,s*10.983),z+.506,max(s*3.116,s*10.983),z+1.965),floor)
        b.walk(rect(min(s*3.333,s*4.115),z+1.711,max(s*3.333,s*4.115),z+3.412),floor)
    for x in [-7.732,7.713]:
        toro(b,[x,0,-43.726],2.932)
        b.light([x,4.66,-43.923],11.118,"ffdd9f",1.211)
    # Lanterns at the haiden and the side office for fortunes.
    with b.at([-21.261,0,-47.442]):
        b.box([0,1.891,-5],[14.661,3.804,10.577],"dfd1b2",60)
        tile_roof(b,[0,3.607,-4.545],17.167,13.611,3.254,.896,"5b5754")
        b.box([0,1.622,.321],[13.899,1.187,.177],"443736",WOOD)
        for x in np.arange(-6.527,6.66,.931):
            b.box([x,1.649,.427],[.075,2.457,.132],TEAK,WOOD)
            b.box([x,1.323,1.211],[.763,.456,.549],"be8c52",WOOD,bevel=.016)
            b.box([x,1.575,1.211],[.803,.062,.613],"dcac6f",WOOD)
            b.box([x,1.609,1.213],[.247,.009,.039],"443223",WOOD)
        b.box([0,.519,.816],[14,1.035,1.712],"aa7644",WOOD)
        b.box([0,1.074,1.146],[14.293,.087,1.442],"936039",WOOD)
        b.box([0,2.662,.513],[5.124,.737,.107],"f6deae",WASHI)
        b.label([0,2.67,.579],4.678,.49,"お守り　　おみくじ",TEAK,ts="brush")
        for j in range(3):b.light([(j-1)*4.017,2.223,1.317],4.892,"ffd590",.914)
    for x in [-4.612,4.612]:
        b.light([x,2.161,-43.186],6.524,"ffd5a1",1.445)


def oyama_garden(b,pond):
    b.polygon(pond.buffer(.09),-.497,"496e63",WATER)
    b.polygon(pond,-1.221,"5e5940",GRAVEL)
    run=[[30.341,-53.913],[35.11,-54.287],[34.681,-51.431],[39.318,-51.882],[39.696,-49.415],
         [44.751,-50.372],[46.516,-47.437],[49.174,-48.316],[51.813,-45.066],[55.998,-45.494]]
    safe=path(run,1.346)
    for j,(p,q) in enumerate(zip(run,run[1:])):
        x1,z1=p;x2,z2=q;a=atan2(z1-z2,x2-x1)
        L=math.dist(p,q)
        with b.at([(x1+x2)/2,.027 if j%2 else .006,(z1+z2)/2],a):
            b.box([0,-.109,0],[L+.255,.216,1.095],"82796a",STONE,bevel=.015)
            for s in TWO:
                b.box([0,-.004,.261*s],[L+.26,.017,.51],"aca28e",GRANITE)
                b.box([L/2,-.611,s*.324],[.296,1.116,.297],"877a6b",STONE,bevel=.021)
    for z in [-56.27,-61.683,-66.177]:
        for s in TWO:
            with b.at([s*2.348+35.54,0,z]):
                b.rod([0,-.772,0],[0,2.534,0],.089,"45372c",WOOD,m=12)
                b.box([0,2.537,0],[.166,.263,5.083],"422c1c",WOOD)
        for dz in np.arange(-2.381,2.42,.611):
            b.box([35.481,2.662,z+dz],[5.814,.131,.144],TEAK,WOOD)
            hedge(b,[35.63+U(-.731,.77),2.929,z+dz],[2.855,.488,.769],quality=.696)
    b.walk(path(run,.903))
    # The sinuous outer walk follows the garden contours and rejoins the shrine court.
    paths=[[26.951,-47.359],[28.331,-57.821],[33.756,-68.116],[39.277,-76.762],[48.553,-76.263],
           [53.619,-65.241],[55.718,-53.589],[55.998,-45.494],[63.881,-44.831],[68.521,-40.11],
           [66.218,-32.472],[49.119,-29.49],[38.091,-30.631],[27.174,-35.125],[26.951,-47.359]]
    outline=path(smooth(paths,6),1.718).difference(pond.buffer(.246))
    join=path([(27.631,-53.247),run[0]],1.529)
    outline=outline.union(join)
    b.walk(outline.buffer(-.124));b.polygon(outline,.008,"b3a58b",GRAVEL)
    safe=safe.union(outline)
    shore(b,pond,safe,.86,.838)
    for d in np.arange(0,pond.exterior.length,1.317):
        pt=pond.exterior.interpolate(d)
        x,z=pt.coords[0]
        if safe.distance(pt)<1.022:continue
        if rnd()<.177:pine(b,[x,-.228,z],U(3.261,5.329),detail=.89,axis=U(0,6.183))
        elif rnd()<.63:hedge(b,[x,-.069,z],[.819,.677,.701],quality=.926)
    for x,z in [(48.22,-35.774),(49.269,-38.518),(58.479,-39.317),(60.133,-38.571),(48.365,-63.334)]:
        rock(b,[x,-.269,z],[1.083,1.016,1.155],moss=.687)
    for i in range(62):
        x=U(22.897,78.538);z=U(-81.296,-25.416)
        if pond.contains(Point(x,z)) or safe.distance(Point(x,z))<1.482 or x<30:continue
        bush_tree(b,[x,-.122,z],U(5.851,10.867),kind=MAPLE if i%2 else LEAF,quality=.743)
    b.metadata.setdefault('routes',[]).append([0,run,0])



def courtyard_grove(b):
    for a in np.linspace(0,tau,51):
        x=51+U(23.67,33.51)*cos(a);z=-53+U(27.33,33.51)*sin(a)
        if x<25 or (x<31 and z<-44):continue
        bush_tree(b,[x,-.271,z],U(7.135,14.33),kind=MAPLE if rnd()<.31 else LEAF,quality=.823)
        hedge(b,[x,.5,z],[2.32,1.341,2.078],quality=.923)
    for i in range(14):
        x=U(48.757,77.256);z=U(-87.247,-77.316)
        pine(b,[x,-.164,z],U(8.477,12.281),detail=.764)
    for x,z in [(24.716,-9.167),(26.443,1.923),(-23.128,-23.726),(-16.331,-2.13),(-14.893,-4.676)]:
        bush_tree(b,[x,-.251,z],U(7.737,10.621),quality=.71)
    # Memorial boulders and clipped azaleas screen the urban backdrop.
    for i in range(31):
        x=69.861+U(.191,5.941);z=-39.372+U(-25,12)
        if i%2:rock(b,[x,.494,z],[2.639,2.369,3.371],moss=.328)
        else:hedge(b,[x,1.214,z],[2.56,2.626,2.513],quality=.723)


def oyama():
    b=location("oyama","尾山神社",[.414,22.632,.017,.481,-4.483],fov=49,far=360,shadow=[0,-17.52,52.411])
    b.metadata["suns"]={"morning":[-.681,.549,.545],"day":[.394,.657,.636],"dusk":[-.559,.287,.813]}
    b.metadata.update(followShadow=True,water=-.497,waterTint=[.119,.26,.18],
                      sounds={"wild":.241,"tree":[[-7,2,-11],[17,3,-23],[33,1,-54]]},routes=[])
    area=geography("area_oyama")
    pond=max((floorplan(v)for v in area["water"] if floorplan(v).distance(Point(0,0))<76),key=lambda g:g.area)
    b.polygon(rect(-281,-283,293,286),-5.248,"788657",MOSS)
    upper=rect(-99,-176,188,7.05).difference(pond)
    b.slab(upper,-5.099,-.082,"859048",MOSS)
    # Altitude rises by about 5m from the street to the shrine precinct.
    n=28;dy=5.021/n;tread=.571
    bottom=24.222;top=bottom-n*tread
    steps(b,[0,-5.021,bottom],0,12.444,n,dy,tread,"a9927d",GRANITE,base=True,edge=None)
    paver(b,0,(top+3.721)/2,13.051,top-3.645,.017,.847,"b09b87")
    bed(b,0,6.37,14.821,4.734,"776758",STONE,-.036,5.163)
    for s in TWO:
        for j in range(n):
            y=-5.021+dy*(j+1)
            z=bottom-(j+.5)*tread
            b.box([s*6.439,y-2.496,z],[.514,5.212,tread+.001],"a19383",GRANITE)
        b.beam([s*6.431,-4.686,bottom],[s*6.431,.294,top],.618,.163,"b0a396",GRANITE,Y)
        for i in range(10):
            x=U(11.211,15.313)*s
            z=U(7.161,22.357)
            bush_tree(b,[x,-5.032,z],U(9.338,14.897),kind=MAPLE if i%2 else LEAF,quality=.754)
        fort_wall(b,(s*6.454 if s>0 else -42.541,7.727),(42.541 if s>0 else s*6.454,7.727),-5.189,.107,.13,.724)
        for x in [9.713,13.814,19.823,22.745,29.734]:
            pine(b,[s*x,-.176,5.638],U(6.379,10.231),detail=.825)
        for x in np.arange(6.734,30.81,.477):
            b.box([x*s,.641,4.014],[.171,1.412,.193],"aaa692",STONE,bevel=.017)
        b.box([18.64*s,1.371,4.016],[24.732,.195,.346],"a8a597",GRANITE,bevel=.021)
    bed(b,0,34.713,196.14,20.817,"7e7a73",SLATE,-5.041)
    paver(b,0,30.731,14.148,13.429,-5.022,.647,"b1a697")
    bed(b,0,54.132,17.861,40.281,"8f8c88",SLATE,-5.031)
    for x in [-4.261,4.261]:
        bed(b,x,53.992,1.612,39.8,"ada69a",GRANITE,-5.016)
    torii(b,[0,-5.021,27.849],8.677,8.842,"486969")
    b.walk(rect(-3.421,24.162,3.442,58.643),-5.021)
    b.walk(rect(-5.942,4.029,5.921,top+.093))
    shinmon(b)
    paver(b,0,-2.132,12.884,12.883,-.021,.716,"a6907e")
    for x in [-4.262,0,4.262]:
        w=1.71 if x else 3.827
        b.walk(rect(x-w/2,-4.528,x+w/2,4.17))
    bed(b,0,-23.653,57.44,38.174,"b4a284",GRAVEL,-.038)
    paver(b,0,-23.572,3.6,38.55,-.012,.771,"c4b5a3")
    for x in [-.54,.54]:bed(b,x,-23.562,.231,38.611,"9f7965",GRANITE,.007)
    b.walk(rect(-8.997,-42.174,9.137,-4.177))
    b.walk(rect(-27.343,-45.121,-5.358,-19.131))
    b.walk(rect(5.51,-42.231,26.631,-32.771))
    b.walk(rect(22.241,-49.547,27.818,-34.418))
    b.walk(rect(8.912,-25.691,24.911,-19.977))
    bed(b,-16.373,-43.923,26.918,6.317,"b7a78f",GRAVEL,-.012)
    bed(b,16.673,-45.92,24.032,9.641,"b8a28a",GRAVEL,-.021)
    haiden(b)
    # Ablution pavilion with a suspended bamboo feed and individual dippers.
    with b.at([8.115,0,-14.74]):
        tile_roof(b,[0,2.883,0],6.217,4.784,1.547,1.,VERDIGRIS)
        for s in TWO:
            for t in TWO:b.box([s*2.168,1.455,t*1.412],[.178,2.917,.177],TEAK,WOOD)
        b.box([0,.365,0],[3.875,.711,1.719],"858779",GRANITE,bevel=.072)
        b.box([0,.735,.041],[3.485,.059,1.318],"739c98",GLAZE)
        for z in [-.624,.66]:
            b.rod([-1.971,.847,z],[1.971,.847,z],.043,"c09747",WOOD,m=12,cap=True)
            for x in np.linspace(-1.518,1.518,7):
                with b.at([x,.903,z],-.167):
                    b.rod([0,0,.351],[0,0,-.27],.013,"b2924f",WOOD,m=8)
                    b.lathe([0,-.016,-.214],[(0,0),(.009,.066),(.062,.072),(.063,.062),(.023,.051)],"c6954b",BRASS,16)
        b.barrier(0,0,5.112,3.617)
    for x in [2.683,-2.683]:
        b.box([x,.792,-6.074],[.139,1.571,.132],"604538",WOOD)
        b.barrier(x,-6.074,.359,.313)
    b.roof(8.12,-14.74,6.311,4.832)
    for x,z,r in [(-10.363,-13.079,5.577),(-17.625,-32.891,6.183),(12.384,-28.951,5.374),(18.947,-15.169,5.143)]:
        b.barrier(x,z,r*1.742,r*1.762)
        b.polygon(Point(x,z).buffer(r),.013,"88994b",MOSS)
        for t in range(6):
            a=t*2.429
            xx=x+cos(a)*r*.51;zz=z+sin(a)*r*.51
            if t%2:pine(b,[xx,0,zz],U(7.334,13.938),detail=.916,bend=.126)
            else:bush_tree(b,[xx,0,zz],U(5.516,10.485),kind=MAPLE if t%4 else CHERRY,quality=.861)
            hedge(b,[x+cos(a)*r*.781,.417,z+sin(a)*r*.781],[1.489,.971,1.423],quality=.88)
        for t in range(18):
            a=t*tau/18
            rock(b,[x+r*cos(a),.037,z+r*sin(a)],[.894,.471,.427],a=-a+pi/2,moss=.447,detail=.688)
    for s in TWO:
        for z in [-6.93,-22.231,-39.772]:toro(b,[s*3.57,0,z],2.476)
    oyama_garden(b,pond)
    courtyard_grove(b)
    for i in range(80):
        x=U(-36.251,64.544);z=U(-90.773,2.861)
        if x<-30 or z<-78 or x>21 and z>-21 or (x>14 or x<-14) and z<-53:
            bush_tree(b,[x,-.276,z],U(7.17,14.8),kind=LEAF if i%3 else MAPLE,quality=.683)
    backdrop(b,"area_oyama",rect(-30.992,-63.378,68.215,25.022),198,False,-5.161)
    for x in [-12,13]:
        with b.at([x,-5.089,41.713],pi*.5*(-1 if x>0 else 1)):
            for z in [0,6.484,12.861]:
                with b.at([z,0,0]):house(b,O,6.411,6.58,2,"tea",1,2)
    points(b,torii=[.614,44.271,.037,.323,-5.021],glass=[.011,22.593,.0,.687,-4.483],
           arch=[-1.423,7.315,-.102,.136,0],hall=[.123,-27.791,.033,.172,0],
           offering=[-.902,-40.338,-.129,.395,0],fortune=[-18.321,-41.333,.467,.077,0],
           garden=[34.846,-51.872,-1.361,-.171,0])
    b.metadata["routes"].append([-5.021,[[0,45.362],[0,23.516],[0,2.139],[0,-40.377],[0,-44.947]],1.211])
    return b
