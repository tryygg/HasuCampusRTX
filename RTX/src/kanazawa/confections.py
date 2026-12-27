"""Small-batch pastry, pouring equipment and ceramics. Dimensions are in metres."""
from kitchen import *


def cream_ridge(b,p,r,h,c="fff1d5",turns=2.61,m=24,lobes=6):
    """A continuous ribbon from a star nozzle. The last turn narrows to the lifted tip."""
    with b.at(p):
        u=np.linspace(0,1,round(31*turns)+1)
        a=tau*(u*turns-.118)
        d=.67*r*(1-u**1.39)
        core=r*(.378-.071*u-.299*u**8)
        tip=np.maximum(0,(u-.839)/.161)
        path=np.stack([d*np.cos(a)-.156*r*tip**2,
                       h*(.076+.799*u+.125*tip**1.7),d*np.sin(a)],1)
        tangent=norm(np.gradient(path,axis=0))
        guide=np.stack([np.cos(a),0*a,np.sin(a)],1)
        side=norm(np.cross(tangent,guide))
        out=norm(np.cross(side,tangent))
        v=np.linspace(0,tau,m+1)[None,:]
        phase=(v+.63*u[:,None])*lobes
        amp=(.981+.139*np.cos(phase)+.032*np.cos(2*phase))*core[:,None]
        cross=out[:,None]*np.cos(v[:,:,None])-side[:,None]*np.sin(v[:,:,None])
        cross[:,:,1]*=min(1.15,.49*h/(turns*r*.297)+.265)
        surface=path[:,None]+amp[:,:,None]*cross
        # Close the cut at the underside and the tiny open end with smooth, tucked-in rings.
        ends=np.repeat(path[[0,-1],None,:],m+1,1)
        b.grid(np.concatenate([ends[:1],surface,ends[1:]]),c,PASTE,smoothx=True)
        b.lathe(O,[(0,0),(0,r*.792),(.155*h,r*.813),(.369*h,r*.635),
                   (.628*h,r*.373),(.858*h,r*.111),(.874*h,0)],c,PASTE,m=m)


def herb(b,p,r=.031):
    with b.at(p):
        for j,a in enumerate((-.767,.414,1.793)):
            with b.at(O,a):
                u,v=np.meshgrid(np.linspace(-1,1,7),np.linspace(0,1,16))
                wid=r*v**.682*(1-v)**.77*1.18*(1+.037*np.cos(v*tau*6))
                y=r*(v*.287+.134*np.sin(pi*v)+.073*np.abs(u)*np.sin(pi*v))
                blade=np.stack([wid*u,y,v*r*(1.2-.081*j)],2)
                b.grid(blade,["608534","89a442","547d39"][j],PASTE)
                b.tube(blade[:,3]+[0,.00042,0],.00059,"b3bc64",PASTE,m=5)


def apple_slice(b,p,style=0):
    """Layered fan of poached fruit over almond filling, with a fluted pastry shell."""
    with b.at(p):
        rng=detail_rng(b,"pommes")
        for j,(height,colour) in enumerate(((.009,"b36a31"),(.014,"e5ac62"),(.006,"ad5829"),
                                              (.013,"efc986"),(.004,"ffdea0"))):
            lo=(0,.009,.023,.029,.042)[j]
            outline=[(0,.082),(-.060,-.051)]
            for t in np.linspace(-.427,.427,22):
                radius=.147+.0014*cos(59*t)
                outline.append((radius*sin(t),.082-radius*cos(t)))
            outline.append((.060,-.051))
            b.slab(Polygon(outline).buffer(.0018,quad_segs=3),lo,lo+height,colour,PASTE)
        a=np.linspace(-.435,.435,49)
        rad=.148+.0018*np.cos(60*a)
        path=np.stack((rad*np.sin(a),a*0+.043,.082-rad*np.cos(a)),1)
        b.tube(path,.0064+.00135*np.cos(a*60),"b96c29",PASTE,m=10,cap=True)
        for i in range(7):
            with b.at([0,.046,.081],(i-3)*.115):
                x,z=np.meshgrid(np.linspace(-1,1,11),np.linspace(0,1,19))
                width=(.003+.011*z)*np.sqrt(np.maximum(0,1-(2*z-1)**8))
                y=.001+.0045*(1-x*x)+.011*np.sin(z*pi)+.004*x*z
                part=np.stack([x*width,y,-.006-z*.132],2)
                colr=rng.choice(["d88336","f8b346","e59842"]) if not style else rng.choice(["aa533b","dd7953","e39448"])
                b.grid(part[:,::-1],colr,GLAZE)
                b.grid([part[:,0]-[0,.005,0],part[:,0]],"d57836",PASTE)
                b.grid([part[:,-1],part[:,-1]-[0,.008,0]],"aa5028",PASTE)
                b.tube(part[:,-1],.00124,"9e472a",PASTE,6)
        for i in range(17):
            t=rng.uniform(-.407,.407)
            r=rng.uniform(.136,.15)
            b.ellipsoid([sin(t)*r,.051,.082-cos(t)*r],[.0037,.0024,.0029],
                        rng.choice(["debd76","f7e0ac","c7954f"]),PASTE,9,4,a=t)
        for i in range(3):
            cream_ridge(b,[(i-1)*.025,.058,-.029+sin(i)*.011],.0146,.022,turns=1.95)
        herb(b,[-.006,.072,-.022],.022)


