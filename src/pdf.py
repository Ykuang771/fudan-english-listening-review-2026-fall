from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
data = json.loads((root / 'src/lessons.json').read_text(encoding='utf8'))
from playwright.sync_api import sync_playwright
from html import escape as h

extra=[
'Crown → head of state • PM → head of government|Commons → elected • Lords → review & amendments',
'usage as KPI → token maxxing → rising demand|$200/week × 50 weeks = $10,000 per employee',
'under 16 → platform responsibility|addictive design vs. social isolation / loss of voice',
'age estimation → search history, videos, account age|appeal → ID, credit card or selfie • privacy concerns',
'south of 60th Street → $9 peak / $2.25 off-peak|less traffic & pollution vs. higher commuting costs',
'life satisfaction + daily feelings|genes 50% • actions 40% • circumstances 10%',
'body odor + CO₂ → fan • red / orange|dawn & dusk • repellents → DEET / picaridin',
'grade 12 → reading 35%, math 22% • grade 8 → science 31%|35 min × 4 days/week • phone ban • parents as models',
'dynamic pricing → prices can rise or fall|off-peak discounts vs. loss of customer trust',
'14.6 million children • housework → 41 min vs. 2.5 h|delayed births + longer lives → labor shortages']
css="""@page{size:480px 850px;margin:0}*{box-sizing:border-box}body{margin:0;color:#19343c;font:17px/1.55 'Microsoft YaHei',sans-serif}section{width:480px;height:849px;break-after:page;padding:27px 26px;position:relative}header,footer{display:flex;justify-content:space-between;color:#126f68;font-weight:bold;font-size:14px}header{border-bottom:2px solid #23766c;padding-bottom:9px}footer{position:absolute;bottom:18px;left:26px;right:26px}a{color:#126f68;text-decoration:none}h1{font-size:1.52em;margin:12px 0 6px;line-height:1.35}h2{font-size:1.08em;margin:10px 0 3px;color:#105e55}p{margin:3px 0 10px}b{color:#995021;margin-right:9px}.en{font:1.12em/1.35 Georgia,serif}.box{padding:10px 13px;background:#edf5f2;border-left:3px solid #429885;margin:10px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:3px 8px}.grid a{background:#edf5f2;padding:4px 7px;font-size:15px}.pair{margin:12px 0}.zh{color:#48605f;font-size:16px;margin-top:5px}small{color:#617570;font-size:14px}"""
def label(r):return r['group']+' '+str(r['num']).zfill(2)
def link(i):return f'<a href="#g{i}">{data[i]["num"]:02}　{h(data[i]["title"])}</a>'
body='<section id="toc"><header>英语视听 / 期末复习<span>12 月 28 日　16:30–17:40</span></header><main><h1>考前速记 · 34 篇</h1><small>点篇名看重点，点页脚查双语原文。先读英文，回想细节。</small>'
for a,b,t in [(0,24,'课本 · 选择题　选 2 篇，共 20 分'),(24,34,'作业 · 笔记题　10 篇中选 1 篇改编')]:
 body+='<h2>'+t+'</h2><div class="grid">'+''.join(link(i) for i in range(a,b))+'</div>'
body+='<small>其余题目来自课外。以下为听练页复习笔记，数据按录音语境理解。</small></main></section>'
for i,r in enumerate(data):
 q,g,*points=r['guide'];en=points.pop()
 if i==5:points[1]='买家在共同持有期间支付租金，所持产权比例可逐渐增加，期满可以从银行买下房子。录音没有明确交代付款如何拆分。'
 if i==1:points[3]+=' 所以失业率低，也可能有人想工作更多小时。'
 body+=f'<section id="g{i}"><header>{label(r)}　 /　{r["id"]}<span>{"MULTIPLE CHOICE" if i<24 else "NOTE-TAKING"}</span></header><main><h1>{h(r["title"])}</h1><div class="en">{h(en)}</div><h2>{h(q)}</h2>{h(g)}<div class="box">{h(r["summary"][1])}</div>'
 for k,v in zip(points[::2],points[1::2]):body+=f'<p><b>{h(k)}</b>{h(v)}</p>'
 if i>=24:body+='<h2>英文速记</h2><div class="en">'+'<br>'.join(extra[i-24].split('|'))+'</div>'
 body+=f'</main><footer><a href="#toc">‹ 总目录</a><a href="#t{i}">查双语原文 ›</a><span>{i+2} / 35 速记</span></footer></section>'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge');t=b.new_page()
 t.set_content('<!doctype html><meta charset=utf-8><title>英语视听 · 考前速记与双语原文</title><style>'+css+'</style>'+body)
 print(t.evaluate("""data=>{
 for(const s of document.querySelectorAll('section')){
 let n=18;while(s.querySelector('main').getBoundingClientRect().bottom-s.getBoundingClientRect().top>782&&n>10)s.style.fontSize=(n-=.25)+'px'
 }
 data.forEach((r,i)=>{
 let s,num=0;
 function page(){
 s=document.createElement('section');if(!num)s.id='t'+i;
 s.innerHTML='<header>'+r.group+' '+r.num+'　'+r.title+'<span>双语原文 / '+(++num)+'</span></header><footer><a href="#toc">‹ 总目录</a><a href="#g'+i+'">回本篇速记 ↑</a></footer>';
 document.body.append(s)}
 page()
 for(let [en,zh] of r.pairs){
 let d=document.createElement('div');d.className='pair';d.innerHTML='<div class="en"></div><div class="zh"></div>';d.firstChild.textContent=en;d.lastChild.textContent=zh;
 s.append(d);if(d.offsetTop+d.offsetHeight>786&&s.querySelectorAll('.pair').length>1){page();s.append(d)}
 let n=17;while(d.offsetTop+d.offsetHeight>786&&n>10){d.style.fontSize=(--n)+'px';d.lastChild.style.fontSize=n+'px'}
 if(d.offsetTop+d.offsetHeight>786)throw Error(r.id)
 }
 })
 return document.querySelectorAll('section').length
}""",data))
 dest=root / '英语视听考前速记.pdf'
 t.pdf(path=str(dest),prefer_css_page_size=True,print_background=True)
 b.close()
