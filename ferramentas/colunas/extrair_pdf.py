import fitz,re,json,warnings
warnings.filterwarnings('ignore')
d=fitz.open('/mnt/user-data/uploads/pdf24_unido__1_.pdf')
LIXO=r'(Por\s+Dr\.?\s*Victor L\.\s*P\.\s*Andrade|O direito ao seu|\bserviço\b(?=\s*[A-ZÁÉÍÓÚÂÊÔÃÕÇ“"]{3}|\s*$))'
def maiusc(t):
    l=[c for c in t if c.isalpha()]; return l and sum(c.isupper() for c in l)/len(l)>0.85
def limpa_linhas(t):
    t=re.sub('\xad\\s*','',t)
    t=re.sub(r'(\w+)-\s*\n\s*(\w+)',junta,t)
    return ' '.join(t.split())
import collections
RAW=' '.join(re.sub('\xad\\s*','',p.get_text()) for p in d)
VOC=collections.Counter(re.findall(r'[\wÀ-ÿ]+(?:-[\wÀ-ÿ]+)*',RAW.lower()))
ENCL={'la','lo','las','los','se','me','te','lhe','lhes','nos','vos','o','a','os','as'}
def junta(m):
    a,b=m.group(1),m.group(2); j=(a+b).lower(); h=(a+'-'+b).lower()
    if b.lower() in ENCL and a[-1:] in 'áéêíóôrsz': return a+'-'+b
    if VOC[h]>0 and VOC[j]==0: return a+'-'+b
    if not b[:1].islower(): return a+'-'+b
    return a+b
OUT=[]
for n,p in enumerate(d,1):
    B=[b for b in p.get_text('blocks') if b[4].strip()]
    split=p.rect.height*0.54
    data=next((b[4] for b in B if b[1]<70 and 'FRANCA' in b[4]),'')
    outro=None
    for b in B:
        if re.search(r'Roberta Pedro|Advogada, especialista|Moisés Ribeiro',b[4]):
            outro=0 if (b[1]+b[3])/2<split else 1; break
    tit=[];txt=[]
    for b in B:
        x0,y0,x1,y1,t=b[:5]
        if outro is not None and (0 if (y0+y1)/2<split else 1)==outro: continue
        if re.search(r'FRANCA, \d|ANO [I12]|doutorando em Direito|PhD pela|é advogado|Joseense|^\s*\(@|SESH\.COMM \(@',t): continue
        t2=re.sub(LIXO,' ',t).strip()
        if not t2 or len(t2)<4: continue
        t2=re.sub(r'^serviço\s+','',t2)
        if maiusc(t2) and len(t2)>=5: tit.append((y0,x0,t2)); continue
        if x1-x0<120: continue
        txt.append((round(x0/25),y0,t2))
    txt.sort()
    paras=[]
    for _,_,t in txt:
        t=limpa_linhas(t)
        if paras and not re.search(r'[.!?…:”"»)]$',paras[-1]) and (t[:1].islower() or t[:1] in ',;'):
            paras[-1]=re.sub(r'-$','',paras[-1])+('' if paras[-1].endswith('-') else ' ')+t
        else: paras.append(t)
    OUT.append({'p':n,'data':' '.join(data.split()),'titulo':limpa_linhas(' '.join(t for *_,t in sorted(tit))),'paras':paras})
json.dump(OUT,open('/tmp/tec/bruto.json','w'),ensure_ascii=False,indent=1)
for o in OUT: print(o['p'],'|',o['titulo'][:80],'|',len(o['paras']),sum(len(x) for x in o['paras']),'|',(o['paras'][0][:50] if o['paras'] else ''))
