"""6 다릿돌체(Daritdol). 자와 컴퍼스로만 그린 덩어리를 어디서나 같은 너비의 틈으로 끊는다.
1. 틈      한 낱자에 세로 틈 한 줄. 좌우가 같은 낱자는 한가운데, 나머지는 기둥과 팔 사이, 나란한 두 낱자(쌍자음, 겹받침)는 그 둘 사이에 두고, 그 안에 갇힌 속은 아랫벽에서(ㅂ은 허리에서) 한 번 끊어 어떤 속도 섬으로 남지 않는다. 층과 층 사이의 가로 틈도 같은 너비
2. 겉과 속  겉이 곧으면 속은 컴퍼스로(ㅁ은 알약, ㅂ은 그릇 둘, ㅍ은 양옆을 둥글게 파낸다), 겉이 둥글면(ㅇㅎ) 속은 자로 네모나게. 엽전과 같다
3. 팔 끝    팔(ㄱㄴㄷㄹㅋㅌㅏㅓㅗㅜ)은 끝에서 속공간 쪽 모서리를 사분원으로 돌린다. ㅡ는 물 위로 드러난 돌처럼 바닥은 곧고 위가 둥글다
4. 큰 원호  ㅅㅈㅊ의 바깥선과 가로모임 ㄱㅋ의 다리는 큰 컴퍼스로 돌린 원호 하나다"""
from core import *
from han import *
EN,KO,WT='Daritdol','다릿돌체',900
CH,LH,DROP=770,590,34            # 로마자를 그릴 때의 대문자, 소문자 높이(바닥은 0)와, 다 그린 뒤 한글의 세로 가운데(352)에 맞추어 내리는 몫
CAP,XH,SB,SP=CH-DROP,LH-DROP,42,250      # 내린 뒤의 대문자 높이, 소문자 높이, 곧은 옆의 여백, 낱말 사이
SEAT=dict(low=1)                  # 한글 뒤의 마침표와 쉼표를 한글 바닥(-104)에 꼭 맞춘다
OPT=.7                           # 둥근 옆에서 여백을 덜어 내는 몫. 글자 사이가 글자 속의 틈(25)보다 뚜렷이 넓어야 낱자가 갈린다
def cc(cx,cy,r,a0,a1): return [('C',)+c[1:] for c in arc(cx,cy,r,r,a0,a1)]      # 원호를 shape()의 명령으로
def bow(p,q,phi):
    """p에서 q로 가는 오목한 원호. 중심은 가는 방향의 왼쪽, phi는 반각(도)"""
    dx,dy=q[0]-p[0],q[1]-p[1]; d=math.hypot(dx,dy); f=math.radians(max(.5,phi)); R=d/2/math.sin(f); k=R*math.cos(f)/d; c=((p[0]+q[0])/2-dy*k,(p[1]+q[1])/2+dx*k)
    a=math.degrees(math.atan2(p[1]-c[1],p[0]-c[0])); return cc(*c,R,a,a+2*phi)
def crv(p,q,e):
    """p에서 q로 가는 원호. e는 가운데가 오른쪽으로 불룩한 만큼(음수면 왼쪽)"""
    f=math.degrees(2*math.atan(2*abs(e)/math.dist(p,q)))
    if e>0: return bow(p,q,f)
    a=[q]+[z for c in bow(q,p,f) for z in c[1:]]; a=a[::-1]; return [('C',)+tuple(a[i+1:i+4]) for i in range(0,len(a)-1,3)]
def tower(x0,y0,x1,y1,a,f,kap=.92):
    """ㅅ의 바깥선. a: 꼭대기 너비의 반, f: 발 높이"""
    c=(x0+x1)/2; P,Q=(c+a,y1),(x1,y0+f); al=math.degrees(math.atan2(Q[0]-P[0],P[1]-Q[1])); r=shape(('M',(c-3,y1)),('L',P),*bow(P,Q,min(al,90-al)*kap),('L',(x1,y0)),('L',(c-3,y0))); return union([r,r.transform(-1,0,0,1,2*c,0)])
