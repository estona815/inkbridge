const network=require('./flow.js'),assert=require('node:assert/strict')
// Independent bit-mask reachability. Enumerate every optional fill, then every deletion.
const bits=m=>m.toString(2).replace(/0/g,'').length
function crosses(m){
 let f=m&73,last=-1
 while(f!==last){
  last=f;f|=m&((f<<3)|(f>>3)|((f&~292)<<1)|((f&~73)>>1))
 }
 return !!(f&292)
}
const good=Array.from({length:512},(_,m)=>crosses(m)&&Array.from({length:9},(_,i)=>crosses(m&~(1<<i))).every(Boolean))
let feasible=0
for(let k=0;k<3**9;k++){
 const raw=k.toString(3).padStart(9,'0'),r=network(raw.replace(/0/g,'.').replace(/1/g,'#').replace(/2/g,'X').match(/.../g))
 let base=0,free=0,best=Infinity
 for(let i=0;i<9;i++){if(raw[i]==='1')base|=1<<i;if(raw[i]==='0')free|=1<<i}
 for(let sub=free;;sub=(sub-1)&free){
  if(good[base|sub])best=Math.min(best,bits(sub))
  if(!sub)break
 }
 assert.equal(r.added?.length??Infinity,best,raw)
 if(r.added){
  const mask=r.added.reduce((m,i)=>m|(1<<i),0)
  assert.equal(mask&free,mask);assert.ok(good[base|mask]);feasible++
 }
}
console.log('All 19683 ternary 3x3 grids matched exhaustive search.',feasible,'feasible.',19683-feasible,'impossible.')
