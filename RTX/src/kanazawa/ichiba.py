"""Omicho covered market and restaurant floor.

The short side streets are walkable returns, with independent fittings on both sides.
The adjacent stalls are representative of the area, not survey geometry.
"""
from kitchen import *


def roller(b,w,c,title):
    """Closed shutter with drum, interlocked slats, guides and pull handle."""
    b.box([0,1.308,-.09],[w,2.636,.158],"625f5c",METAL)
    for j in range(27):
        b.box([0,.041+j*.094,.015],[w-.128,.093,.045],C(c)*(.936+.061*cos(.51*j)),METAL,bevel=.004)
    for s in TWO:
        b.box([s*(w/2-.047),1.307,.063],[.083,2.639,.157],"605951",METAL,bevel=.008)
    b.box([0,.061,.053],[w-.114,.086,.071],"736f67",METAL,bevel=.007)
    b.box([0,2.613,.136],[w-.048,.313,.424],"394f58",METAL,bevel=.019)
    b.label([0,2.615,.353],w*.572,.197,title,"ece8db",ts="brush")
    b.box([0,1.477,.048],[.429,.611,.013],"efdcad",PAPER,bevel=.003)
    b.label([0,1.471,.057],.212,.538,"準備中","4a4540",ts="serif",vertical=True)
    b.rod([-.164,.812,.097],[.164,.812,.097],.016,"b1a58f",METAL,m=16,cap=True)
    for s in TWO:
        b.rod([s*.145,.812,.02],[s*.145,.812,.095],.012,"a79277",METAL,m=16)


def market_case(b,w,kind):
    """Deep shelf, produce risers or shallow stainless fish trays."""
    finish="694835" if kind==0 else "9f845a" if kind==1 else "658284"
    b.box([0,1.31,-.215],[w,2.72,.166],"685b4f",60)
    for s in TWO:
        b.box([s*(w*.5-.063),1.32,.179],[.126,2.652,.62],"544038",WOOD,bevel=.005)
    b.box([0,.386,.285],[w-.14,.75,.893],finish,WOOD,bevel=.013)
    b.box([0,.782,.297],[w-.106,.059,.922],"e2d3ae" if kind!=2 else "b8b6af",
          WOOD if kind!=2 else METAL,bevel=.008)
    for j in range(5):
        x=(j-2)*(w-.19)/5
        b.box([x,.414,.733],[(w-.283)/5,.599,.048],C(finish)*(.901+.19*cos(j+kind)),WOOD,bevel=.009)
        b.box([x,.657,.76],[.166,.032,.012],"46392c",METAL,bevel=.005)
    nw=max(3,round(w/.803))
    dx=(w-.188)/nw
    for i in range(nw):
        x=dx*(i-(nw-1)/2)
        b.box([x,1.611,-.106],[dx-.023,1.558,.058],("977044","f2deb2","c2d3ce")[kind],60)
        b.box([x,.708,.775],[.313,.138,.022],"f6edd4",WASHI,bevel=.004)
        words=(("煎茶","加賀棒茶","ほうじ茶","生菓子","茶葉"),
               ("加賀れんこん","金時草","さつまいも","かぼちゃ","大根"),
               ("甘えび","ぶり","のど黒","さば","かれい"))[kind]
        b.label([x,.71,.79],.276,.093,words[i%5],"76382a",ts="brush")
        if kind==0:
            for j in range(3):
                y=.819+.453*j
                b.box([x,y,.148],[dx-.009,.039,.466],"75492f",WOOD,bevel=.005)
                for k in range(4):
                    with b.at([x+(k-1.5)*dx*.211,y+.021,.247]):
                        h=.184+.091*(.5+.5*cos(i*17+j*4))
                        c=("8d6541","8a9b5f","bd8352","c7b782","647e56")[(i*3+j)%5]
                        if j==0:
                            b.box([0,h*.5,0],[.117,h,.152],c,WASHI,bevel=.01)
                            b.box([.023,h*.5,0],[.04,h+.004,.155],"eee1bc",WASHI)
                        else:
                            b.lathe(O,[(0,.061),(h*.94,.061),(h,.06),(h,0)],c,GLAZE,24)
                            b.rod([0,h-.012,0],[0,h+.012,0],.064,"5b4837",URUSHI,m=24,cap=True)
                            b.box([0,h*.462,.059],[.053,h*.611,.009],"e3d5a9",WASHI)
                        b.box([.008,h*.454,.076 if j==0 else .066],[.027,.029,.006],WINE,PAPER)
            for k in range(3):
                b.box([x+(k-1)*dx*.261,.864,.559],[.149,.103,.184],"a9784c",WASHI,bevel=.008)
                b.box([x+(k-1)*dx*.261,.864,.559],[.049,.106,.185],"d9cdad",WASHI)
        else:
            with b.at([x,.894,.363],rx(.209)):
                tray(b,O,dx-.021,.761,"e1d1ac" if kind==1 else "b7b7b5",WOOD if kind==1 else METAL)
                for j in range(3):
                    for k in range(3):
                        with b.at([(k-1)*dx*.288,.076,.224*(j-1)],.097*sin(i+j*6+k*9)):
                            q=(i+j)%5
                            if kind==1:
                                colour=["c9b482","739346","a34e48","98a246","e6dbb1"][q]
                                b.ellipsoid(O,[.081,.069,.104],C(colour)*(.98+.09*cos(k)),PASTE,10,6)
                                b.ellipsoid([0,.053,-.062],[.027,.02,.068],"5f8343",FOOD,7,4,rx(.387))
                            else:
                                b.ellipsoid(O,[.036,.039,.109],["e49263","71888c","d98459","8ba2a5","977457"][q],
                                            FOOD,12,6)
                                for u in TWO:
                                    b.ellipsoid([u*.013,.018,-.106],[.014,.008,.029],"947558",FOOD,7,4,rot(-u*.51))
                                b.ellipsoid([.014,.026,.059],[.007,.007,.007],SUMI,GLAZE,6,3)
                for s in TWO:b.box([0,.055,s*.368],[dx-.023,.095,.02],"b4a68b",WOOD,bevel=.004)
            b.box([x,.839,.359],[dx-.047,.052,.728],"6f5140",WOOD)
            b.box([x,1.38,.063],[dx-.053,.041,.342],"76553e",WOOD,bevel=.004)
            for k in range(2):
                b.box([x+(k-.5)*dx*.459,1.534,.055],[dx*.43,.258,.238],
                      ("bb8953","ded8c8","8e5f42")[(k+i)%3],WASHI,bevel=.01)
                b.box([x+(k-.5)*dx*.459,1.544,.178],[.124,.061,.014],"ece1c3",PAPER)
                b.box([x+(k-.5)*dx*.459,1.55,.19],[.07,.013,.01],"53716a",PAPER)
            b.box([x,1.973,-.066],[dx*.321,.464,.032],"f6dba9",WASHI)
            b.label([x,1.976,-.046],.141,.396,words[i%5],"552e29",ts="brush",vertical=True)
    for j in range(3):
        litbar(b,(j-1)*w*.318,2.406,.526,w*.289,.099,h=.038)
    for s in TWO:
        b.box([s*(w/2-.117),2.423,.323],[.049,.06,.86],"705333",WOOD)
    b.box([0,2.449,.374],[w-.123,.051,.184],"7e5d42",WOOD,bevel=.006)