class Stencil(Han):
    X0,Y0,W,H=35,-104,898,912; ADV=970
    tv,th=210,166; slit=br=25; vh=1.7; tone=1.3,.76,1.22
    pole=.4,188,215            # 기둥은 짙기 배수를 .4제곱만 받고 이 사이에 머문다. 나머지 먹은 닿자의 벽과 가로획이 맡는다
    even=.42                   # 받침 높이: 첫닿자가 ㅇ일 때에서 벗어나는 만큼을 이 몫으로 줄인다
    midk=.82                   # 가운데 낀 ㅡ의 두께(가로획에 대한 몫)
    lift=100                   # ㅘㅙㅚ에서 ㄱㅋ 다리를 일찍 끊는 만큼
    armw=.165                  # ㅏㅑ 곁줄기의 너비(너비에 대한 몫)
    armi,armh=0.2,1.0            # ㅓㅕ 곁줄기의 너비(너비에 대한 몫)와 굵기(가로획에 대한 몫). 닿자와 기둥 사이에 끼어 작아 보이므로 ㅏ보다 크게 한다
    tuck=0.36                   # ㅓㅕ의 곁줄기가 닿자의 빈 곳에 들어가도 되는 몫. 나머지는 닿자가 폭을 덜어 곁줄기를 홀로 세운다
    oin=5.4                    # 가로로 퍼진 ㅇ을 양옆에서 덜어 내는 몫(%). ㅁ보다 좁아야 둥글게 읽힌다(물 울)
    twin=.178,.19              # ㅛㅠ: 두 기둥의 너비와 그 사이(너비에 대한 몫)
    fork=.64,.25,150           # ㅑㅕ: 두 곁줄기의 굵기(홑 곁줄기에 대한 몫), 가운데에서 벌린 정도(기둥 높이에 대한 몫)와 그 한도
    rungw=62                   # ㅐ의 두 기둥 사이(된소리 뒤에서. 나머지는 조금 더 벌린다)
    wl,wr=145,165              # ㅁㅂㅇㅎㅍ의 벽: 좁은 닿자에서, 넓은 닿자에서
    lean=.42                   # 가로모임 ㄱ 다리가 왼쪽으로 흐르는 몫
    riseK=.62,.8,1             # ㅗ 기둥이 ㄱ, ㅋ 속으로 올라가는 몫: 받침 없는 ㄱ, 받침 있는 ㄱ, ㅋ. ㅋ은 가운데 팔에 다리(25)만 두고 끝까지 올라가 크와 갈린다. 받침 없는 고 교 과는 더 올리면 속이 메워져 코 쿄 콰로 읽힌다
    wingk=.17                  # 받침 위 ㅗㅜ 날개를 덜어 내는 몫
    shy=.2                     # ㅋㅌ의 가운데 획이 위아래 획보다 짧은 몫. 옆에 홈이 나서 ㄱㄷ과 갈린다
    airk=3                     # 짙은 글자의 속공간을 넓히는 세기
    # 가로획 수, 흰 공간의 몫, 가장 좁을 때의 속공간(가로획 굵기에 대한 몫), 속공간의 바닥값
    N={'ㄱ':1,'ㄴ':1,'ㄷ':2,'ㄹ':3,'ㅁ':2,'ㅂ':2,'ㅅ':1.5,'ㅇ':2,'ㅈ':2.3,'ㅊ':2.9,'ㅋ':2,'ㅌ':3,'ㅍ':2,'ㅎ':3.5}
    C={'ㄱ':1.3,'ㄴ':1.2,'ㄷ':1,'ㄹ':1.35,'ㅁ':1,'ㅂ':1.35,'ㅅ':1.1,'ㅇ':1.05,'ㅈ':1,'ㅊ':1,'ㅋ':1.2,'ㅌ':1.35,'ㅍ':1.05,'ㅎ':1}
    M={'ㄱ':.6,'ㄴ':.6,'ㄷ':.42,'ㄹ':.68,'ㅁ':.42,'ㅂ':1,'ㅅ':.6,'ㅇ':.42,'ㅈ':.6,'ㅊ':.7,'ㅋ':.7,'ㅌ':.62,'ㅍ':.46,'ㅎ':.5}
    B={'ㄷ':56,'ㄹ':100,'ㅁ':90,'ㅂ':118,'ㅇ':90,'ㅋ':100,'ㅌ':100,'ㅍ':64,'ㅎ':68}
    # ───── 도형
    def cut(s,p,*w):
        for c in w: p=op(p,c,PathOp.DIFFERENCE)
        return p
    def q(s,x0,y0,x1,y1,k): R=min(x1-x0,y1-y0); return rect(x0,y0,x1,y1,tuple(R if c in k else 0 for c in('tl','tr','br','bl')))      # 귀 하나를 사분원으로
    def cen(s,p,c,y0,y1,pos='',eye=None):
        """한가운데 틈. 나란한 낱자(pos 끝이 '2')는 통짜로 두되, 속이 갇히면(eye: 속의 가운데 높이) 아랫벽만 한 번 끊는다"""
        two=pos[-1:]=='2'; return p if two and eye is None else s.cut(p,rect(c-s.br/2,y0-9,c+s.br/2,eye if two else y1+9))
    def notch(s,c,y,a,u):
        """y에서 아래로 u만큼 파낸 너비 a의 홈. 깊으면 바닥이 반원, 얕으면 두 귀만 둥글다"""
        r=min(a/2,u); return rect(c-a/2,y-u,c+a/2,y+9,(0,0,r,r))
    def bowl(s,c,y0,y1,a): r=min(a/2,y1-y0); return rect(c-a/2,y0,c+a/2,y1,(0,0,r,r))      # 그릇: 위는 자, 아래는 컴퍼스
    def dome(s,c,y0,y1,w):
        """꼭지: 활꼴. 높으면 반원"""
        h=y1-y0; r=w/2
        if h>=r: return rect(c-r,y0,c+r,y1,(r,r,0,0))
        R=(r*r+h*h)/2/h; e=math.degrees(math.asin(min(1,r/R))); return shape(('M',(c+r,y0)),*cc(c,y1-R,R,90-e,90+e))
    # ───── 모임꼴
    def kin(s,l,v,t):
        """모임꼴"""
        vs=CV.get(v,v); hv=vs[0] if vs[0] in 'ㅗㅛㅜㅠㅡ' else ''; vv=vs[-1] if vs[-1] not in 'ㅗㅛㅜㅠㅡ' else ''
        return hv,vv,('RT' if t else 'R') if not hv else ('BT' if t else 'U' if hv in 'ㅜㅠ' else 'B') if not vv else ('MT' if t else 'MU' if hv=='ㅜ' else 'M')
    def need(s,j,th,z=1):
        """낱자의 (가로획 수, 흰 공간의 아랫한도, 모자와 동그라미 사이)"""
        T=lambda D:max(D.get(c,0) for c in DBL.get(j,j)); return T(s.N),max(T(s.M)*th*z,T(s.B)),s.br if 'ㅎ' in DBL.get(j,j) else 0
    def layers(s,l,v,t,f=1):
        """층마다의 높이와 가로획 굵기, 흰 공간의 단위"""
        H,g=s.H,s.slit; hv,vv,ty=s.kin(l,v,t); under=hv=='ㅜ' and vv in('ㅓ','ㅔ'); G=l in 'ㄱㅋ'; z=f**-s.airk if f<1 else 1      # 짙은 글자는 획을 줄인 만큼 속공간의 아랫한도를 넓힌다
        C=lambda j:max(s.C[c] for c in DBL.get(j,j))
        def st(th,c):
            """흰 공간 단위가 c일 때 층마다의 높이"""
            n,m,h=s.need(l,th,z); r=dict(l=n*th+max(m,C(l)*c)+h,v=0,stub=0,t=0,gaps=0)
            if t: n,m,h=s.need(t,th,z); r['t']=n*th+max(m,C(t)*c*.95)+h; r['gaps']+=g
            if hv:
                r['v']=th*(s.midk if hv=='ㅡ' and t else 1); r['gaps']+=g
                if hv in 'ㅗㅛ': r['stub']=0 if G else max(.42*th,min(.4*c,.62*th))
                elif under: r['stub']=th*.92+g
                elif hv in 'ㅜㅠ': r['stub']=max(.42*th,min(.36*c,.6*th)) if t else max(.8*th,min(.95*c,1.25*th))
            r['sum']=sum(r.values()); return r
        th=s.th*f
        while st(th,0)['sum']>H: th*=.985
        lo,hi=0,H
        for _ in range(36):
            c=(lo+hi)/2
            if st(th,c)['sum']>H: hi=c
            else: lo=c
        return st(th,lo),th,lo
    def plan(s,l,v,t,f=1):
        g=s.slit; hv,vv,ty=s.kin(l,v,t); r,th,c=s.layers(l,v,t,f); tl=tt=th; z=f**-s.airk if f<1 else 1
        if t:      # 받침 윗변이 글자마다 계단이 되지 않게 고른다
            q=s.memo.get((v,t))
            if q is None: q=s.memo[v,t]=s.layers('ㅇ',v,t)[0]['t']
            a,b=r['l'],r['t']; n,m,h=s.need(l,th); n2,m2,h2=s.need(t,th); y=q+(b-q)*s.even; y=max(min(y,a+b-n*th*.88-m-h),n2*th*.88+m2+h2); x=a+b-y; r['t'],r['l']=y,x
            fit=lambda j,old,new:(lambda n,m,h:min(s.th*f,th*1.08,(new-h-max(m,(old-h-n*th)*min(1,new/old) if new<old else old-h-n*th))/n))(*s.need(j,th)); tl,tt=fit(l,a,x),fit(t,b,y)
        o=dict(l=l,v=v,t=t,hv=hv,vv=vv,ty=ty,th=th,tl=tl,tt=tt,under=hv=='ㅜ' and vv in('ㅓ','ㅔ'),c=c,stub=r['stub']); y=s.Y0+s.H; o['c1']=y; y-=r['l']; o['c0']=y
        if hv:
            y-=g+(r['stub'] if hv in 'ㅗㅛ' else 0); o['b1']=y; y-=r['v']; o['b0']=y
            if hv in 'ㅜㅠ': y-=r['stub']; o['u0']=y
        if t: y-=g; o['f1']=y; o['f0']=y-r['t']
        s._cols(o,f); return o
    memo={}; wf=1
    def post(s,f): e,a,b=s.pole; return min(b,max(a,s.tv*f**e))
    def _cols(s,o,f):
        s.nook=0; s.wf=min(1.03,max(.93,f**.35))
        W,g,X0=s.W,s.slit,s.X0; l,t,vv,hv=o['l'],o['t'],o['vv'],o['hv']; u=W/100; p=s.post(f); two=o['two']=vv in('ㅐ','ㅒ','ㅔ','ㅖ'); right=vv in('ㅏ','ㅑ'); inn=vv in('ㅓ','ㅕ','ㅔ','ㅖ'); D=l in DBL
        if vv:
            tv=(min(162,p*.785) if vv in 'ㅐㅒ' else min(150,max(146,p*.735)))*(.95 if D else 1) if two else min(185,max(170,p*.87)) if D else p*(.95 if hv in('ㅗ','ㅛ') and l in 'ㄱㅋ' else 1)      # 두 기둥은 가늘게(ㅔㅖ는 닿자 자리가 좁으니 더). 된소리와 ㅘ의 ㄱㅋ은 닿자에 폭을 준다
            arm=min(s.armw*W*(.86 if D else 1),tv*.72) if right else min(s.armi*W*.62,tv*.78)*(.88 if D else 1) if two else min(s.armi*W*.8,tv*.72) if o['under'] else min(s.armi*W*(.78 if D else 1),tv*.92) if inn else 0
            if vv in 'ㅑㅒㅖ': arm*=.92
            cap=o['cap']=min(p,tv if two else p,o['tl']*s.vh)
            s2=X0+W-tv-(arm+g if right else 0); s1=s2-tv-(g if vv in 'ㅔㅖ' else s.rungw*(1.26 if vv=='ㅒ' else 1 if D else 1.15)) if two else s2
            o.update(arm=arm,tv=tv); into=min(s.into(o,arm,s.arms(o,None,s.Y0 if not t else o['f1']+g,s.Y0+s.H),X0,s1),(arm+g)*(s.tuck if not two else .6)) if inn and not o['under'] else 0; s.nook=into if s.nook else 0; o.update(tv=tv,s1=s1,s2=s2,arm=arm,xe=X0+W,into=into)
            o['cx0']=X0; o['cx1']=s1-g-((arm+g-into) if inn and not o['under'] else 0); o['hx0']=X0; o['hx1']=s1-g
        else:
            cap=o['cap']=min(p,o['tl']*s.vh); i={'ㅅ':1.2,'ㅆ':.6,'ㅈ':1.2,'ㅉ':.6,'ㅊ':1.2,'ㅎ':1.2,'ㅍ':1.8,'ㅇ':s.oin}.get(l,2.4)*u; o.update(tv=min(p,o['th']*s.vh),cx0=X0+i,cx1=X0+W-i,hx0=X0,hx1=X0+W,xe=X0+W)
        o['tc']=s.wall(l,o['cx1']-o['cx0'],cap)
        if vv and hv in('ㅗ','ㅛ') and l in 'ㄱㅋ': o['tc']=min(o['tc'],(o['cx1']-o['cx0'])*.34)
        if t:
            i={'ㅅ':1.4,'ㅆ':.8,'ㅈ':1.4,'ㅊ':1.4,'ㅎ':1.4,'ㅍ':2,'ㅇ':s.oin}.get(t,2.6 if t not in DBL else 1.4)*u; i=(s.oin*.42*u if t=='ㅇ' else 0) if vv else i; x0=X0+i; x1=X0+W-i; o.update(fx0=x0,fx1=x1,tf=s.wall(t,x1-x0,min(p,o['tt']*s.vh)))
    def brow(s,o): th,h=o['tl'],o['c1']-o['c0']; return {'ㅈ':min(th,h*.42),'ㅊ':min(th*.75,h*.2)+min(th*.94,h*.42)}.get(o['l'],0)      # ㅈㅊ의 가로줄 밑까지의 깊이
    def into(s,o,arm,A,X0,s1):
        """ㅓㅕ의 곁줄기를 닿자의 빈 곳에 앉히고 그만큼 닿자를 넓힌다"""
        l,g,th=o['l'],s.br,o['tl']; full=arm+g; c0,c1=o['c0'],o['c1']; lo=min(y-h/2 for y,h in A)-g; hi=max(y+h/2 for y,h in A)+g; xb=s1-g-full
        if l in 'ㄴㄷㅌ':
            k=th if l!='ㅌ' else min(th,(c1-c0-4*g)/3)
            if lo<c0+k-1 or l in 'ㄷㅌ' and hi>c1-k+1 or l=='ㅌ' and len(A)>1: return 0
            if l=='ㅌ': s.nook=1
            return full
        if l=='ㅍ':
            q=max(g*1.6,c1-c0-2*th); w=xb-X0; d=(w-2*min(s.wall('ㅍ',w,o['cap'])*.8,w*.255)-max(g*2.2,w*.17))/2; R=(q*q/4+d*d)/2/d; z=max(abs(lo+g*.5-(c0+c1)/2),abs(hi-g*.5-(c0+c1)/2)); return max(0,d-R+math.sqrt(R*R-z*z)) if z<q/2-g and d<q/2 else 0
        if l in 'ㅅㅈㅊ':
            tv=min(o['cap'],o['tv'])*(1 if l=='ㅅ' else .86); kk=s.brow(o); a,b=0,full
            if kk and c1-kk<hi-1: return 0
            for _ in range(14):
                i=(a+b)/2; x1=xb+i; P,Q,f=s.edge(X0,c0,x1,c1-kk,tv,th); dx,dy=Q[0]-P[0],Q[1]-P[1]; d=math.hypot(dx,dy); r=math.radians(max(.5,f)); R=d/2/math.sin(r); k=R*math.cos(r)/d; cx,cy=(P[0]+Q[0])/2-dy*k,(P[1]+Q[1])/2+dx*k
                if cx-math.sqrt(max(0,R*R-(lo+g-cy)**2))+g*1.15<=s1-g-arm: a=i
                else: b=i
            return a
        return 0
    def wall(s,j,w,cap):
        """닿자 세로획의 굵기. 겉이 막힌 닿자는 기둥과 따로 정하고, 속이 180보다 좁아지지 않게 한다"""
        if j in 'ㅁㅂㅇㅎㅍ': return min(cap*.92,w*.385) if w<300 else min(cap*.92,max(140,(s.wl+(s.wr-s.wl)*min(1,max(0,(w-510)/130)))*s.wf),(w-180)/2)
        if j in 'ㄱㅋ' and w<500: cap=min(cap,w*.42)
        return min(cap,w/{'ㄲ':3.4,'ㄸ':3.6,'ㅆ':3.6,'ㅉ':3.6,'ㄳ':3.5,'ㄵ':3.5}.get(j,3.8 if j in DBL else 2))
    # ───── 홀자
    def draw(s,o):
        l,t=o['l'],o['t']; C=(o['cx0'],o['c0'],o['cx1'],o['c1']); return s.union(s.jamo(l,C,o['tc'],o['tl'],'MO' if o['vv'] and o['hv'] in('ㅗ','ㅛ') and l in 'ㄱㅋ' else o['ty'])+(s.beam(o,C) if o['hv'] else [])+(s.stem(o,C) if o['vv'] else [])+(s.jamo(t,(o['fx0'],o['f0'],o['fx1'],o['f1']),o['tf'],o['tt'],'T') if t else []))
    def beam(s,o,C):
        """ㅗㅜ는 곧은 기둥 양옆에 귀가 둥근 날개, ㅛㅠ는 두 기둥을 홈 하나로 가른 몸에 날개. ㅡ는 위가 둥근 돌"""
        hv,th,l=o['hv'],o['th'],o['l']; x0,x1,b0,b1=o['hx0'],o['hx1'],o['b0'],o['b1']; w=x1-x0; g=s.br
        if hv=='ㅡ': i=14 if o['t'] and not o['vv'] else 0; x0+=i; x1-=i; r=b1-b0; return [s.cen(rect(x0,b0,x1,b1,(r,r,0,0)),(x0+x1)/2,b0,b1)]
        up=hv in 'ㅗㅛ'; two=hv in 'ㅛㅠ'; mid=(x0+x1)/2; G=up and l in 'ㄱㅋ'; tv=min(o['cap'],o['tv'],w*(s.twin[0] if two else .31 if o['under'] else .36)); a=b0 if up else o['u0']; top=(C[1]-g) if up else b1; n=w*s.twin[1]*(.7 if G else 1) if two else 0
        if o['under']: mid=min(x0+w*.46,o['s1']-o['arm']-2*g-tv/2)
        z=tv/2 if not two else n/2+tv
        if G:      # 기둥이 ㄱ 안으로 들어간다
            e=C[2]-o['tc']-g; room=C[3]-o['tl']-(sum(s.kgap(C[3]-C[1],o['tl'])) if last(l)=='ㅋ' else 0)-g-b1; top=b1+max(0,min(room,max(room*s.riseK[2 if l=='ㅋ' else bool(o['t'])],th*.5)))
            if o['vv']: z=(e-x0-g)/4; mid=e-z
            elif not two: mid=max(C[0]+(e-C[0])*.5,x0+tv/2+g+th*.55); z=min(z,e-mid)
            else: R=min(mid+z,e); L=max(mid-z,x0+g+th*.5); mid=(L+R)/2; z=(R-L)/2
        L,R=mid-z,mid+z; p=rect(L,a,R,top)
        if two: e=max(th*.6,62); p=s.cut(p,s.notch(mid,top,n,top-b0-e) if up else s.notch(0,0,n,b1-e-a).transform(1,0,0,-1,mid,a))
        o_=[p]; d=th*s.wingk*min(1,max(0,(.62-o['stub']/th)/.2)) if o['t'] and not G else 0; w0,w1=(b0,b1-d) if up else (b0+d,b1)      # 받침이 있어 기둥이 짧으면 날개를 얇게 해 기둥을 드러낸다
        if L-g-x0>8: o_.append(s.q(x0,w0,L-g,w1,['tl' if up else 'bl']))
        if x1-R-g>8: o_.append(s.q(R+g,w0,x1,w1,['tr' if up else 'br']))
        return o_
    def stem(s,o,C):
        vv,tv,th,t=o['vv'],o['tv'],o['th'],o['t']; s1,s2,g=o['s1'],o['s2'],s.br; y1=s.Y0+s.H; y0=s.Y0 if not t else o['f1']+g; yb=y0
        if t=='ㄴ': y0=o['f0']+o['tt']+g      # ㄴ 받침의 팔 위까지 내려온다
        out=[rect(s2,y0,s2+tv,y1)]
        if o['two']: out.append(rect(s1,y0,s1+tv,y1))
        if vv=='ㅣ': return out
        for i,(y,h) in enumerate(s.arms(o,C,yb,y1)): out.append(rect(s1+tv-2,y-h/2,s2-g,y+h/2) if vv=='ㅒ' and i else s.twig(s2+tv+g,y,o['xe'],h,'r') if vv in 'ㅏㅑ' else rect(s1+tv-2,y-h/2,s2+2,y+h/2) if vv in 'ㅐㅒ' else s.twig(s1-g-o['arm'],y,s1-g,h,'l'))
        return out
    def arms(s,o,C,y0,y1):
        """곁줄기마다의 (가운데 높이, 굵기)"""
        vv,th,arm=o['vv'],o['th'],o['arm']; h=y1-y0; g=s.br; m=(y0+y1)/2; a=min(th,h*.3) if vv in 'ㅐㅒ' else min(th*s.fork[0],arm,h*s.fork[0]*.36) if vv in 'ㅑㅕ' else min(th*s.armh,arm,h*.36) if vv=='ㅓ' else min(arm*(1.12 if vv in 'ㅔㅖ' else 1),h*.4)
        if o['under']: return [(o['b0']-g-th*.46,th*.92)]
        if o['hv'] and C: m=(C[1]+C[3])/2*.5+m*.5
        if o['l']=='ㄴ' and o['t'] and vv in 'ㅓㅔ' and y1-y0-th-g>a: m=(y0+o['tt']+g+y1)/2
        if o['l'] in 'ㅈㅊ' and vv in 'ㅓㅔ': m=min(m,max(y0+a*.62,o['c1']-s.brow(o)-g-a/2))      # 가로줄 아래로 내려 앉힌다
        if vv in 'ㅏㅐㅓㅔ': return [(m,a)]
        if vv in 'ㅑㅕ': d=max(a/2+g*1.3,min(h*s.fork[1],s.fork[2])); return [(m+d,a),(m-d,a)]
        a=min(a,(h-3*g)/2*.8); d=max(a/2+g*.9,h*.15); return [(m+d,a),(m-d,a)]
    def twig(s,x0,y,x1,h,way): return s.q(x0,y-h/2,x1,y+h/2,['tr' if way=='r' else 'bl'])
    # ───── 닿자. pos 끝에 '2'가 붙으면 나란한 두 낱자의 하나라 안에 틈을 내지 않는다
    def gp(s,pos): return -3 if pos[-1:]=='2' else s.br
    def jg(s,b,tv,th,pos):
        x0,y0,x1,y1=b; g=s.gp(pos); arm=s.q(x0,y1-th,x1-tv-g,y1,['bl']); ya=y1-th; dy=ya-y0; dx=min((x1-x0-tv)*s.lean,dy*.5)
        if pos[:1]!='R' or dy<th*.5: s.legr=None; return [rect(x1-tv,y0+(min(s.lift,dy*.45) if pos=='MO' else 0),x1,y1),arm]
        R=(dx*dx+dy*dy)/2/dx; e=math.degrees(math.asin(min(1,dy/R))); A=lambda x,d:[c[::d] for c in arc(x-R,ya,R,R,-e,0)[::d]]; s.legr=(x1-tv-R,ya,R); C=lambda S:[('C',)+c[1:] for c in S]
        return [shape(('M',(x1,y1)),('L',(x1-tv,y1)),('L',(x1-tv,ya)),*C(A(x1-tv,-1)),('L',(x1-dx,y0)),*C(A(x1,1))),arm]
    def kgap(s,h,th): e=max(s.br*2,(h-2*th)*.4); return e,min(th*.94,(h-th-e)*.9)      # ㅋ: 위 팔과 가운데 팔 사이, 가운데 팔의 굵기
    def jk(s,b,tv,th,pos):
        """가운데 팔은 위아래가 다 속공간이라 끝이 반원이고 위 팔보다 짧다. 다리 쪽은 다리와 가운데가 같은 원호로 잘라 틈이 어디서나 같다"""
        x0,y0,x1,y1=b; e,k=s.kgap(y1-y0,th); m=y1-th-e; J=s.jg(b,tv,th,pos); g=s.gp(pos); r=k/2; xr=x1-tv-g; xl=x0+(xr-x0)*s.shy
        if not s.legr: return J+[rect(xl,m-k,xr,m,(r,0,0,r))]
        cx,cy,R=s.legr; return J+[op(rect(xl,m-k,x1-tv+9,m,(r,0,0,r)),ell(cx,cy,R-g,R-g),PathOp.INTERSECTION)]
    def jn(s,b,tv,th,pos): x0,y0,x1,y1=b; g=s.gp(pos); return [rect(x0,y0,x0+tv,y1),s.q(x0+tv+g,y0,x1,y0+th,['tr'])]
    def jd(s,b,tv,th,pos): x0,y0,x1,y1=b; g=s.gp(pos); return [rect(x0,y0,x0+tv,y1),s.q(x0+tv+g,y0,x1,y0+th,['tr']),s.q(x0+tv+g,y1-th,x1,y1,['br'])]
    def jt(s,b,tv,th,pos): x0,y0,x1,y1=b; g=s.gp(pos); m=(y0+y1)/2; k=min(th,(y1-y0-4*s.br)/3); r=k/2; return [rect(x0,y0,x0+tv,y1),s.q(x0+tv+g,y0,x1,y0+k,['tr']),s.q(x0+tv+g,y1-k,x1,y1,['br']),rect(x0+tv+g,m-r,x1-max((x1-x0-tv-g)*s.shy,s.nook if pos in('R','RT') else 0),m+r,(0,r,r,0))]
    def jr(s,b,tv,th,pos):
        """세 조각: 위 팔, 두 기둥을 가운데 줄로 이은 몸, 아래 팔"""
        x0,y0,x1,y1=b; g=s.gp(pos); m=(y0+y1)/2; k=min(th,(y1-y0-4*s.br)/3); a,c=m-k/2,m+k/2
        return [rect(x1-tv,a,x1,y1,(0,0,k,0)),rect(x0,y0,x0+tv,c,(k,0,0,0)),rect(x0+tv-3,a,x1-tv+3,c),s.q(x0,y1-k,x1-tv-g,y1,['bl']),s.q(x0+tv+g,y0,x1,y0+k,['tr'])]
    def hol(s,b,tv,th): x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; return max(s.br*2.4,w-2*tv),max(s.br*1.3,h-2*th),(x0+x1)/2,(y0+y1)/2
    def jm(s,b,tv,th,pos):
        """속공간은 알약. 작은 동그라미는 꿰어 놓은 구슬로 보이므로 넓거나 길게 늘인다"""
        x0,y0,x1,y1=b; a,q,c,m=s.hol(b,tv,th)
        if max(a,q)<1.5*min(a,q) and min(a,q)<s.br*8: A,Q=max(a,min(q*1.5,x1-x0-2*tv*.7)),max(q,min(a*1.5,y1-y0-2*th*.74)); a,q=(A,q) if A/q>=Q/a else (a,Q)
        r=min(a,q)/2; return [s.cen(s.cut(rect(*b),rect(c-a/2,m-q/2,c+a/2,m+q/2,(r,)*4)),c,y0,y1,pos,m)]
    def jo(s,b,tv,th,pos): x0,y0,x1,y1=b; a,q,c,m=s.hol(b,tv,th); R=min(x1-x0,y1-y0)/2; return [s.cen(s.cut(rect(x0,y0,x1,y1,(R,)*4),rect(c-a/2,m-q/2,c+a/2,m+q/2)),c,y0,y1,pos,m)]
    def cups(s,h,th): g=max(s.br*2.8,h-2*th*.93); u=g*.56; return (h-g)/2,g-u,u      # ㅂ: 가로획 굵기, 아래 구멍의 높이, 위 홈의 깊이
    def jb(s,b,tv,th,pos):
        """그릇 위에 그릇: 위 홈과 아래 속공간이 같은 꼴이다. 나란한 ㅂ은 바닥을 닫아 두고 허리를 끊어 아래 속을 위 홈으로 잇는다(바닥이 트이면 ㅐ처럼 보인다. ㅃ의 속은 78까지 벌려 작은 크기에서 세로줄로 뭉치지 않게 한다)"""
        x0,y0,x1,y1=b; a,_,c,_=s.hol(b,tv,th); a=max(a,min(78,(x1-x0)*.31)) if pos[-1:]=='2' else a; k,lo,u=s.cups(y1-y0,th); p=s.cut(rect(*b),s.bowl(c,y0+k,y0+k+lo,a),s.notch(c,y1,a,u)); return [s.cen(p,c,y0,y1) if pos[-1:]!='2' else s.cut(p,rect(c-s.br/2,y0+k+lo-5,c+s.br/2,y1-u/2))]
    def jp(s,b,tv,th,pos):
        """양옆을 컴퍼스로 파내고 가운데는 곧은 홈"""
        x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; c,m=(x0+x1)/2,(y0+y1)/2; q=max(s.br*1.6,h-2*th); flat=min(1,max(0,(w/h-1.1)/1.2)); a=max(s.br*2.2,w*(.17+.04*flat)); d=(w-2*min(tv*.8,w*.255)-a)/2
        if d>=q/2: r=q/2; L=rect(x0-9,m-r,x0+d,m+r,(0,r,r,0))
        else: R=(q*q/4+d*d)/2/d; e=math.degrees(math.asin(min(1,q/2/R))); L=shape(('M',(x0-9,m+q/2)),('L',(x0-9,m-q/2)),('L',(x0,m-q/2)),*cc(x0+d-R,m,R,-e,e))
        return [s.cen(s.cut(rect(*b),L,L.transform(-1,0,0,1,x0+x1,0),rect(c-a/2,m-q/2,c+a/2,m+q/2)),c,y0,y1,pos,m)]
    # ㅅ 갈래: 바깥선은 큰 원호 하나, 가랑이는 반원 천장의 문
    kap,topw,arch,gate,toe=.92,.62,.2,.21,60
    def edge(s,x0,y0,x1,y1,tv,th):
        """오른쪽 바깥선: 위 끝, 아래 끝, 원호의 반각"""
        w,h=x1-x0,y1-y0; P,Q=((x0+x1)/2+min(tv*s.topw,w*.25),y1),(x1,y0+min(s.toe,h*.5)); al=math.degrees(math.atan2(Q[0]-P[0],P[1]-Q[1])); return P,Q,min(al,90-al)*s.kap
    def flare(s,x0,y0,x1,y1,tv,th,solid=False,low=1):
        c=(x0+x1)/2; w,h=x1-x0,y1-y0; g=0 if solid else s.br; n=min(w*s.arch,h*.42)*(low if w>700 else 1); P,Q,phi=s.edge(x0,y0,x1,y1,tv,th); k=0 if solid else math.degrees(math.asin(min(1,g/2/n))); e=y0+max(0,min(h*s.gate,w*.62)-n)      # 키가 크면 가랑이도 높게
        r=shape(('M',(c+(-3 if solid else g/2),y1)),('L',P),*bow(P,Q,phi),('L',(x1,y0)),('L',(c+n,y0)),('L',(c+n,e)),*cc(c,e,n,0,90-k),*([('L',(c-3,e+n))] if solid else [])); return [r,r.transform(-1,0,0,1,2*c,0)]
    def js(s,b,tv,th,pos): return s.flare(*b,max(tv,(b[2]-b[0])*.29) if pos[-1:]!='2' else tv,th,pos[-1:]=='2',.92)      # 넓은 ㅅ은 머리를 넓히고 가랑이를 낮춘다
    def jj(s,b,tv,th,pos): x0,y0,x1,y1=b; w=x1-x0; k=min(th,(y1-y0)*.42); p=s.union([rect(x0,y1-k,x1,y1)]+s.flare(x0,y0,x1,y1-k+2,tv*.86,th,True)); return [s.cen(p,(x0+x1)/2,y0,y1,pos)]
    def ss(s,j,b,tv,th,pos): x0,y0,x1,y1=b; m=(x0+x1)/2; g=s.br/2; f=s.js if j=='ㅆ' else s.jj; return f((x0,y0,m-g,y1),tv,th,'2')+f((m+g,y0,x1,y1),tv,th,'2')
    def top(s,b,tv,th,t=.56,q=.15): x0,y0,x1,y1=b; w=x1-x0; k=min(th*t,(y1-y0)*q); return (x0+x1)/2,k,max(2*k,w*.66)      # ㅊㅎ 꼭지의 가운데, 높이, 너비
    def jch(s,b,tv,th,pos): x0,y0,x1,y1=b; c,k,a=s.top(b,tv,th,.75,.2); p=s.union([s.dome(c,y1-k-2,y1,a)]+s.jj((x0,y0,x1,y1-k),tv,th*.94,'2')); return [s.cen(p,c,y0,y1,pos)]
    def jh(s,b,tv,th,pos):
        x0,y0,x1,y1=b; c,k,a=s.top(b,tv,th); w=x1-x0; y=y1-k; q=min(th*.86,(y-y0)*.3); i=0 if pos[:1] in 'RM' or pos[-1:]=='2' else w*.02; return [s.cen(s.union([s.dome(c,y-2,y1,a),rect(x0,y-q,x1,y)]),c,y0,y1,pos)]+s.jo((x0+i,y0,x1-i,y-q-s.br),tv,th*min(1.05,max(.92,77/th)),pos)      # 네 층이 쌓여 가로획이 84보다 얇아지면 고리의 획만 77까지 되살린다(홀 훌 흙)
    def double(s,j,b,tv,th,pos):
        x0,y0,x1,y1=b; a,c=DBL[j]
        if j in 'ㅆㅉ': return s.ss(j,b,tv,th,pos)
        g=s.br; k={'ㄲ':.5,'ㄸ':.5,'ㅃ':.5,'ㄳ':.45,'ㄵ':.42,'ㄶ':.4,'ㄺ':.54,'ㄻ':.5,'ㄼ':.49,'ㄽ':.5,'ㄾ':.52,'ㄿ':.49,'ㅀ':.48,'ㅄ':.51}.get(j,.5); m=x0+(x1-x0-g)*k; w=lambda c,q:s.twain(j,q,s.wall(c,q,tv),tv,th,pos); return s.jamo(a,(x0,y0,m,y1),w(a,m-x0),th,pos+'2')+s.jamo(c,(m+g,y0,x1,y1),w(c,x1-m-g),th,pos+'2')
    def twain(s,j,q,t,tv,th,pos):
        """ㄲㄸㅃ 낱자 하나(너비 q)의 세로획. 가로획이 굵은 글자(옅은 글자)일수록 기둥에 가깝게 굵힌다. 받침이 없으면 끝까지, 있으면 가로획이 160을 넘을 때부터"""
        if j=='ㅃ': return min(tv,max(t,(q-156)/2)) if q>=300 else t      # 삐: 속을 156까지 좁혀 벽을 빠와 같게 한다
        if j not in 'ㄲㄸ': return t
        z=lambda a,b:min(1,max(0,(th-a)/(b-a))); k,top=(.55,160) if j=='ㄲ' else (.52,156); t=t if j=='ㄲ' else max(q*.38,min(104,q*.42))
        return max(t,min(top,q*(.42+(k-.42)*z(125,160)))) if pos=='R' else max(t,min(140,q*(.42+(k-.42)*z(160,185))))
    def alone(s,j,f=1):
        """낱자"""
        cx,cy=s.X0+s.W/2,s.Y0+s.H/2; s.wf,s.nook=1,0
        if j not in JUNG:
            w=s.W*(.84 if j not in DBL else .98); h=s.H*(.8 if j not in 'ㅊㅎ' else .9); T=lambda D:max(D[c] for c in DBL.get(j,j)); th=min(s.th*f,(h-(s.br if 'ㅎ' in DBL.get(j,j) else 0))/(T(s.N)+T(s.M))); return s.union(s.jamo(j,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),s.wall(j,w,min(s.tv*f,th*s.vh)),th,'A'))
        o=s.plan('ㅇ',j,'')
        if not o['vv'] and o['hv'] in 'ㅗㅛ': o['c0']=o['b1']+s.H*.46
        if not o['vv'] and o['hv'] in 'ㅜㅠ': o['u0']=o['b0']-s.H*.43
        C=(o['cx0'],o['c0'],o['cx1'],o['c1']); p=s.union((s.beam(o,C) if o['hv'] else [])+(s.stem(o,C) if o['vv'] else [])); b=p.bounds; return p.transform(1,0,0,1,cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2 if not o['vv'] else 0)
