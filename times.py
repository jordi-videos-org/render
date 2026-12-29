import json
T=json.load(open('tl.json'))
t=[9.7,10.3,11.2,12.2,12.9,13.3]+[T['CART'][1][0]+x for x in(.4,2,4,5.7)]+[b['t']+.5 for b in T['BUY'][:3]]+[b['t']+1.5 for b in T['BUY']]+[l['t']+min(l['d']*.6,.9) for l in T['I'][::4]]+[T['X']['todo']+3,T['X']['fin']+2,T['X']['resto']+1.5]
print(*[round(x,2) for x in sorted(t)])
