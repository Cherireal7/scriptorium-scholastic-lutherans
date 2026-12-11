#!/usr/bin/env python3
"""Editor's pass: promote the Creed-article and sacrament titles to top-level sections (running heads, contents)."""
import re,sys
P={'02-P02':["Of the Three Creeds, the Apostles', the Nicene, and the Athanasian"],
'04-P04':["Now followeth the Doctrine of God the Father"],
'07-P07':["Of the Second Article of the Creeds"],
'10-P10':["Suffered under Pontius Pilate, was crucified, dead, and buried"],
'13-P13':["Of the Descent of Christ into Hell"],
'14-P14':["The Third Day He Rose Again from the Dead","He Ascended into Heaven","He Sitteth on the Right Hand of God the Father Almighty"],
'16-P16':["From thence he shall come to judge the quick and the dead"],
'19-P19':["The Third Article, of Sanctification"],
'20-P20':["I believe one holy, Catholic and Apostolic Church"],
'22-P22':["I believe the Communion of Saints","I believe the Remission of Sins","The Resurrection of the Flesh, and the Life Everlasting"],
'24-P24':["Of the Sacraments","Of Baptism"],
'25-P25':["Of the Sacrament of the Lord's Supper"],
'29-P29':["The Doctrine of Predestination"]}
for k in sys.argv[1:]:
    p=f'review/parts/{k}.md'; L=open(p).read().split('\n'); n=0
    for i,l in enumerate(L):
        if l.startswith('## ') and any(l.endswith('· '+t) for t in P[k]): L[i]=l[1:]; n+=1
    assert n==len(P[k]),(k,n)
    open(p,'w').write('\n'.join(L)); print(k,n)