# ───── 로마자. 한글의 조각을 그대로 쓴다: 둥근 글자는 ㅇ(겉은 둥글고 속은 네모), 팔은 ㄷㅌ의 사분원, 사선은 ㅅ의 큰 원호, V W Y의 속은 자로 판 쐐기, 2는 ㄹ이고 S는 뒤집은 ㄹ, 점은 ㅡ처럼 위가 둥근 돌
def roman(H,X=LH,AS=808,DE=-206):
    g=H.br; h=g/2; C=CH; o=8; S,t=196,144; s,u=180,126; Z=H.union; cut=H.cut; L={}; T_,B_=H.Y0+H.H,H.Y0
    def R(x0,y0,x1,y1,*k,r=None): e=min(x1-x0,y1-y0) if r is None else r; return rect(x0,y0,x1,y1,tuple(e if c in k else 0 for c in('tl','tr','br','bl')))
    fx=lambda p,w:p.transform(-1,0,0,1,w,0); fy=lambda p,q:p.transform(1,0,0,-1,0,q); half=lambda p,w,q:p.transform(-1,0,0,-1,w,q); mv=lambda p,x,y=0:p.transform(1,0,0,1,x,y)      # 좌우, 위아래, 반 바퀴, 옮기기
    sl=lambda p,x:cut(p,rect(x-h,-400,x+h,1200))      # 세로 틈
    def ring(x0,y0,x1,y1,a,b,r=None): e=min(x1-x0,y1-y0)/2 if r is None else r; return cut(rect(x0,y0,x1,y1,(e,)*4),rect(x0+a,y0+b,x1-a,y1-b))      # 엽전
    left=lambda p,x:cut(p,rect(x-h,-400,2000,1200)); right=lambda p,x:cut(p,rect(-900,-400,x+h,1200))
    def door(c,y,w,d): r=min(w/2,d); return rect(c-w/2,y-9,c+w/2,y+d,(r,r,0,0))      # 아래에서 판 아치
    def wedge(c,y,m,d):
        """자로 판 쐐기. y에서 반너비 m으로 열려 d만큼 내려가(-면 올라가) 틈의 너비로 끝난다"""
        e=9 if d>0 else -9; q=m+(m-h)*9/abs(d); return poly((c-q,y+e),(c+q,y+e),(c+h,y-d),(c-h,y-d))
    def vee(w,t,q,a,f,m,d,e=0):
        """V: 바깥은 ㅅ의 원호로 바닥까지 모으고, 속은 쐐기가 바닥 가까이까지 내려와 틈으로 이어진다. t: V 하나의 너비(w보다 좁으면 둘을 이은 W), a: 발 너비의 반, e: 가운데 봉우리 밑을 파는 높이"""
        c,X=w/2,sorted({t/2,w-t/2}); p=cut(fy(tower(0,0,w,q,c-t/2+a,f,.24),q),*[wedge(x,q,m,d) for x in X],*([wedge(c,0,c-t/2-a,-e)] if e else []))
        for x in X: p=sl(p,x)
        return p
    def dia(a,b,c,d,phi=9): return shape(('M',a),*bow(a,b,phi),('L',c),*bow(c,d,phi),('L',a))      # 시계 방향. 두 변이 오목한 사선
    stone=lambda c,y,w=190,k=122: H.dome(c,y,y+k,w)
    # ── 큰 글자
    w=712; L['A']=cut(tower(0,0,w,C,132,66),door(w/2,0,240,180),wedge(w/2,315,92,-360),rect(w/2-h,306,w/2+h,C+9))      # ㅅ의 틈이 가로줄에서 멈춘다
    b=[R(S+g,320,604,C,'tr','br',r=225),R(S+g,0,632,454,'tr','br',r=227)]; L['B']=Z([R(0,0,S,C),cut(Z(b),rect(0,t,632-S,320),rect(0,454,604-S,C-t))])
    w=704; O=ring(0,-o,w,C+o,S,t); L['O']=sl(O,w/2); c=w/2+h
    L['C']=Z([left(O,w/2),R(c,C+o-t,624,C+o,'br'),R(c,-o,634,t-o,'tr')])
    L['D']=Z([R(0,0,S,C),cut(R(S+g,0,680,C,'tr','br',r=C/2),rect(0,t,680-S,C-t))])
    L['E']=Z([R(0,0,S,C),R(S+g,C-t,520,C,'br'),R(S+g,C/2-62,490,C/2+62,'tr','br',r=62),R(S+g,0,532,t,'tr')])
    L['F']=Z([R(0,0,S,C),R(S+g,C-t,516,C,'br'),R(S+g,306,480,436,'tr','br',r=65)])
    L['G']=Z([left(O,w/2),R(c,C+o-t,628,C+o,'br'),cut(R(c,-o,668,394,'br',r=306),rect(0,t-o,668-S,254))])      # 안쪽은 가로줄 하나와 ㅇ의 네모난 속만
    w=620; n=(C-150)/2; L['H']=Z([R(0,0,S,C),cut(R(S+g,0,w,C),rect(S,-9,w-S,n),rect(S,C-n,w-S,C+9))])
    L['I']=R(0,0,S,C); L['J']=Z([R(236,-o,236+S,C,'br'),R(0,-o,236-g,t-o,'tl')])
    def fan(w,q,a,f,r,d,kap=.6):
        """누운 ㅅ. 왼쪽이 꼭대기, 오른쪽에서 높이 2r, 깊이 d의 문을 판다"""
        p=tower(0,0,q,w,a,f,kap).transform(0,1,-1,0,w,0); return cut(p,rect(w-d,q/2-r,w+9,q/2+r,(r,0,0,r)))
    L['K']=(Z([R(0,0,S,C),mv(fan(482,C,95,170,176,208),S+g)]),0,18)
    L['L']=Z([R(0,0,S,C),R(S+g,0,516,t,'tr')])
    def em(w,q,C,a,b): c=w/2; r=c-q; return sl(cut(R(0,0,w,C),H.notch(c,C,2*r,r),*[door(x,0,a,b) for x in(q+a/2,w-q-a/2)]),c)
    L['M']=em(936,182,C,148,430); L['W']=vee(948,524,C,82,86,86,676,560)
    w,q=690,184; x=w-q-g; L['N']=Z([shape(('M',(0,0)),('L',(0,C)),('L',(q+38,C)),*bow((q+38,C),(x,244),5),('L',(x,0)),('L',(x-118,0)),*bow((x-118,0),(q,526),5),('L',(q,0))),R(w-q,0,w,C)])      # 왼 기둥과 사선이 한 몸
    def pee(w,y): return cut(R(S+g,y,w,C,'tr','br',r=(C-y)/2),rect(0,y+t*.94,w-S,C-t))
    L['P']=Z([R(0,0,S,C),pee(616,290)])
    rr=shape(('M',(S+g,338)),('L',(456,338)),*bow((456,338),(670,64),24),('L',(670,0)),('L',(S+g+172,0)),*cc(S+g,0,172,0,90)); L['R']=Z([R(0,0,S,C),pee(622,312),rr])
    w=704; r=w/2; L['Q']=Z([L['O'],cut(R(r+h,-o,w+46,t-o,'tr'),rect(S,t-o-9,w-S,C))])
    def S2(w,q,S,t):
        """ㄹ의 몸을 좌우로 뒤집고 바깥 귀를 크게 굴린다"""
        a,b=(q-t)/2,(q+t)/2; return Z([rect(0,a,S,q,(S,0,0,t)),rect(w-S,0,w,b,(0,t,S,0)),R(S-3,a,w-S+3,b),R(S+g,q-t,w-10,q,'br'),R(10,0,w-S-g,t,'tl')])
    L['S']=mv(S2(600,C+2*o,S,t),0,-o)
    w=610; L['T']=Z([R(w/2-S/2,0,w/2+S/2,C),R(0,C-t,w/2-S/2-g,C,'bl'),R(w/2+S/2+g,C-t,w,C,'br')])
    w=650; L['U']=sl(cut(R(0,-o,w,C,'bl','br',r=300),rect(S,t-o,w-S,C+9)),w/2)
    L['V']=vee(656,656,C,90,92,108,676)
    def ex(w,q,a,f,m,d): p=cut(tower(0,0,w,q/2+3,a,f,.8),door(w/2,0,m,d)); return sl(Z([p,fy(p,q)]),w/2)
    L['X']=ex(698,C,112,66,254,132)
    w,k=648,382; p=mv(cut(fy(tower(0,0,w,k,S/2+h,92,.55),k),wedge(w/2,k,108,336)),0,C-k); L['Y']=sl(Z([p,R(w/2-S/2-h,0,w/2+S/2+h,C-k+2)]),w/2)      # 곧은 줄기가 높이의 반. V는 바닥까지 모이고 Y는 서 있다
    def zed(w,q,t,d,phi=5): a=w-d; return Z([R(0,q-t,a-g,q,'bl'),R(d+g,0,w,t,'tr'),R(a,q-t-3,w,q),R(0,0,d,t+3),dia((w,q-t),(d,t),(0,t),(a,q-t),phi)])
    L['Z']=zed(600,C,t,258)
    # ── 숫자
    L['0']=sl(ring(0,-o,590,C+o,S,t),295)
    L['1']=Z([R(150,0,150+S,C),R(0,C-t,150-g,C,'bl')])
    w=560; a,b=C/2-3-t/2,C/2-3+t/2; L['2']=Z([R(8,C+o-t,176,C+o,'bl'),cut(R(176+g,a,w,C+o,'tr','br',r=(C+o-a)/2),rect(0,b,w-S,C+o-t)),rect(S-3,a,300,b),R(0,0,S,b,'tl',r=150),R(S+g,0,w,t,'tr')])      # ㄹ
    w=566; three=cut(Z([R(200,320,546,C+o,'tr','br',r=229),R(200,-o,w,454,'tr','br',r=231)]),rect(0,t-o,w-S,320),rect(0,454,546-S,C+o-t)); L['3']=Z([three,R(8,C+o-t,175,C+o,'bl'),R(0,-o,175,t-o,'tl')])
    x=338; L['4']=Z([R(x,0,x+S,C),cut(shape(('M',(x-g,C)),('L',(x-g,158)),('L',(0,158)),('L',(0,312)),*bow((0,312),(206,C),10)),rect(196,302,x,496,(60,0,0,0))),R(x+S+g,158,x+S+g+96,302,'tr')])
    a,b=344,484; L['5']=Z([rect(0,a,S,C,(0,0,0,b-a)),R(S-3,a,300,b),cut(R(205,-o,w,b,'tr','br',r=(b+o)/2),rect(0,t-o,w-S,a)),R(S+g,C-t,530,C,'br'),R(0,-o,180,t-o,'tl')])
    w=576; c=w/2; L['6']=Z([cut(R(0,-o,c-h,C+o,'tl','bl',r=c),rect(S,t-o,c,340),rect(S,478,c,C+o-t)),cut(R(c+h,-o,w,478,'tr','br',r=243),rect(0,t-o,w-S,340)),R(c+h,C+o-t,538,C+o,'br')]); L['9']=half(L['6'],w,C)
    L['7']=Z(H.jg((0,0,560,C),S+8,t,'R'))
    w=584; L['8']=sl(cut(Z([R(18,324,w-18,C+o,'tl','tr','br','bl',r=227),R(0,-o,w,452,'tl','tr','br','bl',r=230)]),rect(S,t-o,w-S,324),rect(S+10,452,w-S-10,C+o-t)),w/2)
    # ── 작은 글자
    w=512; e=w-s-g; L['a']=Z([R(w-s,0,w,X+o,'tr'),R(14,X+o-u,e,X+o,'bl'),cut(R(0,-o,e,360,'tl','bl',r=184),rect(s*.94,u-o-4,w,360-u+6))])
    bowl=lambda w:cut(R(s+g,-o,w,X+o,'tr','br',r=X/2+o),rect(0,u-o,w-s,X+o-u))
    w=572; L['b']=Z([R(0,0,s,AS),bowl(w)]); L['d']=fx(L['b'],w); L['p']=Z([R(0,DE,s,X),bowl(w)]); L['q']=fx(L['p'],w)
    w=568; O=ring(0,-o,w,X+o,s,u); L['o']=sl(O,w/2); c=w/2+h
    L['c']=Z([left(O,w/2),R(c,X+o-u,508,X+o,'br'),R(c,-o,516,u-o,'tr')])
    L['e']=Z([left(O,w/2),cut(R(c,206,w,X+o,'tr',r=w/2),rect(0,304,w-s,X+o-u)),R(c,-o,536,u-o,'tr')])
    x=112; L['f']=Z([R(x,0,x+s,AS,'tl'),R(x+s+g,AS-u,482,AS,'br'),R(x+s+g,X-u,452,X,'br'),R(0,X-u,x-g,X,'bl')])
    tail=lambda w:[R(w-s,DE,w,X,'br'),R(22,DE,w-s-g,DE+118,'tl')]
    w=560; e=w-s-g; L['g']=Z(tail(w)+[cut(R(0,-o,e,X+o,'tl','bl',r=X/2+o),rect(s,u-o,w,X+o-u))])
    arch=lambda x,w,s,r=230:cut(R(x,0,w,X+o,'tr',r=r),rect(x-9,-9,w-s,X+o-u))
    w=548; L['h']=Z([R(0,0,s,AS),arch(s+g,w,s)]); L['n']=Z([R(0,0,s,X),arch(s+g,w,s)]); L['u']=half(L['n'],w,X)
    L['i']=Z([R(0,0,s,X),stone(s/2,X+38,196)]); L['j']=Z([R(143,DE,143+s,X,'br'),R(0,DE,118,DE+118,'tl'),stone(143+s/2,X+38,196)])
    L['k']=(Z([R(0,0,s,AS),mv(fan(398,X,74,146,136,166),s+g)]),0,18); L['l']=R(0,0,s,AS)
    q=168; k=112; L['m']=Z([R(0,0,q,X),arch(q+g,2*q+g+k,q,190),arch(2*q+2*g+k,3*q+2*g+2*k,q,190)])
    L['r']=Z([R(0,0,s,X),R(s+g,X-150,412,X,'br')])
    L['s']=mv(S2(490,X+2*o,s,120),0,-o)
    x=106; L['t']=Z([R(x,0,x+s,X+162,'bl'),R(x+s+g,X-u,452,X,'br'),R(x+s+g,0,462,u,'tr'),R(0,X-u,x-g,X,'bl')])
    L['v']=vee(572,572,X,86,82,92,512); L['w']=vee(842,468,X,74,76,74,512,426); L['x']=ex(584,X,100,56,206,106)
    w=552; e=w-s-g; L['y']=Z(tail(w)+[cut(R(0,-o,e,X,'bl',r=230),rect(s,u-o,w,X+9))])
    L['z']=zed(494,X,120,214)
    # ── 로마자 확장. 새 획을 만들지 않고 위 글자들의 조각을 나눠 쓴다
    def eszett(q,S,t,w,e,y,k):
        """기둥이 위에서 둥글게 넘어가 3처럼 두 번 휜다. 기둥과 배 사이는 e만큼 바닥까지 트인다. y, k: 허리의 아래와 굵기"""
        b=R(S+g,-o,w,y+k,'tr','br',r=(y+k+o)/2); r=cut(Z([R(S+g,y,w-18,q,'tr','br',r=(q-y)/2),b]),rect(0,t-o,w-S,y),rect(0,y+k,w-S-18,q-t),rect(0,y-9,S+e,q-t),rect(0,-99,S+e+100,y)); return Z([R(0,0,S,q,'tl',r=S),r,op(R(S+e,-o,S+e+103,t-o,'tl'),b,PathOp.INTERSECTION)])
    L['ß']=eszett(AS+o,s,u,560,92,338,112); L['ẞ']=eszett(C+o,S,t,640,104,312,124)
    ee=lambda x:[R(x,0,x+S,C),R(x+S+g,C-t,x+S+g+288,C,'br'),R(x+S+g,C/2-62,x+S+g+256,C/2+62,'tr','br',r=62),R(x+S+g,0,x+S+g+300,t,'tr')]      # E
    x=340; L['Æ']=Z([cut(tower(0,0,2*x,C,92,66),rect(x+2,-9,2*x+9,C+9),door(x-14,0,236,206),rect(x-g,314,x+9,C+9))]+ee(x)); w=620; L['Œ']=Z([left(ring(0,-o,w,C+o,S,t),w/2)]+ee(w/2+h))
    k=170; er=lambda x:[R(x,0,x+k,X),cut(R(x+k+g,206,x+k+g+278,X+o,'tr',r=230),rect(0,304,x+g+278,X+o-u)),R(x+k+g,-o,x+k+g+262,u-o,'tr')]      # 가운데 기둥과 e의 오른쪽
    e=307; L['æ']=Z([R(14,X+o-u,e,X+o,'bl'),cut(R(0,-o,e,360,'tl','bl',r=184),rect(k*.94,u-o-4,900,360-u+6))]+er(e+g)); w=540; L['œ']=Z([left(ring(0,-o,w,X+o,k,u),w/2)]+er(w/2+h))
    def slash(w,q,S,t,k,a):
        """빗금이 ㅇ의 세로 틈을 대신한다. 빗금 양옆이 다리다. k: 빗금 굵기, a: 빗금 끝이 옆에서 들어온 만큼"""
        A,B=(a,-o),(w-a,q+o); n=math.dist(A,B); ux,uy=(B[0]-A[0])/n,(B[1]-A[1])/n; f=lambda r:poly(*[(P[0]+ux*200*d-uy*r*e,P[1]+uy*200*d+ux*r*e) for P,d,e in((A,-1,1),(B,1,1),(B,1,-1),(A,-1,-1))])
        return Z([cut(ring(0,-o,w,q+o,S,t),f(k/2+g)),H.cut(f(k/2),rect(-900,-900,1900,-o),rect(-900,q+o,1900,1900))])
    L['Ø']=slash(704,C,S,t,74,66); L['ø']=slash(568,X,s,u,62,50)
    w=616; y=172; q=y+440; L['Þ']=Z([R(0,0,S,C),cut(R(S+g,y,w,q,'tr','br',r=220),rect(0,y+t*.94,w-S,q-t*.94))]); L['þ']=Z([R(0,DE,s,AS),bowl(572)])
    k=48; L['Ð']=Z([cut(L['D'],rect(-9,C/2-k-g,S+h,C/2+k+g)),R(-72,C/2-k,S+92,C/2+k,'tr','br',r=k)])
    # ð와 δ는 오른벽이 큰 원호로 휘어 올라 목이 된다. ð는 짧은 가로 막대가 목 양옆에 걸리고, δ는 목 끝에 S의 윗팔이 붙는다
    w=572; q=520; c=w/2+h; y=300
    def wide(p,q,e,d):
        """원호를 같은 중심에서 d만큼 넓힌 두 끝과 볼록한 만큼"""
        L_=math.dist(p,q); f=2*math.atan(2*e/L_); r=L_/2/math.sin(f); a=r*math.cos(f)/L_; X0,Y0=(p[0]+q[0])/2-(q[1]-p[1])*a,(p[1]+q[1])/2+(q[0]-p[0])*a; k=(r+d)/r; m=lambda z:(X0+(z[0]-X0)*k,Y0+(z[1]-Y0)*k); return m(p),m(q),e*k
    def neck(x,e,d=0):
        a,b,i=wide((w,y),(x+s,AS),e,d); a_,b_,i_=wide((w-s,y),(x,AS),e,-d); return shape(('M',(a[0],a[1]-3)),('L',a),*crv(a,b,i),('L',b_),*crv(b_,a_,-i_),('L',(a_[0],a_[1]-3)))
    body=lambda x,e:[left(ring(0,-o,w,q,s,u),w/2),cut(R(c,-o,w,y+9,'br',r=248),rect(0,u-o,w-s,q)),neck(x,e),R(c,q-u,w-s+9,q)]
    L['ð']=Z(body(150,62)+[cut(R(74,622,320,714,'bl'),neck(150,62,g)),cut(R(400,622,636,714,'br'),neck(150,62,g))])
    L['δ']=Z(body(110,75)+[cut(R(200,AS-u,600,AS,'br'),neck(110,75,g),rect(0,0,290,AS))])
    L['ː']=Z([poly((0,X-40),(130,X-40),(65,X-165)),poly((0,40),(130,40),(65,165))])
    # 그리스 글자 가운데 이어 붙이면 티가 나는 것
    w=552; L['μ']=L['µ']=Z([R(0,DE,s,X),R(w-s,0,w,X),R(s+g,0,w-s+9,u)]); w=690; k=166; L['π']=Z([R(120,0,120+k,X),R(w-120-k,0,w-120,X),R(120,X-u,w-120,X),R(0,X-u,120-g,X,'bl'),R(w-120+g,X-u,w,X,'br')])
    w=560; c=w/2; L['σ']=Z([cut(ring(0,-o,w,X,s,u),rect(c-h,-99,900,900)),cut(R(c+h,-o,w,X,'br',r=c),rect(0,u-o,w-s,X-u)),R(c+h,X-u,w+92,X,'br')])
    def spear(p,c,k,y0,y1): return Z([cut(p,rect(c-k/2-g,-400,c+k/2+g,1200)),R(c-k/2,y0,c+k/2,y1)])      # 가운데를 꿰는 기둥. 양옆이 틈이다
    # 아래 획이 오른쪽 끝에서 그대로 꺾여 내려가는 꼬리: ς ζ ξ가 함께 쓴다. ζ의 줄기는 원호 둘(왼끝에서 세로로 서는 원), ξ는 뒤집은 3, ω는 u 둘을 등지게 놓고 가운데 기둥을 낮춘 것
    hook=lambda x:cut(R(x,-168,x+231.5,u-o,'tr','br',r=150),rect(0,-400,x+91.5,-o)); w=568; c=w/2+h; O=left(ring(0,-o,w,X+o,s,u),w/2); L['ς']=Z([O,R(c,X+o-u,508,X+o,'br'),hook(c)])
    y=276; T=AS-u; L['ζ']=Z([R(10,T,230-g,AS,'bl'),shape(('M',(230,AS)),('L',(450,AS)),('L',(450,T)),*bow((450,T),(s,300),math.degrees(math.atan2(450-s,T-300))),('L',(s,y-9)),('L',(0,y-9)),('L',(0,y)),*crv((0,y),(230,T),-math.dist((0,y),(230,T))/2*math.tan(math.atan2(230,T-y)/2)),('L',(230,AS))),cut(O,rect(-9,y,900,900)),hook(c)])
    L['ξ']=Z([cut(Z([R(20,344,300,AS+o,'tl','bl',r=236),R(0,-o,300,464,'tl','bl',r=236)]),rect(s,u-o,900,344),rect(s+20,464,900,AS+o-u)),R(300+g,AS+o-u,515,AS+o,'br'),hook(300+g)])
    q=168; k=112; w=3*q+2*(k+g); p=cut(R(0,-o,q+k,X,'bl',r=190),rect(q,u-o,900,X+9)); L['ω']=Z([p,R(q+k+g,0,w-q-k-g,430),fx(p,w)])
    # 꼬리는 쉼표와 같은 사분원. 획 끝이나 틈의 한쪽 선에 맞추어, 붙인 티가 없이 한 획으로 내려온다. (왼 끝, 너비, 길이)
    for a,b_,x,n,d in(('Ç','C',364.5,130,146),('ç','c',296.5,122,132),('Ş','S',249,130,146),('ş','s',163,122,132),('Ţ','T',207,130,136),('ţ','t',311,122,124)): L[a]=Z([L[b_],R(x,-o-d,x+n,4-o if b_ not in 'Tt' else 4,'br')])
    for a,b_,x,y,n,d in(('Ą','A',712,0,130,144),('ą','a',512,0,122,132),('Ę','E',532,0,130,144),('ę','e',536,-o,122,126),('Į','I',196,0,130,144),('į','i',180,0,122,132),('Ų','U',467,-o,130,138),('ų','u',548,0,122,132)): L[a]=Z([L[b_],R(x-n,y-d,x,y+(3 if a!='Ų' else 40),'bl')])
    # 둥근 바닥 아래의 쉼표는 위 끝만 내려, 꼬리 끝이 다른 글자와 같은 DE에 선다
    for a,b_ in(('Ģ','G'),('Ș','S'),('ș','s')): q=L[b_].bounds; x=(q[0]+q[2])/2; L[a]=Z([L[b_],R(x-65.5,DE,x+65.5,-29,'br')])
    w=640; k=156; L['φ']=spear(ring(0,-o,w,X+o,152,u),w/2,k,DE,AS); L['ψ']=spear(cut(R(0,-o,w,X,'bl','br',r=240),rect(152,u-o,w-152,X+9)),w/2,k,DE,AS); w=720; L['Φ']=spear(ring(0,64,w,C-64,172,t),w/2,176,0,C)
    k=440; p=sl(ring(0,165,k,165+k,136,112),k/2); L['∞']=Z([p,mv(p,k-136)]); q=k-136+k/2; L['∝']=Z([p,cut(mv(p,k-136),rect(q,-99,2999,2999)),R(q+g/2,165+k-112,q+168,165+k,'br'),R(q+g/2,165,q+168,277,'tr')])
    w=690; c=w/2; k=118; L['Ω']=Z([sl(cut(ring(0,62,w,C+o,S,t),rect(-9,-99,w+9,k+g),rect(c-84,0,c+84,400)),c),R(-6,0,c-84,k,'tl'),R(c+84,0,w+6,k,'tr')])
    w=606; k=190; e=g/math.sin(math.atan2(AS,w-k-30)); L['λ']=Z([dia((30+k,AS),(w,0),(w-k,0),(30,AS),5),cut(dia((336,540),(k,0),(0,0),(196,540),4),shape(('M',(900,AS)),('L',(900,0)),('L',(w-k-e,0)),*bow((w-k-e,0),(30-e,AS),5),('L',(900,AS))))])
    k=132; w=366; y=226; p=Z([R(0,-o,k,AS+o,'tl','bl'),R(k+g,-o,k+g+170,104,'tr'),cut(R(k+g,y,w,AS+o,'tr','br',r=(w-k-g)*.98),rect(0,y+96,w-126,AS+o-102))]); L['ℓ']=(p.transform(1,0,.2,1,0,0),15,0)      # 고리와 꼬리가 있는 ℓ. l과 갈린다
    # ── 부호
    m=C/2; M_=(T_+B_)/2; dot=lambda x,y,r:rect(x-r,y-r,x+r,y+r,(r,)*4)
    L['.']=stone(95,0); L[',']=R(0,-118,176,130,'br'); L['·']=stone(80,m-52,160,104); L['•']=sl(dot(120,m-8,120),120); L[':']=Z([stone(95,0),stone(95,350)]); L[';']=Z([L[','],stone(88,350)]); L['…']=Z([stone(95+x,0) for x in(0,250,500)])
    L['!']=Z([mv(fy(tower(0,0,224,532,64,42,.9),532),0,C-532),stone(108,0)])
    L['?']=Z([R(0,C+o-t,160,C+o,'bl'),cut(R(185,334,534,C+o,'tr','br',r=221),rect(0,468,534-S,C+o-t)),R(185,176,185+S,420),stone(185+S/2,0,S)])
    q1=R(0,C-268,118,C,'bl','br',r=59); L["'"]=q1; L['"']=Z([q1,mv(q1,166)]); q2=R(0,C-236,164,C,'br'); q3=half(q2,164,2*C-236); L['’']=q2; L['‘']=q3; L['”']=Z([q2,mv(q2,198)]); L['“']=Z([q3,mv(q3,198)])
    L['`']=R(0,X+50,190,X+190,'bl'); bar=lambda w,k=112:R(0,m-k/2-20,w,m+k/2-20,'tl','tr',r=k); L['-']=bar(312); L['–']=sl(bar(480),240); L['—']=sl(bar(880),440); L['_']=sl(rect(0,-180,600,-72),300)
    L['|']=rect(0,B_,116,T_); L['/']=poly((0,B_),(146,B_),(476,T_),(330,T_)); L['\\']=fx(L['/'],476)
    L['(']=shape(('M',(180,T_)),('L',(312,T_)),*crv((312,T_),(312,B_),152),('L',(180,B_)),*crv((180,B_),(180,T_),-180)); L[')']=fx(L['('],312)
    # 대괄호와 중괄호는 ㄷ으로 읽히지 않게 가늘게 긋고 안쪽을 넉넉히 비운다
    q,k,w=95,102,226; p=Z([rect(0,B_,q,T_),R(q+g,T_-k,w,T_,'br'),R(q+g,B_,w,B_+k,'tr')]); L['[']=(p,0,30); L[']']=(fx(p,w),30,0)
    x=83; w=x+q+g+98; p=Z([R(x,B_,x+q,T_,'tl','bl',r=q),R(x+q+g,T_-k,w,T_,'br'),R(x+q+g,B_,w,B_+k,'tr'),R(0,M_-58,x-g,M_+58,'tl','bl',r=58)]); L['{']=(p,0,30); L['}']=(fx(p,w),30,0)
    # ── 셈
    a=520; b=128; v=150; plus=Z([rect(a/2-v/2,m-a/2,a/2+v/2,m+a/2),R(0,m-b/2,a/2-v/2-g,m+b/2,'bl'),R(a/2+v/2+g,m-b/2,a,m+b/2,'br')]); L['+']=plus; L['−']=mv(bar(a),0,20)
    eq=lambda y,k=120:sl(R(0,y,a,y+k,'tl','tr',r=k),a/2); L['=']=Z([eq(m+36),eq(m-156)]); L['±']=Z([mv(plus,0,86),eq(m-334,110)]); L['÷']=Z([sl(rect(0,m-60,a,m+60),a/2),stone(a/2,m+60+46,184,116),stone(a/2,m-60-46-116,184,116)]); L['×']=mv(ex(500,500,84,64,150,96),0,m-250)
    def chev(w,q,a,k): y=q/2; return shape(('M',(0,y+a)),*crv((0,y+a),(w,q),w*.05),('L',(w,q-k)),('L',(w*.36,y)),('L',(w,k)),('L',(w,0)),*crv((w,0),(0,y-a),w*.05))
    L['<']=mv(chev(470,540,66,150),0,m-270); L['>']=fx(L['<'],470); p=mv(chev(250,380,54,128),0,m-190); L['‹']=p; L['›']=fx(p,250); L['«']=Z([p,mv(p,250+g)]); L['»']=fx(L['«'],500+g)
    L['~']=(lambda p:Z([p,half(p,490,2*m)]))(cut(R(0,m-1,300,m+150,'tl','tr',r=150),rect(110,m-9,190,m+40,(40,40,0,0))))
    L['^']=mv(sl(cut(tower(0,0,440,270,64,56),door(220,0,150,86)),220),0,C-270); k=172; w=2*k+g; L['*']=mv(Z([R(0,k+g,k,w,'tr','bl'),R(k+g,k+g,w,w,'tl','br'),R(0,0,k,k,'tl','br'),R(k+g,0,w,k,'tr','bl')]),0,C-w)
    x1,x2,v,k=128,392,122,104; L['#']=Z([rect(x1,0,x1+v,C),rect(x2,0,x2+v,C)]+[q for y in(162,504) for q in(R(0,y,x1-g,y+k,'bl'),rect(x1+v+g,y,x2-g,y+k),R(x2+v+g,y,x2+v+x1,y+k,'tr'))])
    p=sl(ring(0,0,286,364,96,84),143); L['%']=Z([mv(p,0,C-364),mv(p,524),poly((186,0),(310,0),(624,C),(500,C))])
    p=fx(three,566); L['&']=Z([p,R(366+g,C+o-t,548,C+o,'br'),cut(R(366+g,-o,626,454,'br',r=235),rect(380,t-o,626-S,460)),R(626+g,454-t,740,454,'br')])
    L['$']=Z([L['S'],rect(236,C+o+g,364,C+104),rect(236,-104,364,-o-g)])
    def over(p,x0,x1,y,k,*c): return Z([cut(p,rect(-99,y-g,1999,y+k+g)),R(x0,y,x1,y+k,*c,r=k/2)])      # 가로 금 하나를 위아래 틈과 함께
    L['₩']=over(L['W'],-34,982,284,96); L['¥']=over(L['Y'],54,594,158,96); L['€']=over(L['C'],-64,452,m-50,100,'tr','br')
    L['£']=over(Z([R(118,0,118+S,C+o,'tl'),R(118+S+g,C+o-t,560,C+o,'br'),R(118+S+g,0,576,t,'tr'),R(0,0,118-g,t,'tl')]),0,510,348,100,'tr','br')
    L['§']=Z([rect(0,420,130,740,(130,0,0,0)),R(155,650,430,740,'br'),sl(cut(R(0,60,440,560,'tr','bl',r=90),rect(130,150,310,470)),220),rect(310,-120,440,200,(0,0,130,0)),R(10,-120,285,-30,'tl')])
    def cee(w,q,S,t): p=ring(0,0,w,q,S,t); return Z([left(p,w/2),R(w/2+h,q-t,w-14,q,'br'),R(w/2+h,0,w-8,t,'tr')])
    rim=lambda q,k=80:sl(cut(dot(q/2,q/2,q/2),dot(q/2,q/2,q/2-k)),q/2); L['©']=mv(Z([rim(760),mv(cee(360,390,112,88),196,185)]),0,m-380)
    p=Z([rect(0,0,108,390),cut(R(108+g,150,350,390,'tr','br',r=120),rect(100,228,250,314)),shape(('M',(108+g,170)),('L',(250,170)),*bow((250,170),(372,36),22),('L',(372,0)),('L',(214,0)),*cc(108+g,0,81,0,90))]); L['®']=mv(Z([rim(760),mv(p,212,185)]),0,m-380); p=Z([rect(0,0,108,390),cut(R(108+g,138,356,390,'tr','br',r=126),rect(100,220,254,310))]); L['℗']=mv(Z([rim(760),mv(p,208,185)]),0,m-380)
    L['™']=mv(Z([rect(108,0,204,330),R(0,250,108-g,330,'bl'),R(204+g,250,312,330,'br'),mv(em(400,88,330,52,186),350)]),0,C-330)
    L['°']=mv(sl(ring(0,0,272,272,88,80),136),0,C-272); L['。']=mv(sl(ring(0,0,236,236,74,68),118),0,-60); L['、']=R(0,-90,196,106,'tr','bl')
    # @: 낱글자 a를 그대로 줄여 앉힌다. 꼬리는 둥글게 휘어 테두리로 올라간다(모나게 꺾으면 L로 보인다)
    k,w=94,900; y=m-w/2-60; a,b=y+w/2-186,y+w/2+206; p=mv(rim(w,k),0,y); q=84; x=446
    L['@']=Z([cut(p,rect(w/2+h,a-60,1000,y+w/2),rect(712,-400,1000,y+w/2)),R(x-176,b-q,x,b,'bl'),cut(R(x-226,a,x,a+244,'tl','bl',r=122),rect(x-122,a+q,x+9,a+244-q)),R(x+g,a+150,x+g+112,b,'tr'),cut(rect(x+g,a,w,y+w/2+3,(0,0,186,150)),rect(x+g+112,a+q,w-k,y+w,(0,0,102,66)))])
    # ── 도형과 화살표
    w=780; L['●']=sl(dot(w/2,M_,w/2),w/2); L['○']=sl(cut(dot(w/2,M_,w/2),dot(w/2,M_,w/2-118)),w/2)
    w=740; y=M_-w/2; L['■']=sl(rect(0,y,w,y+w),w/2); L['□']=sl(cut(rect(0,y,w,y+w),rect(118,y+118,w-118,y+w-118,(60,)*4)),w/2)
    w=860; q=745; p=poly((0,0),(w,0),(w/2,q)); e=118; i=e*3**.5; p2=cut(p,poly((i,e),(w-i,e),(w/2,q-2*e))); y=M_-q/2; L['▲']=mv(sl(p,w/2),0,y); L['△']=mv(sl(p2,w/2),0,y); L['▼']=mv(sl(fy(p,q),w/2),0,y); L['▽']=mv(sl(fy(p2,q),w/2),0,y)
    w=820; e=w/2; d=lambda r:poly((e,M_-r),(e+r,M_),(e,M_+r),(e-r,M_)); L['◆']=sl(d(e),e); L['◇']=sl(cut(d(e),d(e-160)),e)
    star=lambda r,k=.44:poly(*[(450+(r if i%2==0 else r*k)*math.cos(math.radians(90+36*i)),M_-26+(r if i%2==0 else r*k)*math.sin(math.radians(90+36*i))) for i in range(10)]); L['★']=sl(star(470),450); L['☆']=sl(cut(star(470),star(250)),450)
    r=208; tip=(390,0); cx,cy=r,q-r-40; dd=math.dist(tip,(cx,cy)); a0=math.atan2(tip[1]-cy,tip[0]-cx)-math.acos(r/dd); tp=(cx+r*math.cos(a0),cy+r*math.sin(a0)); p=Z([dot(cx,cy,r),poly(tip,(390,cy+90),(cx,cy),tp)]); L['♥']=mv(sl(Z([p,fx(p,780)]),390),0,M_-352)
    p=tower(0,0,560,410,16,54,.7).transform(0,-1,1,0,0,560); y=M_-280; ar=Z([mv(p,420+g,y),rect(0,M_-66,420,M_+66)]); L['→']=ar; L['←']=fx(ar,855); up=ar.transform(0,1,-1,0,M_+280,0); L['↑']=mv(up,0,M_-427); L['↓']=mv(fy(up,855),0,M_-427)
    b_=lambda f:poly(*[(390+x*f,M_+y) for x,y in((-330,-268),(-268,-330),(330,268),(268,330))]); L['※']=Z([b_(1),b_(-1)]+[dot(390+x,M_+y,66) for x,y in((0,262),(0,-262),(262,0),(-262,0))])
    # ── 낫표와 꺾쇠표. 글자 높이에 맞춘다
    p=Z([rect(0,T_-520,120,T_),R(120+g,T_-116,360,T_,'br')]); L['「']=p; L['」']=half(p,360,T_+B_); p=Z([rect(0,T_-520,70,T_),rect(70+g,T_-520,70+g+70,T_-70-g),R(70+g,T_-70,400,T_,'br'),R(140+2*g,T_-140-g,360,T_-70-g,'br')]); L['『']=p; L['』']=half(p,400,T_+B_)
    k=lambda w,a:shape(('M',(0,M_)),('L',(w-a,T_)),('L',(w,T_)),('L',(a+18,M_)),('L',(w,B_)),('L',(w-a,B_))); L['〈']=k(330,128); L['〉']=fx(L['〈'],330); p=k(300,104); L['《']=Z([p,mv(p,104+18+g+8)]); L['》']=fx(L['《'],455)
    L['【']=shape(('M',(0,T_)),('L',(330,T_)),*crv((330,T_),(330,B_),176),('L',(0,B_))); L['】']=fx(L['【'],330)
    L['〔']=shape(('M',(0,T_-200)),('L',(164,T_)),('L',(300,T_)),('L',(122,T_-216)),('L',(122,B_+216)),('L',(300,B_)),('L',(164,B_)),('L',(0,B_+200))); L['〕']=fx(L['〔'],300)
    return L