def canopy(b,w,c,name,depth=.966):
    """Tensioned awning with a sewn valance, a roller and two triangular stays."""
    x,y=np.meshgrid(np.linspace(-.5,.5,49),np.linspace(0,1,9))
    q=np.stack([w*x,2.962-.329*y-.042*np.sin(y*pi)+.009*np.sin(15*x)*y,.018+y*depth],2)
    b.grid(q,c,CLOTH)
    q=np.stack([w*x,2.653-.361*y+.012*np.sin(x*18+1)*y,.012+depth+.005*np.cos(47*x+2*y)],2)
    b.grid(q,c,CLOTH,shade=.964+.037*np.sin(x*46+.6*y))
    b.tube(q[-1],.007,C(c)*.741,SILK,7)
    b.rod([-w*.5,2.653,depth],[w*.5,2.653,depth],.024,"c3b59c",METAL,m=24,cap=True)
    for s in TWO:
        x=s*(w/2-.061)
        b.rod([x,2.924,0],[x,2.649,depth],.018,"998f79",METAL,m=16)
        b.rod([x,2.237,.03],[x,2.635,depth],.014,"ada291",METAL,m=16)
        b.box([x,2.339,.022],[.071,.346,.066],"736b60",METAL,bevel=.005)
    b.label([0,2.476,.032+depth],min(w*.512,.415*len(name)),.266,name,"fff6e7",ts="brush")