def kutani(b,p,r,h,c,accent="eba63e",style=0,filled=False):
    """Foot, foot ring, white glazed interior and a hand-painted band on the flared wall."""
    with b.at(p):
        profile=np.array([[.012,0],[0,.486],[.012,.555],[.047,.574],[.076,.546],[.108,.522],
                          [.152,.659],[.211,.739],[.286,.784],[.483,.826],[.71,.881],[.886,.951],
                          [.969,1.007],[.995,1.012],[1,.979],[.982,.942],[.912,.909],[.769,.853],
                          [.55,.799],[.321,.735],[.224,.67],[.184,.583],[.163,.259],[.164,0.]])*[h,r]
        paint=np.array([C(c)]*13+[C(GILT)]*2+[C("fff5d9")]*9)
        b.lathe(O,profile,np.repeat(paint,37,0),PORCELAIN,36)
        for y,rr in ((.067,.574),(.262,.777),(.867,.945),(.982,1.007)):
            hoop(b,r*rr,h*y,.00128,GILT,BRASS,36)
        for j in range(8):
            with b.at(O,j*tau/8+.19):
                q=np.linspace(-.316,.316,13)
                y=.423+.092*np.sin(15*q+style)
                rr=np.interp(y,profile[:14,0]/h,profile[:14,1])+.00067
                b.tube(np.stack([rr*np.sin(q),y*h,rr*np.cos(q)],1),.00091,GILT,BRASS,5)
                for i in range(5):
                    a=i*tau/5
                    dx=.118*r*sin(a)
                    dy=h*(.662+.103*cos(a))
                    dz=np.interp(dy,profile[:14,0],profile[:14,1])-.00037
                    b.ellipsoid([dx,dy,dz],[.086*r,.128*h,.00134],
                                accent if j%3 else "fbf0d2",GLAZE,8,4,rx(.269)@rz(-a))
                b.ellipsoid([0,.661*h,.884*r],[r*.066,h*.056,.00188],GILT,BRASS,8,4)
        hand=np.array([[.904,.791,0],[1.253,.861,0],[1.533,.811,0],[1.572,.637,0],
                       [1.445,.487,0],[1.087,.414,0],[.743,.294,0]])*[r,h,r]
        b.tube(hand,.111*r,c,PORCELAIN,14,4)
        b.tube(hand+[0,0,.11*r],.00119,GILT,BRASS,6,4)
        if filled:
            beverage(b,h*.851,r*.89,"a66739" if style else "3a211a",m=44)
            if style:
                # Steamed-milk leaves and a central drag ending in a small heart.
                for j in range(6):
                    for s in TWO:
                        u,v=np.meshgrid(np.linspace(-1,1,5),np.linspace(0,1,17))
                        width=np.sin(pi*v)**.746*(.061-.004*j)
                        x=(.008+(.68-.065*j)*v+u*width*.31)*s
                        z=(-.537+.166*j+.167*v+.076*np.sin(v*pi)-u*width)
                        b.grid(np.stack([r*x,h*.851+.00069+width*.0033,z*r],2),
                               "ffe6bd",PASTE,n=Y)
                a=np.linspace(0,tau,37)
                x=.232*r*np.sin(a)**3
                z=r*(.472+(.85*np.cos(a)-.354*np.cos(2*a)-.148*np.cos(3*a)-.069*np.cos(4*a))*.168)
                b.slab(Polygon(np.stack([x,z],1)),h*.851,h*.851+.00087,"fce3b6",PASTE)
                b.tube([[0,h*.851+.00069,-.039],[.0002,h*.851+.001,.002],[0,h*.851+.00086,.033]],
                       [.00035,.00116,.00051],"ffe7c0",PASTE,7,4)
            rng=detail_rng(b,"roast")
            for j in range(38):
                a=rng.uniform(.389,2.043)
                rr=r*rng.uniform(.736,.871)
                b.ellipsoid([rr*cos(a),h*.851+.00078,rr*sin(a)],[rng.uniform(.00036,.00173),.00072,.00124],
                            "f5d9a8" if style else "945630",GLAZE,8,4)


def cafe_plate(b,p,style=1):
    with b.at(p),detail_scope(b,"kanazawa-cup"):
        c="23558a" if style else "537d71"
        plate(b,O,.116,.018,WHITE)
        for radius,colour,y in ((.105,c,.01461),(.108,GILT,.01538),(.072,c,.00689)):
            hoop(b,radius,y,.00132,colour,GLAZE,40)
        with b.at([0,.0058,0],pi+.098):
            kutani(b,O,.056,.091,c,"eaca68" if style else "eccb94",style,True)
        spoon(b,[.006,.0123,-.067],"ceac75",pi)
        plate(b,[-.264,.0,.0],.122,.024,"f7eee2")
        apple_slice(b,[-.26,.008,.004],style)
        cream_ridge(b,[-.192,.008,.038],.028,.052)
        glass(b,[.146,0,.097],"c6c3c2",.101,.136,coaster=True)