def seat(c):
    """바닥 0에서 그린 글자를 얼마나 옮길지. 한글 키로 앉힌 것(괄호, 빗금, 낫표, 화살표, 동그라미 글자, 그림 글자)은 그대로 두고 나머지는 모두 함께 내린다. 전각 글자는 반각 짝을 따른다"""
    o=ord(c); o-=0xFEE0 if 0xFF01<=o<=0xFF5E else 0; c=chr(o)
    if c in '“”‘’"\'': return 38      # 따옴표의 윗선은 한글의 윗선(808)
    if c in '〜⋯': return -13      # 한글 사이에 놓이니 한글의 허리에
    return -DROP if c in '◦▪▫' else 0 if c in '()[]{}|¦/\\∥※⊙｢｣' or 0x2190<=o<0x2200 or 0x2460<=o<0x2800 or 0x3000<=o<0x3371 else -DROP
ROOM={**dict.fromkeys('⁰¹²³⁴⁵⁶⁷⁸⁹ⁿªº',(30,18)),**dict.fromkeys('₀₁₂₃₄₅₆₇₈₉',(28,24)),**dict.fromkeys('°™®©‰',(34,30)),**dict.fromkeys('×÷−±≠≈≒≡≤≥',(44,44))}      # 커닝이 닿지 않는 글자의 옆 여백(적어도 이만큼). 이것이 없으면 x²의 사이가 글자 속의 틈(25)보다 좁아져 한 글자로 붙어 보인다
def latin(H):
    """로마자와 숫자와 부호. 바닥 0에서 다 그리고, 공통 도구가 이 글자들에서 끌어다 짓는 것(악센트, 첨자, 분수, 단위, 셈과 돈 부호)까지 바닥 0에서 지은 뒤에 한꺼번에 내린다. 너비와 옆 여백은 내리기 전의 값 그대로다"""
    import make,채움; from types import SimpleNamespace as NS
    m,low=NS(**{**globals(),'CAP':CH,'XH':LH}),NS(**globals()); G={c:make.glyph(c,v,m) for c,v in roman(H).items()}; o={}
    for c,v in 채움.fill({c:v for c,v in G.items() if v[0] is not None},H.__class__(),m,6).items(): G.setdefault(c,v)
    for c,(p,w) in G.items():
        if p is None: o[c]=(None,w,0); continue
        b=p.bounds; x,y=ROOM.get(c,(0,0)); x=max(0,x-b[0]); w+=x+max(0,y-w+b[2]); p=p.transform(1,0,0,1,x,seat(c)); b=p.bounds; l,r=make.space(c,p,low); o[c]=(p,b[0]-l,w-b[2]-r)
    return o