def dining_front(b,w,title,index):
    """A view into the neighbouring restaurant through joinery and textured glass."""
    finish=("583a27","784e31","423632","503532")[index%4]
    cloth=("4d635c","833a31","32435e","b87a31")[index%4]
    b.box([0,1.647,-.654],[w,3.31,.121],"dfd0b6",60)
    b.box([0,1.347,-.496],[w-.083,1.949,.177],"88563b",WOOD)
    b.box([0,.343,.021],[w-.092,.691,.366],finish,WOOD,bevel=.01)
    b.box([0,.707,.034],[w-.043,.061,.422],"7e5e43",WOOD,bevel=.007)
    b.box([0,2.818,.074],[w,.591,.304],finish,WOOD,bevel=.008)
    b.box([0,2.806,.243],[w*.726,.446,.056],"e2c89c",WOOD,bevel=.011)
    b.label([0,2.817,.276],w*.542,.271,title,"492921",ts="brush")
    for s in TWO:
        b.box([s*(w*.5-.052),1.36,.094],[.121,2.715,.247],finish,WOOD,bevel=.005)
        x=s*w*.244
        if (index+int(s>0))%2:
            screen(b,[x,1.658,.032],w*.467,1.896,finish,"eed8b7",.184,.351)
            b.box([x,1.481,.119],[.236,.92,.018],"ebd8b4",PAPER,bevel=.004)
            b.label([x,1.468,.133],.171,.722,title[:4],finish,ts="brush",vertical=True)
        else:
            facing(b,[x,1.584,.129],w*.475,1.818,"d9e2df")
            for y in (.749,1.357,1.935):
                b.box([x,y,-.142],[w*.481,.041,.446],"593624",WOOD,bevel=.004)
                for j in range(3):
                    with b.at([x+(j-1)*w*.133,y+.022,-.123]):
                        if y<1.91:
                            b.lathe(O,[(0,.081),(.03,.08),(.097,.128),(.104,.131),(.108,.124),(.096,0)],
                                    ("9e5a3d","472a24","ecd9b2")[(j+index)%3],URUSHI,m=24)
                            for i in range(6):
                                with b.at(O,i*tau/6):
                                    b.ellipsoid([0,.121,.061],[.028,.017,.05],
                                                ("f1cb8e","c7744b","cd4743","80a565")[(j+i)%4],FOOD,8,4,rx(.312))
                        else:
                            b.box([0,.181,.011],[.246,.363,.026],"f2ead6",WASHI,rx(-.08),bevel=.004)
                            b.label([0,.187,.032],.093,.293,("昼膳","季節","定食")[j],"6c3b28",
                                    rx(-.08),ts="brush",vertical=True)
            for i in (-1,0,1):
                b.box([x+i*w*.237,1.597,.138],[.043,1.831,.068],finish,WOOD)
    noren(b,[0,2.532,.353],w*.591,.524,cloth,title,min(5,max(3,len(title))),breeze=.049)
    b.box([0,2.474,.206],[w,.08,.651],finish,WOOD,bevel=.009)
    for s in TWO:
        x=s*w*.396
        b.rod([x,2.48,.401],[x,2.378,.401],.076,finish,METAL,m=24,cap=True)
        b.rod([x,2.378,.401],[x,2.366,.401],.064,"ffedc4",MILK,m=24,cap=True)