def scale_and_cone(b,p):
    """A paper filter sits inside the ribbed glass wall, with a real hollow outlet."""
    with b.at(p):
        with b.at([0,0,-.027]):
            b.box([0,.012,0],[.192,.024,.218],"313033",METAL,bevel=.009)
            b.box([0,.025,.025],[.184,.008,.158],"444044",PLAIN,bevel=.004)
            b.box([0,.024,-.083],[.081,.005,.028],"192526",WINDOW,bevel=.002)
            with b.at([0,.0275,-.083],rx(-pi/2)):
                b.label(O,.067,.017,"02.31   144.8","caeadc",pi,ts="sans")
            for s in TWO:
                b.rod([s*.068,.023,-.084],[s*.068,.027,-.084],.009,"a29379",METAL,m=24,cap=True)
        with b.at([0,.029,0]):
            b.lathe(O,[(.003,0),(0,.044),(.002,.058),(.008,.066),(.035,.066),(.084,.055),
                       (.108,.043),(.13,.041),(.144,.044),(.144,.041),(.137,.039),(.113,.039),
                       (.079,.054),(.035,.063),(.011,.063),(.005,.055),(.005,0)],"d7edf4",GLASS,40)
            b.lathe([0,.005,0],[(0,.049),(.006,.062),(.027,.062),(.059,.055),(.059,0)],
                    "6f3720",GLAZE,40)
            beverage(b,.064,.055,"67331d")
            for i in range(4):
                y=.038+i*.015
                q=.067-.232*(y-.034)
                with b.at([0,y,0],pi):
                    b.box([0,0,q],[.017 if i%2 else .028,.00164,.00136],"efeadf",GLAZE,bevel=.0005)
            b.tube([[-.039,.124,0],[-.082,.134,0],[-.106,.119,0],[-.112,.067,0],
                    [-.091,.049,0],[-.057,.055,0]],.0081,DARK,WOOD,14,5)
            b.ring([0,.119,0],.042,.0044,"634332",WOOD,34,9)
            b.lathe(O,[(.144,.019),(.144,.087),(.148,.092),(.154,.09),(.156,.021),(.144,.019)],
                    "90532b",WOOD,40)
            b.lathe(O,[(.139,.009),(.15,.014),(.161,.024),(.264,.091),(.271,.093),
                       (.273,.089),(.163,.022),(.148,.007),(.139,.007)],"a4c6cd",GLASS,m=40)
            for j in range(24):
                u=np.linspace(0,1,16)
                a=j*tau/24-.642*u
                radius=.024+.067*u
                b.tube(np.stack([radius*np.cos(a),.161+.103*u,radius*np.sin(a)],1),
                       .0019,"bddee5",GLASS,m=6)
            b.tube([[-.086,.254,0],[-.123,.26,0],[-.129,.226,0],[-.102,.192,0],
                    [-.041,.184,0]],.0064,"c1d9dd",GLASS,12,5)
            a,u=np.meshgrid(np.linspace(0,tau,73),np.linspace(0,1,6))
            radius=.012+.0749*u+(.0016+.0005*np.sin(2*a))*np.cos(24*a)
            cone=np.stack([radius*np.cos(a),.152+.122*u+.0035*np.sin(a-.134)*u**5,radius*np.sin(a)],2)
            b.grid(cone,"eed5a6",WASHI,smoothx=True)
            b.grid(cone[:,::-1]*[.979,1,.979],"e4c598",WASHI,smoothx=True)
            b.tube(cone[-1],.00118,"f8e1b6",WASHI,6)
            b.lathe(O,[(.152,.008),(.243,.066),(.241,.059),(.239,.041),(.244,.025),(.248,0)],
                    "60331d",PASTE,36)
            rng=detail_rng(b,"bloom")
            for i in range(57):
                x=rng.uniform(.002,.052);a=rng.random()*tau
                b.ellipsoid([x*cos(a),.239+abs(x-.036)*.27,x*sin(a)],
                            [rng.uniform(.001,.004),.002,.0024],rng.choice(["9b5b2c","8b491d","c58543"]),
                            GLAZE,8,4,a=a)


def kettle(b,p,c="b9ae90"):
    with b.at(p):
        b.lathe(O,[(0,0),(0,.068),(.004,.08),(.011,.084),(.032,.086),(.068,.082),
                   (.127,.067),(.158,.056),(.169,.058),(.177,.063),(.179,.06),(.177,.049),
                   (.171,0)],c,METAL,42)
        b.lathe(O,[(.177,.062),(.182,.063),(.19,.045),(.193,.029),(.193,0)],"867454",BRASS,36)
        for y,r in ((.021,.086),(.031,.086),(.041,.085)):
            b.ring([0,y,0],r,.00157,"bdac89",BRASS,36,6)
        b.rod([0,.191,0],[0,.211,0],.008,DARK,WOOD,s=.013,m=24,cap=True)
        b.ellipsoid([0,.21,0],[.023,.011,.023],DARK,WOOD,24,8)
        b.tube([[.052,.153,0],[.128,.186,0],[.151,.151,0],[.133,.062,0],[.075,.039,0]],
               [.0075,.009,.009,.008,.008],c,METAL,14,6)
        b.tube([[.107,.185,0],[.141,.178,0],[.153,.139,0],[.142,.09,0],[.128,.056,0]],
               [.012,.017,.015,.014,.011],"603b27",WOOD,18,6,cap=True)
        spout=np.array([[-.077,.035,0],[-.126,.048,0],[-.149,.119,0],[-.177,.173,0],
                        [-.206,.196,0],[-.232,.204,0],[-.244,.201,0]])
        b.tube(spout,[.018,.014,.011,.009,.008,.007,.006],c,METAL,24,7)
        b.rod(spout[-1],spout[-1]+[.001,.0002,0],.0045,"47332a",PLAIN,m=24,cap=True)