def accent(H):
    """악센트도 덩이 하나로 그린다. 낱글자 부호를 줄여 쓰면 획이 실처럼 가늘어진다"""
    w=236; hat=H.cut(shape(('M',(w/2-36,102)),('L',(w/2+36,102)),*bow((w/2+36,102),(w,24),20),('L',(w,0)),('L',(0,0)),('L',(0,24)),*bow((0,24),(w/2-36,102),20)),rect(w/2-34,-9,w/2+34,38,(34,34,0,0)))
    return {'ˆ':hat,'ˇ':orient(hat.transform(1,0,0,-1,0,102)),'˜':H.union([rect(0,22,128,100,(62,62,0,0)),rect(120,0,248,78,(0,0,62,62))]),'˘':H.cut(rect(0,0,224,102,(0,0,100,100)),rect(68,52,156,111,(0,0,44,44))),'¯':rect(0,0,236,62,(62,62,0,0))}
def signs(H):
    """그림 글자. 한글과 같은 조각(막대, 사분원, 반원, 큰 원호)을 같은 틈으로 끊어 한글 칸 하나에 앉힌다"""
    g=H.br; h=g/2; cut,Z=H.cut,H.union; c=H.ADV/2; a,b=-60,764; L={}
    def R(x0,y0,x1,y1,*k,r=None): e=min(x1-x0,y1-y0) if r is None else r; return rect(x0,y0,x1,y1,tuple(e if q in k else 0 for q in('tl','tr','br','bl')))
    sl=lambda p,x=c:cut(p,rect(x-h,-400,x+h,1200))
    def tick(x,y,k,t,p=7):
        """왼팔을 짧게 자른 V. x: 틈의 자리, t: 팔 끝의 너비"""
        f,q=t*.62,t*.8; u,v,w,z=x+h+300*k,y+760*k,x-h-125*k,y+400*k
        return Z([shape(('M',(x+h,y)),('L',(x+h,y+q)),('L',(u,v)),('L',(u+t,v)),*bow((u+t,v),(x+h+f,y),p),('L',(x+h,y))),shape(('M',(x-h,y)),('L',(x-h-f,y)),*bow((x-h-f,y),(w-t,z),p),('L',(w,z)),('L',(x-h,y+q)),('L',(x-h,y)))])
    L['✓']=tick(397,-28,1,164); L['✔']=tick(399,-21,.98,222); L['☑']=Z([sl(cut(rect(c-385,-33,c+385,737),rect(c-285,67,c+285,637,(50,)*4))),tick(c-49,142,.56,104)])
    # 음표: 알약 머리를 틈이 가르고 오른 토막에서 기둥이 선다. 꼬리는 ㅏ의 팔
    def note(x,w,s,q=250): return [R(x,a,x+w,a+q,'tl','bl',r=q/2),rect(x+w+g,a,x+w+g+s,b,(0,0,min(s,q/2),0))]
    L['♩']=Z(note(300,220,125)); L['♪']=Z(note(170,220,125)+[R(565,b-300,805,b,'tr',r=240)]); x,y,w,s=112,542,185,105; q=x+w+2*g+s; L['♬']=Z(note(x,w,s,215)+note(y,w,s,215)+[rect(q,b-105,y+w+g+3,b),rect(q,b-252,y+w+g+3,b-157)]); L['♫']=Z(note(x,w,s,215)+note(y,w,s,215)+[rect(q,b-105,y+w+g+3,b)])
    def leaf(x,y1,w,r,y0): z=[q[::-1][1:] for q in arc(x+w-r,y1-r,r,r,0,90)[::-1]]; return shape(('M',(x,y0)),('L',(x,y1)),('L',(x+w-r,y1)),*[('C',)+q for q in z],('L',(x,y0)))
    x=408; L['♭']=Z([rect(273,a,383,b),cut(leaf(x,420,290,215,a),leaf(x-9,310,187,103,a+172))])
    # 전화기: 수화기는 귀가 둥근 덮개, 몸통은 ㅅ의 종
    p=cut(R(60,545,910,790,'tl','tr',r=165),rect(275,500,695,650,(60,60,0,0))); q=tower(c-375,-90,c+375,625,150,150,.8); L['☎']=sl(Z([p,cut(q,ell(c,205,150,150)),ell(c,205,66,66)])); L['☏']=sl(Z([p,cut(q,tower(c-283,2,c+283,533,66,26,.8)),ell(c,190,105,105)]))
    def steam(x,y0,y1,t=92,e=32): x-=t/2; m=(y0+y1)/2; return shape(('M',(x,y0)),*crv((x,y0),(x,m),e),*crv((x,m),(x,y1),-e),('L',(x+t,y1)),*crv((x+t,y1),(x+t,m),e),*crv((x+t,m),(x+t,y0),-e),('L',(x,y0)))      # 맞물린 두 원호
    L['♨']=Z([sl(cut(rect(75,-100,895,300,(0,0,400,400)),rect(203,28,767,310,(0,0,272,272)))),steam(c-178,262,722),steam(c,150,800),steam(c+178,262,722)])
    x,w,y,z=60,910,20,684; L['✉']=Z([poly((x,z),(w,z),(c,300)),poly((x,z-50),(c,250),(w,z-50),(w,y),(x,y))])      # 덮개와 몸을 가르는 금 하나
    # 두 갈래 화살표, 카드 무늬, ♂: 원과 접선만으로 그리고 이음마다 같은 틈
    def dart(m): p=tower(0,0,440,300,14,44,.7).transform(0,-1,1,0,0,m+220); return Z([p.transform(1,0,0,1,625,0),p.transform(-1,0,0,1,345,0),rect(370,m-60,600,m+60)])
    L['↔']=dart(352); L['↕']=dart(c).transform(0,1,-1,0,2*c,352-c)
    def disc(x,y,r,k=0): p=ell(x,y,r,r); return cut(p,ell(x,y,r-k,r-k)) if k else p
    def pip(k=0,r=208,e=182,y=497):
        """♥과 같은 꼴: 원 둘에 꼭짓점 (0,y)에서 접선을 긋는다. k만큼 안으로 들인다"""
        f=math.atan2(y,e)+math.acos(r/math.hypot(e,y)); p=lambda q:(q*math.cos(f)-e,q*math.sin(f)); t=math.atan2(e-r*math.cos(f),y-r*math.sin(f)); r-=k; u=p(r); return Z([ell(-e,0,r,r),ell(e,0,r,r),poly((0,y-k/math.sin(t)),u,(-e,0),(0,-24),(e,0),(-u[0],u[1]))])
    foot=[rect(c-50,a,c+50,200),tower(c-170,a,c+170,200,50,40)]; L['♡']=sl(cut(pip(),pip(66)).transform(1,0,0,-1,c,497))
    for q,z,k in(('♣','♠',0),('♧','♤',66)):
        L[q]=Z([sl(Z([disc(c,589,175,k),*foot[1:],rect(c-50,a,c+50,434)])),disc(c-250,309,175,k),disc(c+250,309,175,k)]); w=pip(); w=cut(w,pip(k)) if k else w
        L[z]=sl(Z([w.transform(1,0,0,1,c,267),*foot]))
    L['♂']=Z([sl(disc(286,160,250,76),286),cut(poly((286-42,160+42),(286+42,160-42),(934,808-84),(934-84,808)),ell(286,160,250+g,250+g),rect(789,-99,1200,1200),rect(-99,663,1200,1200)),rect(554,688,789,808),rect(814,428,934,808)])
    k=110; p=Z([rect(45,20,150,560),rect(175,20,400,560,(120,0,0,0)),rect(397,425,925,560,(0,67,67,0)),R(290,585,470,715,'tr')]+[R(425,400-k-i*(k+g),z,400-i*(k+g),'tr','br',r=k/2) for i,z in enumerate((720,690,650))]); L['☞']=p; L['☜']=p.transform(-1,0,0,1,H.ADV,0)
    return L
