const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const nodes={},buttons=[20,100,200].map(q=>({dataset:{q}}));
const ctx={document:{getElementById:id=>nodes[id]??={value:100,setAttribute(k,v){this[k]=v}},querySelectorAll:()=>buttons}};
vm.runInNewContext(fs.readFileSync('Lab.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
assert.equal(nodes.kept.textContent,'68.7500%');
for (const btn of buttons) {btn.onclick();assert.equal(nodes.q.value,btn.dataset.q)}
assert.ok(Math.abs(ctx.F(0.2)-299/2000)<1e-15);assert.equal(ctx.F(2),1);
function byDisks(L,r){
 const N=4096,h=Math.min(r,L/2),dz=2*h/N;
 let sum=0;for(let i=0;i<N;i++){let z=-h+(i+.5)*dz;sum+=Math.PI*(r*r-z*z)*dz}
 return sum;
}
for(let i=1;i<=240;i++){
 const q=i/100,f=ctx.F(q),v=byDisks(q,1);
 assert.ok(f>=ctx.F(q-.01)&&f<=1);
 assert.ok(Math.abs(v/(4*Math.PI/3)-f)<4e-8);
 assert.ok(Math.abs(byDisks(q,2)/v-ctx.doubling(q))<4e-7);
 nodes.q.value=i;nodes.q.oninput();assert.equal(nodes.kept.textContent,(100*f).toFixed(4)+'%');
}
console.log('All 240 slider positions checked against midpoint integration at two radii.');