def grinder(b,p):
    with b.at(p):
        b.box([0,.041,0],[.239,.082,.29],"513d33",WOOD,bevel=.011)
        b.box([0,.041,-.15],[.207,.062,.019],"794729",WOOD,bevel=.005)
        b.ellipsoid([0,.043,-.171],[.013,.013,.019],"b09768",BRASS,24,9)
        b.rod([0,.081,0],[0,.288,0],.106,"2f3331",METAL,s=.086,m=36,cap=True)
        b.lathe(O,[(.26,.082),(.279,.109),(.298,.114),(.317,.105),(.322,.066),(.341,.061)],
                "b39a69",BRASS,36)
        for j in range(26):
            with b.at(O,j*tau/26):
                b.box([0,.295,.112],[.009,.023,.008],"847147",BRASS,bevel=.003)
        b.tube([[0,.218,-.088],[0,.205,-.139],[0,.136,-.149]],.026,"a69e85",METAL,24,4)
        b.lathe(O,[(.335,.056),(.43,.104),(.557,.104),(.564,.108),(.568,.102),
                   (.562,.099),(.434,.099),(.341,.05)],"bdd8d5",GLASS,36)
        b.lathe(O,[(.336,.05),(.432,.096),(.467,.096),(.47,0)],"663322",PASTE,32)
        rng=detail_rng(b,"beans")
        for j in range(165):
            r=rng.random()**.5*.092;a=rng.random()*tau
            b.ellipsoid([r*cos(a),.467+(.093-r)*.213,r*sin(a)],[.007,.0047,.009],
                        rng.choice(["472a1f","633929","8b5737"]),PASTE,8,5,rng.random()*pi)
        b.rod([0,.565,0],[0,.578,0],.11,"423634",METAL,m=36,cap=True)
        b.rod([0,.576,0],[0,.594,0],.018,"876238",BRASS,m=24,cap=True)


def paper_fan(b,p):
    with b.at(p):
        b.box([0,.012,0],[.232,.024,.138],"895d3b",WOOD,bevel=.006)
        for j in range(15):
            with b.at([0,.027,(j-7)*.006],rx(.024*(7-j))):
                t=np.linspace(-.72,.72,26)
                x=np.sin(t)*.142
                y=np.cos(t)*.142
                arc=np.stack((x,y,x*0),1)
                b.grid([arc*.049,arc],"dfb888" if j%2 else "f2dbb4",WASHI)
                b.tube(arc,.00122,"fce6bf",WASHI,5)
        for s in TWO:
            b.box([0,.054,s*.056],[.208,.096,.011],"aa7144",WOOD,bevel=.006)
        b.label([0,.067,-.063],.143,.034,"珈琲濾紙","f4d5a1",a=pi,ts="brush")


