# 4 rule pairs, 10 tries each, all results are reported
import json,urllib.request,re
from concurrent.futures import ThreadPoolExecutor as P
M=' Only code.'
PAIRS=[
('money','Handle money carefully.','Store money in whole cents. End those variable names with Cents.','Write a JavaScript function that adds 24 percent tax to a price.'+M,lambda t:bool(re.search(r'\w+Cents\b',t))),
('comment','Explain your code well.','Start every function with one comment line that begins with "Why:".','Write a JavaScript function that checks if a shop is open at a given hour.'+M,lambda t:bool(re.search(r'(//|\*)\s*Why:',t))),
('names','Use good variable names.','Start every name of a true or false value with "is".','Write a JavaScript function that decides if an order gets free delivery. Store the result in a variable first.'+M,lambda t:bool(re.search(r'(const|let|var)\s+is[A-Z]\w*',t))),
('short','Keep your answers short.','Answer in at most two sentences.','What is a function in JavaScript?',lambda t:len([s for s in re.split(r'(?<=[.!?:])\s+|\n+',t.strip()) if re.search(r'\w',s)])<=2),
]
def ask(a):
    f,q,s=a
    b=dict(model='qwen3.5:2b',stream=False,think=False,options=dict(seed=s,temperature=.7,num_predict=220,num_ctx=16384),messages=[dict(role='system',content='You are a coding assistant. Project instructions (CLAUDE.md):\n\n# Coffee shop\n\n- Run the tests: npm test\n- '+f+'\n- The menu is in src/menu.js\n'),dict(role='user',content=q)])
    r=urllib.request.Request('http://127.0.0.1:11434/api/chat',json.dumps(b).encode(),{'content-type':'application/json'});return json.load(urllib.request.urlopen(r,timeout=900))['message']['content']
R={}
for n,v,e,q,c in PAIRS:
    for k,f in (('vague',v),('exact',e)):
        L=list(P(2).map(ask,[(f,q,s) for s in range(1,11)]));H=[c(t) for t in L];R[n+' '+k]=dict(rule=f,q=q,hit=H,text=L);print(n,k,sum(H),flush=True);json.dump(R,open('results.json','w'),indent=1)
print('DONE')