def arcade(b,z,width,opening,store,fruit=False):
    """Retain both original walk polygons. The fruit stalls are below the covered arcade
    and Hirai is in the separate upper dining floor with square piers and a flat soffit.
    """
    d=5.332;a=z+d/2
    with detail_scope(b,"omicho-arcade"):
        paver(b,0,a,25,d,0,.407 if fruit else .489,"b9afa1" if fruit else "cdc4b5")
        shelter(b,0,a,25,d,5.621 if fruit else 4.032,wood=False)
        b.walk(rect(-10.793,z+.241,10.797,z+d-.878))
        b.walk(rect(-opening*.5+.126,z-.354,opening*.5-.126,z+.489))
        b.box([0,3.413,z-.321],[28,1.014,.692],"605651" if fruit else "d8ccae",60)
        b.box([0,3.461,z+d+.28],[28,1.01,.699],"d2ccbf",60)
        if fruit:
            with b.at([0,3.915,a],rz(pi*.5)):
                arc(b,d*.499,-13,13,0,pi,"deeadf",SHOJI,40)
                for t in range(-12,13):
                    hoop(b,d*.497,t,.052,"857c74",METAL,36,0,pi)
                    b.rod([0,t,-d*.5],[0,t,d*.5],.036,"797374",METAL,m=16)
                    if t%3==0:
                        b.rod([0,t,0],[1.56,t,0],.034,"675e54",METAL,m=12)
                        for s in TWO:
                            b.rod([1.567,t,0],[0,t,s*2.578],.027,"817467",METAL,m=12)
            for s in TWO:
                b.rod([-12.4,3.456,a+s*2.261],[12.4,3.456,a+s*2.261],.105,"928679",METAL,m=28)
                b.box([0,3.925,a+s*2.553],[25,.244,.316],"7f6653",METAL,bevel=.009)
                for j in range(12):
                    x=(j-5.5)*2.038
                    b.box([x,3.467,a+s*2.26],[.037,.217,.273],"766352",METAL,bevel=.006)
                    b.rod([x,3.544,a+s*2.26],[x,3.923,a+s*2.26],.015,DARK,METAL,m=12)
            b.box([0,3.816,a],[24.781,.096,.256],"665f5a",METAL,bevel=.008)
            for j in range(44):
                b.box([(j-21.5)*.15,3.321,z+.056],[.057,.83,.106],"413a35",METAL)
        else:
            b.box([0,3.904,a],[25,.239,d+.245],"e0d8c6",60,bevel=.008)
            for s in TWO:
                b.box([0,3.557,a+s*1.931],[25,.512,1.451],"ded2b9",60,bevel=.005)
                b.box([0,3.412,a+s*1.212],[25,.031,.039],"fae9c0",MILK)
                for i in range(15):
                    b.box([(i-7)*1.619,3.638,a],[.025,.037,2.393],"a59074",METAL)
                for x in (-9.18,-4.853,4.853,9.18):
                    with b.at([x,0,a+s*2.478]):
                        b.box([0,1.651,0],[.584,3.293,.539],"ad9a86",60,bevel=.024)
                        for h in (.113,3.194):
                            b.box([0,h,0],[.598,.213,.559],"836d54",METAL,bevel=.011)
                        if s==-1:b.barrier(0,.028,.746,.743)
                        for k in TWO:
                            b.box([k*.269,1.692,-s*.269],[.016,2.926,.015],"9b8069",METAL)
            for x in (-6.272,6.272):
                with b.at([x,3.138,a],pi/2):
                    b.box(O,[1.967,.416,.084],"49443c",METAL,bevel=.017)
                    for s in TWO:
                        b.rod([s*.782,.211,0],[s*.782,.677,0],.012,"564839",METAL,m=12)
                        with b.at([0,0,s*.046],pi if s<0 else 0):
                            b.label(O,1.619,.233,"２Ｆ　飲食　｜　お食事処","fff2d3",ts="serif")
        for s in TWO:
            with b.at([s*12.368,0,a],-s*pi*.5):
                b.box([0,2.683,-.097],[d+.236,6.92,.252],"8d837a",SLATE)
                for k in TWO:
                    screen(b,[k*.772,1.423,.086],1.548,2.793,"675b4e","a0aaa2",.752,1.418)
                    b.rod([k*.123,.792,.21],[k*.123,1.342,.21],.021,"c1b5a1",BRASS,m=18,cap=True)
                    for y in (.812,1.323):b.rod([k*.123,y,.079],[k*.123,y,.211],.019,"a68a67",BRASS,m=12)
                    b.box([k*2.104,1.531,.047],[1.117,3.122,.116],"594936",WOOD)
                    for i in range(9):
                        b.box([k*2.1+(i-4)*.119,1.451,.138],[.044,2.718,.09],"957153",WOOD)
                b.box([0,3.069,.153],[3.469,.466,.116],"364941",METAL,bevel=.008)
                b.label([0,3.078,.216],2.349,.247,"近江町市場" if fruit else "近江町いちば館　２階",
                        "eee8d4",ts="brush")
                if fruit:
                    screen(b,[0,4.194,.117],5.199,1.606,"564a41","c5d0ca",.432,.485)
            for j in range(3):
                x=s*(width*.5+1.556+j*3.108)
                with b.at([x,0,z]):
                    if fruit and (j==0 and s<0 or j==2):
                        roller(b,3.108,"9daba3" if s<0 else "948d81","水産" if s<0 else "茶舗")
                    elif fruit:
                        idx=(j+int(s>0))%3
                        market_case(b,3.108,idx)
                        canopy(b,3.108,("385841","ac4639","285869")[idx],("加賀茶","野菜","海産物")[idx])
                        b.barrier(0,.405,3.312,.98)
                    else:
                        dining_front(b,3.108,("定食","中華料理","寿し","食事処","海鮮市場料理","お茶")[
                            j+3*int(s>0)],j+s)
                        b.barrier(0,.231,3.118,.597)
        for j in range(6):
            with b.at([(j-2.5)*4.127,0,z+d],pi):
                if fruit:
                    idx=(j+1)%3
                    market_case(b,4.127,idx)
                    canopy(b,4.127,("52634e","944f36","2e5769")[idx],
                           ("加賀野菜","鮮魚","お土産","青果","干物","お茶")[j])
                else:
                    dining_front(b,4.127,("和食","寿し","うどん・そば","お食事","郷土料理","旬彩")[j],j)
        for x in range(-10,11,2):
            litbar(b,x,3.756 if fruit else 3.714,a,1.782 if fruit else .627,.157 if fruit else .362)
            b.light([x,3.038,a],4.673,"fff4db",.649)
        if fruit:
            with b.at([0,-.184,z]):
                canopy(b,width+.023,"c32329",store,.485)
        for s in TWO:
            b.box([s*(width*.5-.054),1.264,z],[.161,2.557,.416],"564a3e",METAL,bevel=.007)
        b.metadata['sounds'].update(shop=[[-4,1.6,a],[3,1.6,a],[0,1,-1]],wild=.018)