def roast_jar(b,p,j):
    """Six shelf profiles. Keep each painted ticket on the planar shelf rail, off the curved glass."""
    with b.at(p):
        rng=detail_rng(b,"canister")
        kind=j%6
        h=rng.uniform(.17,.244)
        r=rng.uniform(.072,.089)
        if kind==0:
            plate(b,O,.122,.019,"f6efe0")
            with b.at([0,.006,0],rng.uniform(-.33,.29)):
                kutani(b,O,.061,.102,["384f64","57797a","93392c"][j//6%3],GILT,j)
        elif kind==1:
            b.lathe(O,[(0,0),(.0,r*.89),(.011,r),(.036,r*1.017),(h-.057,r),(h-.031,r*.861),
                       (h-.026,r*.781),(h-.013,r*.802),(h-.013,0)],"bbd4d0",GLASS,32)
            b.lathe(O,[(.006,0),(.006,r*.83),(.014,r*.963),(h*.646,r*.966),(h*.694,0)],
                    "69422d",PASTE,32)
            b.rod([0,h-.024,0],[0,h,0],r*.858,"7c4625",WOOD,m=32,cap=True)
            for i in range(45):
                a=rng.random()*tau
                b.ellipsoid([r*.94*cos(a),rng.uniform(.018,h*.656),r*.94*sin(a)],
                            [.009,.005,.006],rng.choice(("503328","7c462d","92502a")),PASTE,8,4,a=-a)
        elif kind==2:
            b.lathe(O,[(0,0),(.0,r*.669),(.007,r*.667),(.046,r*.958),(.081,r),(h*.76,r*.902),
                       (h*.917,r*.712),(h,r*.807),(h,r*.768),(h*.874,r*.64),(h*.783,0)],
                    ["2b4e68","804532","be8f4c","6f8468"][j//6%4],PORCELAIN,32)
            for y,q in ((.446,.999),(.755,.911),(.981,.803)):
                hoop(b,r*q,h*y,.00228,GILT,BRASS,32)
            b.tube([[r*.757,h*.866,0],[1.316*r,h*.847,0],[1.504*r,h*.579,0],[.919*r,h*.294,0]],
                   .009,IVORY,PORCELAIN,12,5)
        elif kind==3:
            b.lathe(O,[(0,0),(0,r*.821),(.013,r*.941),(.019,r),(h-.021,r),(h-.019,0)],
                    ["40525a","ae643e","94574a"][j//6%3],METAL,32)
            b.rod([0,h-.045,0],[0,h-.01,0],r*1.027,GILT,BRASS,m=32,cap=True)
            b.rod([0,h-.01,0],[0,h,0],r*.376,"583923",WOOD,m=24,cap=True)
            for y in (.031,.043):
                hoop(b,r,y,.002,GILT,BRASS,32)
            b.box([0,h*.516,r+.001],[.048,h*.425,.006],"ede6cd",WASHI,bevel=.002)
            b.label([0,h*.519,r+.005],.024,h*.352,"焙煎","553924",vertical=True,ts="brush")
        elif kind==4:
            for i in range(3):
                with b.at([0,.034*i,0],.791*i):
                    b.lathe(O,[(0,r*.539),(.01,r*.551),(.021,r*.806),(.038,r*.971),(.062,r*1.112),
                               (.063,r*1.04),(.039,r*.91),(.016,r*.539),(.01,0)],
                            ["617d78","f2ddbe","55697a"][(i+j)%3],PORCELAIN,32)
                    hoop(b,r*1.071,.06,.00146,GILT,BRASS,32)
        else:
            b.lathe(O,[(.003,0),(0,r*.604),(.016,r*.721),(.031,r*.752),(h*.433,r*.791),
                       (h*.576,r*.73),(h*.722,r*.432),(h*.815,r*.371),(h*.908,r*.368),
                       (h*.935,r*.41),(h*.953,r*.394),(h*.953,0)],
                    ["734733","8b916f","dbb985","456e70"][j//6%4],PORCELAIN,32)
            b.rod([0,h*.936,0],[0,h,0],r*.335,"92613e",WOOD,m=24,cap=True)
            for y in (.28,.335,.386):
                hoop(b,r*(.704+.199*y),h*y,.00178,"d1a966",BRASS,32)


def coffee_cabinet(b,w,h):
    with detail_scope(b,"castle-cabinet"):
        for j in range(5):
            with b.at([(j-2)*w/5,0,0]):
                span=w/5
                b.box([0,1.521,-.274],[span-.012,3.006,.109],"493026",WOOD,bevel=.014)
                b.box([0,.577,0],[span-.012,1.152,.573],"39271f",WOOD,bevel=.009)
                for s in TWO:
                    b.box([s*(span/2-.029),1.996,0],[.057,1.874,.577],DARK,WOOD,bevel=.007)
                for i in range(5):
                    y=1.202+i*.354
                    b.box([0,y-.024,.021],[span-.038,.048,.547],"73513b",WOOD,bevel=.006)
                    b.box([0,y-.004,.292],[span-.085,.009,.013],"a88553",BRASS,bevel=.003)
                    if i==4:
                        b.box([0,y+.158,.032],[span-.081,.31,.466],"4d3427",WOOD,bevel=.008)
                        b.box([0,y-.057,.227],[span-.146,.019,.054],"ffdf95",MILK,bevel=.005)
                        if j==2:b.label([0,y+.164,.277],1.231,.209,"金澤屋珈琲店","f9deaa",ts="brush")
                        continue
                    if j==2 and i in (1,2):
                        b.box([0,y+.14,.071],[1.327,.28,.061],"996d43",WOOD,bevel=.011)
                        b.box([0,y+.14,.107],[1.264,.244,.018],"304037",PLAIN)
                        for k,word in enumerate((("利家","百万石","金澤珈琲"),("兼六園","加賀美人","極み"))[i-1]):
                            b.label([.413*(k-1),y+.144,.119],.298,.088,word,"f8efd7",ts="brush")
                        continue
                    for k in range(4):
                        x=(k-1.5)*.345
                        tag=(j*11+i*7+k*5)%47
                        with b.at([x,y,.048+U(-.021,.026)],U(-.287,.34)):
                            roast_jar(b,O,tag)
                        if (j+i+k)%3==0:
                            b.box([x,y-.021,.304],[.219,.047,.012],"b89763",BRASS,bevel=.004)
                            b.box([x,y-.021,.312],[.207,.037,.005],"f7e7bf",WASHI)
                            b.label([x,y-.021,.316],.152,.028,
                                    ["九谷焼","香り","加賀","深煎り","手仕事","本日の豆"][tag%6],DARK,ts="brush")


def pair_blinds(b,p,w,h=.411):
    with b.at(p):
        for j in range(19):
            b.box([0,-j*h/19,0],[w,.027,.034],"a5835d",WOOD,a=rx(.312),bevel=.003)
        for s in TWO:
            x=s*(w/2-.137)
            b.rod([x,0,.023],[x,-h,.023],.0049,"573929",SILK,m=8)
        b.box([0,-h,.009],[w+.021,.037,.064],DARK,WOOD,bevel=.004)
        b.tube([[w*.463,-.018,.031],[w*.458,-h-.313,.037],[w*.451,-h-.326,.035],
                [w*.444,-h-.307,.034],[w*.444,-.018,.031]],.0037,IVORY,SILK,7)


def service_end(b,p,w=1.57):
    with b.at(p):
        b.box([0,1.471,.053],[w,2.932,.139],"48332c",WOOD,bevel=.012)
        for side in TWO:
            x=side*(w*.25-.014)
            b.box([x,1.157,.147],[w*.49-.041,2.288,.049],"6a462f",WOOD,bevel=.009)
            b.box([x,1.528,.178],[w*.384,1.375,.023],"d1c5a5",SHOJI)
            for j in range(6):
                b.box([x+(j-2.5)*w*.052,1.531,.202],[.013,1.383,.026],DARK,WOOD,bevel=.003)
            for i in range(4):
                b.box([x,.884+i*.439,.204],[w*.411,.018,.026],DARK,WOOD,bevel=.003)
            x=.054*side
            b.rod([x,.832,.244],[x,1.124,.244],.014,"b69a62",BRASS,m=24,cap=True)
            for y in (.847,1.107):
                b.rod([x,y,.157],[x,y,.244],.012,"8e6c45",BRASS,m=24)
        b.label([0,2.609,.126],.738,.099,"金澤屋","edd9ad",ts="brush")


def cafe_chair(b,p,facing=0,wood="c89a68",fabric="5e574c",style="arc"):
    """Steam-bent top rail with splayed legs. The inside of the seat faces local -Z."""
    with b.at(p,facing):
        # Paired bentwood seats in the teahouse have a narrower waist and cushion.
        narrow=style=="cross"
        width=.402 if narrow else .459
        foot=.182 if narrow else .211
        b.box([0,.398,0],[width,.048,.434],wood,WOOD,bevel=.022)
        b.box([0,.442,0],[width-.006,.061,.427],fabric,SILK,bevel=.028)
        piping(b,width-.021,.418,.446,.038,.0028,col(fabric,WHITE,.21))
        for s in TWO:
            for t in TWO:
                a=[s*foot,.011,t*.208]
                q=[s*(foot-.027),.408,t*.171]
                b.rod(a,q,.015,wood,WOOD,s=.021,m=24)
                b.rod([a[0],.001,a[2]],a,.015,"413635",PLAIN,m=24,cap=True)
                b.rod([s*(foot-.008),.151,t*.199],[s*(foot-.008),.151,0],.01,wood,WOOD,m=16)
            b.rod([s*(foot-.012),.169,0],[0,.169,0],.0105,wood,WOOD,m=16)
            waist=.178 if narrow else .206
            b.tube([[s*.18,.352,.156],[s*waist,.537,.194],[s*.211,.674,.212],[s*.174,.817,.224]],
                   [.021,.017,.015,.018],wood,WOOD,m=24,fac=5)
        if style=="arc":
            a=np.linspace(-1.853,1.853,43)
            contour=np.stack([.263*np.sin(a),.68+.159*np.cos(a),.053+.204*np.cos(a)],1)
            b.tube(contour,.0187+.0033*np.sin(a)**2,wood,WOOD,m=24,cap=True)
            for s in TWO:
                b.tube([[s*.213,.392,.032],[s*.235,.513,.021],[s*.249,.632,-.004]],.015,wood,WOOD,24,4)
                b.rod([0,.407,.174],[s*.129,.817,.224],.012,wood,WOOD,m=24)
        elif style=="cross":
            for s in TWO:
                arch=np.array([[s*.179,.414,.186],[s*.168,.633,.206],[0,.79,.236],
                               [-s*.146,.876,.218],[-s*.203,.873,.207]])
                arch[:,2]+=s*.0091
                b.tube(arch,[.018,.015,.011,.014,.017],wood,WOOD,m=20,fac=6,cap=True)
            a=np.linspace(-.231,.231,23)
            path=np.stack([a,.907-.863*a*a,.247-.831*a*a],1)
            b.tube(path,.017,wood,WOOD,m=24,cap=True)
            b.ellipsoid([0,.782,.248],[.014,.014,.009],GILT,BRASS,16,6)
        else:
            for j in range(9):
                x=(j-4)*.044
                b.rod([x,.4,.186],[x,.845,.235-.24*x*x],.0097,wood,WOOD,m=16)
            b.box([0,.844,.222],[.441,.049,.046],wood,WOOD,bevel=.017)
        b.barrier(0,.019,.55 if narrow else .699,.674)


def ikebana(b,p,scale=1):
    """A deep stoneware urn with a fan of winter stems and dried seed pods."""
    with b.at(p),detail_scope(b,"tsubo"):
        profile=np.array([[.003,0],[0,.149],[.019,.167],[.057,.199],[.199,.257],[.346,.282],
                          [.474,.26],[.554,.223],[.567,.228],[.579,.234],[.586,.221],
                          [.579,.21],[.562,.208],[.461,.238],[.296,.252],[.276,0]])
        b.lathe(O,profile*scale,"8c8982",GRANITE,m=42)
        b.ring([0,.582*scale,0],.224*scale,.008*scale,"857663",GLAZE,38,8)
        b.rod([0,.407*scale,0],[0,.421*scale,0],.2*scale,"4b3930",MOSS,m=28,cap=True)
        for j in range(19):
            with b.at(O,U(-pi,pi)):
                reach=U(.134,.631)*scale
                high=U(1.18,2.168)*scale
                t=np.linspace(0,1,13)
                pts=np.stack([.082*scale+reach*t**1.373+.022*np.sin(9*t+j),
                              .397*scale+(high-.397*scale)*t,.026*np.sin(j+t*15)],1)
                b.tube(pts,.007*scale*(1-.85*t),"5c4030",BARK,7)
                for q in (6,8,9,10):
                    stem=pts[q]
                    sign=choose(TWO)
                    end=stem+np.array([U(-.058,.179),U(.137,.36),sign*U(.074,.284)])*scale
                    branch=[stem,stem*.38+end*.62+[0,-.036,.024],end]
                    b.tube(branch,[.0037,.002,.0012],"624532",BARK,6,3)
                    for i in range(2):
                        a=U(-pi,pi)
                        tip=end+[.067*scale*sin(a),U(.045,.104)*scale,.067*scale*cos(a)]
                        b.rod(end,tip,.00189,"644c36",BARK,s=.00093,m=5)
                        if rnd()>.21:
                            b.ellipsoid(tip,np.array([.0112,.017,.0134])*scale,
                                        choose(["57402e","583726","8c6240"]),FOOD,9,5,rx(a))


def soft_cream(b,p,r,h,colour,foil=None):
    """A continuous ridged helix. Gold leaf uses the identical profile under its creases."""
    with b.at(p):
        def shape(a,t,crinkle=0):
            phase=t*4.053*tau-a
            groove=.912+.126*np.sin(phase)+.033*np.cos(phase*2.0)-.019*np.sin(3*phase)
            groove+=.023*np.cos(6*phase+2*a)+.015*np.cos(8*phase+3*a)
            width=r*(1-t**1.538)**.646
            turn=(.029+.214*t**8)*r
            lean=np.minimum(1,t*13.4)
            radius=width*(groove*.87+.136)*(.843+.157*lean)+crinkle
            return np.stack([radius*np.cos(a)-turn*np.cos(3.4*t),
                             t*h+.005*h*np.cos(6*a-t*.35)*(1-t),
                             radius*np.sin(a)+turn*np.sin(5.7*t)],2)
        a,t=np.meshgrid(np.linspace(0,tau,51),np.linspace(0,1,89))
        body=shape(a,t)
        b.grid(body,colour,PASTE,smoothx=True)
        b.grid([body[0]*[.04,0,.04],body[0]],colour,PASTE)
        if foil is not None:
            u,v=np.meshgrid(np.linspace(-1,1,44),np.linspace(0,1,66))
            a=foil+1.289*u+.094*np.sin(v*13)+.119*np.sin(u*12+v*24)*u**6
            t=.042+.836*v+(.032*np.sin(u*6.23)+.009*np.cos(29*u))*(v**4+(1-v)**4)
            wrinkles=np.sin(41*u+11*v)*np.cos(36*v-17*u)+.473*np.sin(97*v+29*u)
            sheet=shape(a,t,.00089+.000414*wrinkles)
            b.grid(sheet,"f0c44e",BRASS,shade=.946+.108*wrinkles+.061*np.cos(9*u-17*v))
            for edge in (sheet[:,0],sheet[:,-1],sheet[0],sheet[-1]):
                b.tube(edge,.000487,"ffe598",BRASS,5)
            # Tiny detached flecks sit directly on the exposed ridges.
            rng=detail_rng(b,"gold-leaf")
            for i in range(23):
                a0=foil+rng.choice(TWO)*rng.uniform(1.321,2.147)
                v0=rng.uniform(.094,.741)
                aa,t0=np.meshgrid(np.linspace(a0-.069,a0+.07,4),np.linspace(v0,v0+.029,4))
                b.grid(shape(aa,t0+.005*np.sin(aa*36),.00091),"dfb549",BRASS)


def matcha_flute(b,p):
    """Tapered footed glass. Each ingredient meets the inside profile below the lip."""
    with b.at(p),detail_scope(b,"yanagi"):
        b.box([0,.002,0],[.183,.004,.169],"c5a349",CLOTH,bevel=.0017)
        with b.at([0,.004,0]):
            profile=[(0,.062),(.002,.068),(.006,.067),(.009,.058),(.014,.027),(.019,.018),
                     (.036,.012),(.081,.012),(.093,.016),(.112,.029),(.127,.035),(.18,.043),
                     (.234,.051),(.293,.061),(.331,.074),(.333,.074),(.333,.071),(.296,.059),
                     (.235,.048),(.183,.04),(.13,.032),(.115,.024),(.109,0)]
            b.lathe(O,profile,"c4d4d1",GLASS,44)
            b.ring([0,.331,0],.073,.00176,"ece6ce",GLASS,44,7)
            b.ring([0,.005,0],.066,.0019,"dde8e4",GLASS,36,7)
            heights=[.115,.13,.183,.235,.296,.333]
            radii=[.024,.032,.04,.048,.059,.071]
            levels=[.115,.159,.184,.201,.229,.256,.284,.303,.318,.329]
            colors=["597331","6d942f","743226","8e5c36","fbf1d3","7c4835","e8bf7a","f7e7bd","87a736"]
            for j,c in enumerate(colors):
                lo,hi=levels[j:j+2]
                a,v=np.meshgrid(np.linspace(0,tau,41),np.linspace(0,1,5))
                def boundary(y,i):
                    return y+min(.0025,(.33-y)*.36,(y-.115)*.3)*np.sin(5*a+i*3.181)
                y=boundary(lo,j)*(1-v)+boundary(hi,j+1)*v
                r=np.interp(y,heights,radii)-(.0043 if j in (2,3,5,6) else .00063)
                rim=np.stack([r*np.cos(a),y,r*np.sin(a)],2)
                b.grid(rim,c,PASTE if j>2 else GLAZE,smoothx=True)
                b.grid([rim[-1],rim[-1]*[0,1,0]],c,PASTE,n=Y)
                if j not in (2,3,5,6):continue
                for i in range(23):
                    a=i*2.399
                    cy=U(lo+.002,hi-.002)
                    r=np.interp(cy,heights,radii)-.0054
                    b.ellipsoid([r*cos(a),cy,r*sin(a)],[.00473,.00551,.0077],
                                choose(("583021","742819","713628")) if j in (2,5) else choose(("a47a3c","d98745","dba549")),
                                PASTE,9,6,a=-a,irreg=.117)
            for i in range(90):
                a=U(0,tau);r=U(.009,.067)
                b.ellipsoid([r*cos(a),.3294,r*sin(a)],[.0019,.00082,.00134],
                            choose(["527c24","7c9027","a4b94c"]),PASTE,7,4)
            for i in range(9):
                with b.at([U(-.013,.01),.33,U(-.012,.012)],i*.917):
                    u,v=np.meshgrid(np.linspace(-.006,.006,5),np.linspace(-.006,.006,5))
                    b.grid(np.stack([u,.0018*np.sin(u*683+v*333+i)+.0021,v],2),"f2c850",BRASS)
        herb(b,[.088,.001,.029],.051)


def anmitsu(b,p):
    with b.at(p),detail_scope(b,"anmitsu"):
        b.box([0,.002,0],[.306,.004,.274],"37465a",SILK,bevel=.002)
        for i in range(24):
            with b.at(O,i*tau/24):
                for j in range(5):
                    a=j*tau/5
                    b.ellipsoid([.006*sin(a),.004,.125+.006*cos(a)],[.004,.0009,.0058],
                                GILT if j%2 else "d49358",SILK,7,3,a)
        b.lathe([0,.004,0],[(0,.057),(.013,.067),(.032,.096),(.054,.123),(.061,.127),
                             (.057,.12),(.035,.095),(.017,.062),(.015,0)],"d3e2e2",GLASS,44)
        b.ring([0,.063,0],.125,.00168,GILT,BRASS,44,7)
        for j in range(28):
            a=tau*j/28
            b.tube([[.064*sin(a),.018,.064*cos(a)],[.114*sin(a),.054,.114*cos(a)]],
                   .00263,"d4dedb",GLASS,6)
        b.lathe(O,[(.019,.047),(.029,.072),(.034,.078),(.034,0)],"895333",GLAZE,36)
        for j in range(15):
            a=2.399*j;r=U(.024,.078)
            b.box([r*sin(a),.041,r*cos(a)],[.031,.023,.031],"e9bc78",GLASS,a,bevel=.004)
        for j,c in enumerate(["693127","879440","735022","e4bc53","fcdeb1"]):
            a=tau*(j+.035)/5
            with b.at([.068*sin(a),.058,.068*cos(a)],a):
                b.ellipsoid(O,[.035,.032,.033],c,PASTE,24,12,irreg=.066)
                if j in (0,1):
                    for i in range(37):
                        u=U(0,tau);v=U(0,1.52)
                        b.ellipsoid([.031*cos(u)*cos(v),.031*sin(v),.031*sin(u)*cos(v)],
                                    [.005,.004,.006],C(c)*U(.66,1.264),PASTE,9,5,a=u)
        soft_cream(b,[-.027,.069,.002],.058,.137,"fff1d9",1.636)
        b.ellipsoid([.05,.101,-.047],[.022,.022,.023],"c63725",GLAZE,24,14)
        b.tube([[.05,.121,-.047],[.042,.153,-.043],[.078,.181,-.026]],.00184,"695e29",WOOD,7,6)
        herb(b,[.057,.087,.012],.035)
        for i in range(3):
            with b.at([.033+i*.012,.081,-.059],rz(-.387+i*.112)):
                b.ellipsoid(O,[.013,.053,.041],"f6a72f" if i==1 else "df8635",GLAZE,24,12,rx(.83))