def old(H):
    """옛 낱자. 지금 낱자와 같은 조각을 같은 틈으로 짠다(다 그린 낱자를 눌러 좁히면 ㅇ이 납작해지고 틈과 획이 가늘어진다)"""
    from 채움 import slab
    g=H.br; h=g/2; cut,Z=H.cut,H.union; cx,cy=H.X0+H.W/2,H.Y0+H.H/2; L={}
    def box(k,q): w,t=H.W*k,H.H*q; return cx-w/2,cy-t/2,cx+w/2,cy+t/2
    def tri(b,k,e,two=0):
        """ㅿ: ㅅ의 몸을 바닥까지 막고 속은 자로 세모를 판다. k: 바닥의 두께, e: 옆벽의 가로 너비. 나란할 때(two)는 바닥만 한 번 끊는다"""
        x0,y0,x1,y1=b; c=(x0+x1)/2; p=tower(x0,y0,x1,y1,min((x1-x0)*.18,H.tv*.62),H.toe,H.kap); m=slab(p,y0+k)[-1][1]-c-e; t=y0+(y1-y0)*(.757 if not two else .7); return [cut(p,poly((c-m,y0+k),(c+m,y0+k),(c+h,t),(c-h,t)),rect(c-h,y0-9,c+h,y0+k+9 if two else y1+9))]
    def yes(b,tv,th,two=0):
        """ㆁ: ㅇ 위에 꼭지. 가운데 틈이 꼭지까지 곧게 지나간다"""
        x0,y0,x1,y1=b; c=(x0+x1)/2; t=y1-(y1-y0)*.16; a,q,_,m=H.hol((x0,y0,x1,t),tv,th); r=min(x1-x0,t-y0)/2; k=(x1-x0)*.16; p=Z([rect(x0,y0,x1,t,(r,)*4),rect(c-k,t-60,c+k,y1)]); return [cut(p,rect(c-a/2,m-q/2,c+a/2,m+q/2),rect(c-h,y0-9,c+h,m if two else y1+9))]
    def hh(b,tv,th,two=0): x0,y0,x1,y1=b; t=y1-th*.92; r=th*.92; return [H.cen(rect(x0,t,x1,y1,(r,r,0,0)),(x0+x1)/2,t,y1,'A2' if two else 'A')]+H.jo((x0+(x1-x0)*.02,y0,x1-(x1-x0)*.02,t-g),tv,th*.92,'A2' if two else 'A')
    L['ㅿ']=tri(box(.84,.8),124,122); L['ㆁ']=yes(box(.84,.9),190,150); L['ㆆ']=hh(box(.84,.9),165,150)
    x0,y0,x1,y1=box(.84,.96); m=y0+(y1-y0)*.455      # 위에 ㅁㅂㅃㅍ, 아래에 ㅇ
    for c,j in zip('ㅱㅸㅹㆄ','ㅁㅂㅃㅍ'): L[c]=H.jamo(j,(x0,m+g,x1,y1),150 if j!='ㅃ' else 100,122,'A')+H.jo((x0+(x1-x0)*.04,y0,x1-(x1-x0)*.04,m),150,118,'A')
    f={'ㅿ':lambda b,tv,th:tri(b,th*.78,tv*.62,1),'ㆁ':lambda b,tv,th:yes(b,tv,th*.92,1),'ㆆ':lambda b,tv,th:hh(b,tv,th,1)}
    for c,t in {'ㅨ':'ㄴㅿ','ㅬ':'ㄹㅿ','ㅭ':'ㄹㆆ','ㅰ':'ㅁㅿ','ㆂ':'ㆁㅅ','ㆃ':'ㆁㅿ','ㅩ':'ㄹㄱㅅ','ㅫ':'ㄹㅂㅅ','ㅴ':'ㅂㅅㄱ','ㅵ':'ㅂㅅㄷ'}.items():
        n=len(t); x0,y0,x1,y1=box(.98,.86 if 'ㆁ' in t or 'ㆆ' in t else .8); w=(x1-x0-(n-1)*g)/n; L[c]=[]
        for i,j in enumerate(t): b=(x0+i*(w+g),y0,x0+i*(w+g)+w,y1); tv=min(w*.36,150) if j in 'ㅁㅂㆁㆆ' else w*.4; L[c]+=f[j](b,tv,150) if j in f else H.jamo(j,b,tv,150 if n<3 else 140,'A2')
    o={c:Z(p) for c,p in L.items()}
    for c,v in {'ㆇ':'ㅛㅑ','ㆈ':'ㅛㅒ','ㆉ':'ㅛㅣ','ㆊ':'ㅠㅕ','ㆋ':'ㅠㅖ','ㆌ':'ㅠㅣ'}.items():      # ㅘ ㅝ와 같은 길로
        H.wf,H.nook=1,0; q=H.plan('ㅇ',v,''); C=(q['cx0'],q['c0'],q['cx1'],q['c1'])
        if v[1] in 'ㅕㅖ': u=2*max(0,q['b1']+g-min(y-t/2 for y,t in H.arms(q,C,H.Y0,H.Y0+H.H))); C=(C[0],C[1]+u,C[2],C[3]+u)      # 아래 곁줄기가 ㅠ의 날개에 닿지 않게 올린다
        p=Z(H.beam(q,C)+H.stem(q,C)); b=p.bounds; o[c]=p.transform(1,0,0,1,cx-(b[0]+b[2])/2,0)
    return o
