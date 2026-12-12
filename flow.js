'use strict';
// Rows contain # (printed), . (available) or X (unusable).
function network(rows){
 const w=rows[0].length,h=rows.length,cells=rows.join(''),n=w*h
 if(!w||!h||rows.some(row=>row.length!==w||/[^#.X]/.test(row)))throw Error('Invalid grid')
 function adjacent(i){
  return [i-w,i+w,...(i%w?[i-1]:[]),...(i%w<w-1?[i+1]:[])].filter(j=>j>=0&&j<n)
 }
 function crossing(ink,skip=-1){
  const q=[...ink].filter(i=>i%w===0&&i!==skip),seen=new Set(q)
  for(const i of q){
   if(i%w===w-1)return true
   for(const j of adjacent(i))if(j!==skip&&ink.has(j)&&!seen.has(j)){seen.add(j);q.push(j)}
  }
  return false
 }
 function audit(ink){
  const connected=crossing(ink)
  return {connected,critical:connected?[...ink].filter(i=>!crossing(ink,i)):[]}
 }
 const base=new Set([...cells].flatMap((c,i)=>c==='#'?[i]:[]))
 // Each cell can carry a single unit. The two ideal side contacts are shared.
 const src=2*n,dst=src+1,G=Array.from({length:dst+1},()=>[]),slots=[]
 function edge(a,b,cost){
  const f={to:b,cost,cap:1},r={to:a,cost:-cost,cap:0}
  f.rev=r;r.rev=f;G[a].push(f);G[b].push(r);return f
 }
 for(let i=0;i<n;i++)if(cells[i]!=='X'){
  slots[i]=edge(2*i,2*i+1,base.has(i)?0:1)
  if(i%w===0)edge(src,2*i,0)
  if(i%w===w-1)edge(2*i+1,dst,0)
  for(const j of adjacent(i))if(cells[j]!=='X')edge(2*i+1,2*j,0)
 }
 function augment(){
  const d=G.map(()=>Infinity),parent=[];d[src]=0
  for(let round=1;round<G.length;round++){
   let changed=false
   G.forEach((edges,i)=>{for(const e of edges)if(e.cap&&d[e.to]>d[i]+e.cost){
    d[e.to]=d[i]+e.cost;parent[e.to]=e;changed=true
   }})
   if(!changed)break
  }
  if(!parent[dst])return false
  for(let i=dst;i!==src;){const e=parent[i];e.cap--;e.rev.cap++;i=e.rev.to}
  return true
 }
 const before=audit(base)
 const first=augment()
 const single=first?slots.flatMap((e,i)=>e.cap||base.has(i)?[]:[i]):null
 if(!first||!augment())return {base,before,single,added:null,after:null,crossing}
 const added=slots.flatMap((e,i)=>e.cap||base.has(i)?[]:[i])
 const after=audit(new Set([...base,...added]))
 if(!after.connected||after.critical.length)throw Error('Verification failed')
 return {base,before,single,added,after,crossing}
}
if(typeof module!=='undefined')module.exports=network
