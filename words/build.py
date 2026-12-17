import json,re,sys
seen=set();data={}
for L in ['A1','A2','B1','B2','C1','C2']:
    topics=[];cur=None
    for line in open(f'{L}.txt',encoding='utf8'):
        line=line.strip()
        if not line: continue
        if line.startswith('#'): cur=[line[1:].strip(),[]];topics.append(cur);continue
        en,uk=[x.strip() for x in line.split('|')]
        if en.lower() in seen: continue
        seen.add(en.lower());cur[1].append([en,uk])
    data[L]=[t for t in topics if t[1]]
    print(L,sum(len(t[1]) for t in data[L]),'слів,',len(data[L]),'тем')
js='const DATA='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';'
p='../index.html';h=open(p,encoding='utf8').read()
h=re.sub(r'/\*WORDS\*/.*?/\*END\*/',lambda m:'/*WORDS*/'+js+'/*END*/',h,flags=re.S)
open(p,'w',encoding='utf8').write(h)
g=json.load(open('grammar.json',encoding='utf8'))
h=open(p,encoding='utf8').read()
h=re.sub(r'/\*GRAMMAR\*/.*?/\*GEND\*/',lambda m:'/*GRAMMAR*/const TENSES='+json.dumps(g,ensure_ascii=False,separators=(',',':'))+';/*GEND*/',h,flags=re.S)
open(p,'w',encoding='utf8').write(h);print('граматика:',len(g),'часів')