def units(H):
    """㎞ ㎡ ㎏처럼 한 칸에 모아 쓴 로마자. 글자를 좁히면 틈도 획도 함께 좁아지므로, 틈을 그만큼 넓혀 짠 뒤에 좁히고 살찌워 틈을 어디서나 25로 남긴다"""
    from 채움 import UNIT,thick
    F={}; W=H.ADV*.95; o={}
    def face(c,k,e):
        q=round((H.br+2*e)/max(.48,k)/2)*2
        if q not in F: h=H.__class__(); h.br=q; F[q]=roman(h)
        p=F[q].get(c); return p[0] if isinstance(p,tuple) else p
    for a,t in {**UNIT,'℡':'TEL'}.items():
        t=t.replace('μ','µ'); up={'²':'2','³':'3'}
        if any(up.get(c,c) not in 'µΩ/.' and not up.get(c,c).isascii() for c in t): continue
        k=.78
        for _ in range(40):
            y=min(.8,k*1.62); x=0; r=[]; e=max(0,min(8,(.66-k)*36)); gap=max(26,SB*k*.8)+2*e
            for c in t:
                z=.62 if c in up else 1; kx=k*(z+.1 if z<1 else 1); p=face(up.get(c,c),kx,e); b=p.bounds; p=p.transform(kx,0,0,y*z,x-b[0]*kx,CH*y*(1-z)+(20 if z<1 else 0)); r.append(p); x+=(b[2]-b[0])*kx+gap
            if x-gap+2*e<=W: break
            k*=.97
        p=thick(H.union(r),e); b=p.bounds; o[a]=p.transform(1,0,0,1,H.ADV/2-(b[0]+b[2])/2,0)
    return o
