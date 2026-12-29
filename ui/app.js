(()=>{
'use strict';
const id=v=>document.getElementById(v),all=(s,root=document)=>Array.from(root.querySelectorAll(s));
const tabs=all('.pick'),panels=all('.panel'),query=id('q'),box=id('matches');
const byKey=k=>id('p-'+k),current=()=>byKey(tabs.find(t=>t.checked).value);
const chart=p=>id('full-'+p.id.slice(2));
const selected=p=>p.querySelector('.card.selected');
const marks=p=>all('.event',chart(p)).sort((a,b)=>Number(a.dataset.row)-Number(b.dataset.row)||Number(a.dataset.col)-Number(b.dataset.col));
const find=(p,ref)=>marks(p).find(a=>a.dataset.ref===ref);
const reviews=p=>marks(p).filter(a=>a.dataset.gap==='1');
const list=[], redirects=/* REDIRECTS */{};
const platformList=id('platform-list'),menu=id('all-platforms');
function setExpanded(open){
 platformList.classList.toggle('expanded',open);
 menu.setAttribute('aria-expanded',String(open));
 if(!open)revealTab(current().id.slice(2));
}
menu.addEventListener('click',()=>setExpanded(menu.getAttribute('aria-expanded')!=='true'));
platformList.addEventListener('click',e=>{
 if(e.target.closest('label')&&platformList.classList.contains('expanded'))setExpanded(false);
});
menu.parentElement.addEventListener('keydown',e=>{
 if(e.key==='Escape'){setExpanded(false);menu.focus()}
});
function revealTab(k){
 const tab=id('tab-'+k),bar=tab.parentElement;
 if(bar.scrollWidth<=bar.clientWidth)return;
 const item=tab.getBoundingClientRect(),bounds=bar.getBoundingClientRect();
 if(item.left<bounds.left||item.right>bounds.right)bar.scrollLeft+=item.left-bounds.left-(bar.clientWidth-item.width)/2;
}
function rowMetrics(sc){
 const count=Number(sc.dataset.rows);
 const height=sc.querySelector('.pin').getBoundingClientRect().height/count;
 const header=sc.querySelector('.dates').getBoundingClientRect().height;
 return {count,height,header};
}
function columnWidth(sc){
 const periods=Number(sc.querySelector('.present .event').dataset.col);
 return sc.querySelector('.history').getBoundingClientRect().width/periods;
}
function fitChart(p){
 const sc=chart(p),matrix=sc.querySelector('.matrix');
 const left=sc.scrollLeft;
 const atEnd=!sc.dataset.opened||id('next-'+p.id.slice(2)).disabled;
 // Fit whole release columns, including just the name and Current on phones.
 matrix.style.width='';
 const pin=sc.querySelector('.pin').getBoundingClientRect().width;
 const end=sc.querySelector('.present').getBoundingClientRect().width;
 const column=columnWidth(sc);
 const n=Math.floor((sc.clientWidth-pin-end)/column);
 const scale=sc.clientWidth/(pin+end+n*column);
 if(n>=0&&scale>1&&scale<1.35)matrix.style.width=matrix.getBoundingClientRect().width*scale+'px';

 // Leave the vertical paging controls visible and avoid cutting off the last row.
 const {height,header}=rowMetrics(sc);
 const room=Math.min(window.innerHeight*.64,window.innerHeight-(sc.getBoundingClientRect().top+window.scrollY)-64);
 const rows=Math.max(3,Math.floor((room-header)/height));
 sc.style.setProperty('--chart-height',Math.ceil(header+height*rows)+sc.offsetHeight-sc.clientHeight+'px');
 sc.scrollLeft=atEnd?sc.scrollWidth:left;
 sc.dataset.opened='1';
}
function showSize(p){
 const k=p.id.slice(2),sc=chart(p),overflow=sc.scrollWidth>sc.clientWidth+2;
 p.classList.toggle('overflow',overflow);
 id('arrows-'+k).hidden=!overflow;
 id('prev-'+k).disabled=sc.scrollLeft<=1;
 id('next-'+k).disabled=sc.scrollLeft>=sc.scrollWidth-sc.clientWidth-1;
 const more=id('more-'+k),range=id('range-'+k);
 const vertical=sc.scrollHeight>sc.clientHeight+1;
 const below=sc.scrollTop<sc.scrollHeight-sc.clientHeight-1;
 p.classList.toggle('has-below',vertical&&below);
 more.hidden=range.hidden=!vertical;
 if(!vertical)return;
 const {count,height,header}=rowMetrics(sc);
 const first=Math.max(1,Math.round(sc.scrollTop/height)+1);
 const last=Math.min(count,Math.round((sc.scrollTop+sc.clientHeight-header)/height));
 const label='Controls '+first+'–'+last+' of '+count;
 if(range.textContent!==label)range.textContent=label;
 const action=below?'More controls ↓':'Back to top ↑';
 if(more.textContent!==action)more.textContent=action;
}
function bringIntoView(p,a){
 const sc=chart(p),rect=sc.getBoundingClientRect(),spot=a.getBoundingClientRect();
 const pin=sc.querySelector('.pin'),end=sc.querySelector('.present'),head=sc.querySelector('.dates');
 const frozen=getComputedStyle(end).position==='sticky';
 const left=rect.left+(getComputedStyle(pin).position==='sticky'?pin.getBoundingClientRect().width:0);
 const right=rect.right-(frozen?end.getBoundingClientRect().width:0);
 if(end.contains(a)){
  if(!frozen)sc.scrollLeft=sc.scrollWidth;
 }else if(spot.left<left||spot.right>right){
  sc.scrollLeft+=(spot.left+spot.right-left-right)/2;
 }
 const header=head.getBoundingClientRect().height;
 if(spot.top<rect.top+header||spot.bottom>rect.top+sc.clientHeight){
  const height=rowMetrics(sc).height;
  const visible=Math.round((sc.clientHeight-header)/height);
  const first=Number(a.dataset.row)-Math.floor(visible/2);
  sc.scrollTop=Math.round(first*height);
 }
}
function activate(p,anchor,link=true){
 const favicon=id('favicon'),icon=id('tab-'+p.id.slice(2)).querySelector('.brand')?.getAttribute('src');
 if(favicon&&icon&&favicon.getAttribute('href')!==icon)favicon.setAttribute('href',icon);
 const card=id(anchor.dataset.ref),cite=id('cite-'+anchor.dataset.ref);
 all('.selected',p).forEach(el=>{el.classList.remove('selected');el.removeAttribute('aria-current')});
 anchor.classList.add('selected');anchor.setAttribute('aria-current','true');
 card.classList.add('selected');cite.classList.add('selected');
 const jumps=reviews(p),btn=id('gap-'+p.id.slice(2)),i=jumps.indexOf(anchor);
 btn.hidden=!jumps.length;
 if(jumps.length){
  btn.textContent=i<0?'Current checks ('+jumps.length+') →':'Next check ('+((i+1)%jumps.length+1)+' of '+jumps.length+') →';
  btn.setAttribute('aria-label',btn.textContent+' '+jumps[(i+1)%jumps.length].getAttribute('aria-label'));
 }
 chart(p).querySelector('.pin').style.setProperty('--row',anchor.dataset.row);
 if(link&&location.hash!=='#'+card.id){
  // Some local file viewers restrict the History API.
  try{history.replaceState(null,'','#'+card.id)}catch{}
 }
 bringIntoView(p,anchor);
 showSize(p);
}
function show(k,ref,link=true){
 const p=byKey(k);
 id('pick-'+k).checked=true;
 const a=find(p,ref||selected(p)?.id)||find(p,p.dataset.initial);
 setExpanded(false);
 const sc=chart(p);
 id('arrows-'+k).hidden=sc.scrollWidth<=sc.clientWidth+2;
 fitChart(p);
 activate(p,a,link);
 return a;
}
function visit(k,ref){
 reset();
 const a=show(k,ref);
 a.focus({preventScroll:true});
 const p=byKey(k);
 id(a.dataset.ref).scrollIntoView({block:'nearest'});
}
for(const p of panels){
 const k=p.id.slice(2),title=id('tab-'+k).textContent,sc=chart(p);
 const btn=id('gap-'+k);
 btn.addEventListener('click',()=>{
  const targets=reviews(p),pos=targets.findIndex(a=>a.classList.contains('selected'));
  const a=targets[(pos+1)%targets.length];activate(p,a);
  id(a.dataset.ref).scrollIntoView({block:'nearest'});
 });
 id('more-'+k).addEventListener('click',()=>{
  const {height,header}=rowMetrics(sc);
  const page=Math.max(1,Math.floor((sc.clientHeight-header+1)/height));
  const next=Math.floor((sc.scrollTop+1)/height)+page;
  sc.scrollTop=p.classList.contains('has-below')?Math.round(next*height):0;
  showSize(p);
 });
 sc.addEventListener('scroll',()=>{if(sc.clientWidth)showSize(p)},{passive:true});
 for(const b of ['prev','next'])id(b+'-'+k).addEventListener('click',()=>{
  const pin=sc.querySelector('.pin'),end=sc.querySelector('.present');
  const usable=sc.clientWidth-pin.getBoundingClientRect().width-(getComputedStyle(end).position==='sticky'?end.getBoundingClientRect().width:0);
  const width=columnWidth(sc);
  const step=Math.max(1,Math.floor((usable+1)/width))*width;
  sc.scrollLeft+=(b==='prev'?-step:step);
  showSize(p);
 });
 for(const jump of all('.tocurrent',p)){
  jump.addEventListener('click',e=>{
   e.preventDefault();
   const to=find(p,jump.dataset.now);
   if(!to)return;
   activate(p,to);
   to.focus({preventScroll:true});
   id(to.dataset.ref).scrollIntoView({block:'nearest'});
  });
 }
 const anchors=marks(p),rows=[];
 for(const a of anchors)(rows[a.dataset.row]??=[]).push(a);
 sc.dataset.rows=rows.length;
 sc.querySelector('.pin').style.setProperty('--row-height',(100/rows.length)+'%');
 anchors.forEach((a,i)=>{
  const card=id(a.dataset.ref),name=card.querySelector('h2').firstChild.textContent.trim(),label=a.getAttribute('aria-label');
  list.push({k,ref:a.dataset.ref,name,title,label,content:(a.dataset.ref+' '+title+(k==='gcp'?' GCP ':' ')+label+' '+(card.dataset.topic||'')+' '+card.textContent).toLowerCase(),row:k+'-'+a.dataset.row,now:card.dataset.current==='true'});
  a.addEventListener('click',e=>{
   e.preventDefault();activate(p,a);
   if(card.getBoundingClientRect().bottom>window.innerHeight-10)card.scrollIntoView({block:'nearest'});
  });
  a.addEventListener('focus',()=>bringIntoView(p,a));
  a.addEventListener('keydown',e=>{
   if(e.key===' '){e.preventDefault();activate(p,a);return}
   if(e.altKey||e.ctrlKey||e.metaKey||e.shiftKey)return;
   const row=Number(a.dataset.row),col=Number(a.dataset.col);
   let next;
   if(e.key==='Home')next=rows[row][0];
   else if(e.key==='End')next=rows[row].at(-1);
   else if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
    const neighbor=anchors[i+(e.key==='ArrowLeft'?-1:1)];
    if(neighbor?.dataset.row===a.dataset.row)next=neighbor;
   }else if(e.key==='ArrowUp'||e.key==='ArrowDown'){
    const adjacent=rows[row+(e.key==='ArrowUp'?-1:1)];
    const distance=item=>Math.abs(Number(item.dataset.col)-col);
    next=adjacent?.reduce((best,item)=>distance(item)<distance(best)?item:best);
   }else return;
   e.preventDefault();
   if(next){activate(p,next);next.focus({preventScroll:true})}
  });
 });
}
function dismiss(){box.hidden=true}
function reset(){dismiss();query.value=''}
tabs.forEach(tab=>tab.addEventListener('change',()=>{reset();show(tab.value)}));
id('searchbox').hidden=false;
function match(){
 const input=query.value.toLowerCase().trim().replace(/^#/,'');
 const q=Object.hasOwn(redirects,input)?redirects[input]:input;
 box.replaceChildren();
 if(!q){dismiss();return}
 const terms=q.split(/\s+/);
 const seen=new Set();
 const platformMatch=item=>(' '+q+' ').includes(' '+item.title.toLowerCase()+' ');
 const results=list.filter(t=>terms.every(w=>t.content.includes(w)))
 .sort((a,b)=>Number(platformMatch(b))-Number(platformMatch(a))||Number(b.name.toLowerCase().includes(q))-Number(a.name.toLowerCase().includes(q))||Number(b.label.toLowerCase().includes(q))-Number(a.label.toLowerCase().includes(q))||Number(b.now)-Number(a.now));
 for(const x of results){
   if(seen.has(x.row))continue;
   seen.add(x.row);
   const btn=document.createElement('button'),sub=document.createElement('span');
   btn.type='button';btn.textContent=x.title+' · '+x.name;sub.textContent=x.label.split(' · ').slice(1,6).join(' · ');btn.append(sub);box.append(btn);
   btn.addEventListener('click',()=>visit(x.k,x.ref));
 }
 if(!seen.size){const msg=document.createElement('p');msg.textContent='No matching control or release.';box.append(msg)}
 box.hidden=false;
}
query.addEventListener('input',match);query.addEventListener('focus',match);
id('searchbox').addEventListener('keydown',e=>{
 if(e.key==='Escape'){reset();query.focus();return}
 if(box.hidden)return;
 if(e.key==='Enter'&&e.target===query){e.preventDefault();box.querySelector('button')?.click()}
 if(['ArrowDown','ArrowUp'].includes(e.key)){
  e.preventDefault();const items=[query,...all('button',box)];items[(items.indexOf(e.target)+(e.key==='ArrowDown'?1:-1)+items.length)%items.length].focus()
 }
});
document.addEventListener('click',e=>{if(!id('searchbox').contains(e.target))dismiss()});
document.addEventListener('focusin',e=>{if(!id('searchbox').contains(e.target))dismiss()});
function fromHash(){
 const ref=location.hash.slice(1);
 const hit=list.find(item=>item.ref===(redirects[ref]||ref));
 if(hit)visit(hit.k,hit.ref);
 else show(current().id.slice(2),null,false);
}
let viewportWidth=window.innerWidth;
window.addEventListener('resize',()=>{
 const p=current(),k=p.id.slice(2);
 revealTab(k);
 fitChart(p);
 if(viewportWidth!==window.innerWidth){
  viewportWidth=window.innerWidth;
  bringIntoView(p,find(p,selected(p).id));
 }
 showSize(p);
});
window.addEventListener('hashchange',fromHash);
document.body.classList.add('enhanced');
fromHash();
})();
