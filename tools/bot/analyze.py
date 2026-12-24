import json,sys,collections
d=json.load(open(sys.argv[1]+'/log.json'));L=d['log']
print('errors',len(d['errs']),'drawerr',sum(1 for x in L if x['t']=='drawerr'))
EN=['オルドビス','デボン','ペルム','三畳','白亜']
reach=collections.Counter();surv=collections.Counter();ext=collections.Counter()
deaths=collections.defaultdict(collections.Counter);hurts=collections.defaultdict(collections.Counter)
grow=collections.defaultdict(list);evloss=collections.defaultdict(list);rescue=collections.Counter()
erastart={};evstart=None;runs=0;wins=0
forms=collections.defaultdict(collections.Counter)
for x in L:
  if x['mode']!='main':continue
  e=x['era'];t=x['t']
  if t=='era':reach[e]+=1;erastart=x['sim'];loss0=0
  if t=='event':grow[e].append(x['sim']-erastart);forms[e][x['form']]+=1
  if t=='die':deaths[e][('大絶滅中' if x['st']=='event' else '成長中')+':'+x['cause']]+=1
  if t=='die' and x['stock']==0:rescue[e]+=1
  if t=='hurt':hurts[e][x['cause']+('/'+x['by'] if x['by'] else '')]+=1
  if t=='survive':surv[e]+=1;evloss[e].append(x['loss'])
  if t=='extinct':ext[e]+=1
total=sum(ext.values())+surv[4]
print('系統',total,'5回クリア',surv[4])
print('時代 | 来た | 抜けた | 絶滅 | 成長(秒,中央値) | 時代内で死んだ数(平均) | 卵の保護を使った')
import statistics as S
for e in range(5):
  g=sorted(grow[e]);print(f"{EN[e]} | {reach[e]} | {surv[e]} | {ext[e]} | {S.median(g) if g else '-':.0f} | {S.mean(evloss[e]) if evloss[e] else 0:.2f} | {rescue[e]}")
for e in range(5):
  print('---',EN[e],'死因',dict(deaths[e].most_common(6)))
  print('    当たった',dict(hurts[e].most_common(6)))
  print('    大絶滅に入った姿',dict(forms[e]))