def extra(H):
    """동그라미 속 작은 글자. 키가 큰 글자를 그대로 줄이면 획이 가늘어지므로, 위아래로 나온 획을 짧게 다시 짜서 ⓐ와 같은 굵기로 앉힌다"""
    L=roman(H,510,695,-165); mid=lambda p,k:(lambda b:p.transform(k,0,0,k,H.ADV/2-(b[0]+b[2])/2*k,350-(b[1]+b[3])/2*k))(p.bounds); r=L['○']; b=r.bounds; r=mid(r,H.ADV*.9/(b[2]-b[0]))
    def num(t,k,x=0):
        o=[]
        for c in t: p=L[c][0] if isinstance(L[c],tuple) else L[c]; b=p.bounds; o.append(p.transform(1,0,0,1,x-b[0],0)); x+=b[2]-b[0]+38
        return mid(H.union(o),k)
    disc=H.union([r,ell(H.ADV/2,350,333,333)])      # ⓿과 ❶의 바탕. 고리의 틈은 두 새김눈으로 남고, 파낸 숫자의 틈이 다리가 된다. 숫자의 키는 공통 도구가 그리는 ①(372)과 ⑩(312)에 맞춘다
    return {**signs(H),**units(H),**old(H),'⊙':H.union([mid(L['○'],1),H.cut(ell(H.ADV/2,350,112,112),rect(H.ADV/2-H.br/2,0,H.ADV/2+H.br/2,700))]),**{chr(0x2775+i) if i else '⓿':H.cut(disc,num(str(i),.478 if i<10 else .398)) for i in range(11)},**{chr(0x24D0+ord(c)-97):H.union([r,mid(L[c][0] if isinstance(L[c],tuple) else L[c],.55)]) for c in 'abcdefghijklmnopqrstuvwxyz'}}
if __name__=='__main__':
    H=Stencil(); proof(H,[(330,'스텐실 구멍판'),(330,'컴퍼스와 자 옷'),(330,'뺑 흙 쐐 를'),(120,'다람쥐 헌 쳇바퀴에 타고파 흙값'),(56,'나는 오늘도 새로운 글꼴을 만들었다 활자의 회색조가 고르지')],TMP+'/f6.png')
