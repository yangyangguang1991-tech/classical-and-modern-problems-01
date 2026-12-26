'use strict';
// Two independent exhaustive catalogues, one with no tabulated length bounds.
function rulers(k,n) {
    const g=[0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177];
    const pos=new Int32Array(k), used=new Uint8Array(n+1);
    const out=[];let count=0,limit=0,nodes=0;
    function generate(rank) {
        nodes++;
        if(rank===k-1){
            const p=Array.from(pos);
            out.push(p); count+=n-limit;
            return;
        }
        const left=pos[rank-1];let gap=0,req=k-rank;
        for(let d=1;req>0;d++) if(!used[d]){gap+=d;req--}
        if(left+gap>limit)return;
        let low=left+1;
        for(let j=0;j<rank;j++)low=Math.max(low,pos[j]+g[rank-j+1]);
        const high=limit-g[k-rank];
        for(let x=low;x<=high;x++){
            const back=limit-x;
            if(used[back])continue;
            let i=0;
            for(;i<rank;i++)if(used[x-pos[i]]||x-pos[i]===back)break;
            if(i<rank)continue;
            pos[rank]=x;used[back]=1;
            for(i=0;i<rank;i++)used[x-pos[i]]=1;
            generate(rank+1);
            used[back]=0;
            for(i=0;i<rank;i++)used[x-pos[i]]=0;
        }
    }
    for(limit=g[k];limit<n;limit++){
        pos[k-1]=limit;used[limit]=1;
        generate(1);used[limit]=0;
    }
    return {out,count,nodes};
}
function catalog(k,n){
    // Directly grow every set of marks with distinct differences. No precomputed length bounds.
    const a=new Int32Array(k),occupied=new Uint8Array(n+1),rows=[];
    let nodes=0;
    function grow(rank){
        nodes++;
        if(rank===k){
            const row=Array.from(a);
            const sums=new Set();
            for(let i=0;i<k;i++)for(let j=0;j<=i;j++)sums.add(row[i]+row[j]);
            if(sums.size!==k*(k+1)/2)throw Error('Repeated sum');
            rows.push(row);return;
        }
        const need=k-rank;
        let total=0,found=0;
        for(let h=1;found<need;h++)if(!occupied[h]){total+=h;found++}
        if(a[rank-1]+total>n)return;
        for(let x=a[rank-1]+1;x<=n-need+1;x++){
            let j=rank-1;
            while(j>=0&&!occupied[x-a[j]])j--;
            if(j>=0)continue;
            const rem=k-rank-1;
            if(x+rem*(rem+1)/2>n)break;
            a[rank]=x;
            for(j=0;j<rank;j++)occupied[x-a[j]]=1;
            grow(rank+1);
            for(j=0;j<rank;j++)occupied[x-a[j]]=0;
        }
    }
    a[0]=1;grow(1);
    return {rows,nodes};
}
function enumerateFamilies(shapes,k,n,levels){
    const sets=[];
    for(const r of shapes)for(let t=0;t+r[k-1]<=n;t++)sets.push(r.map(i=>i+t));
    let masks=sets.map(S=>{
        const a=[0,0,0,0];
        for(const i of S)a[i>>5]|=1<<i;
        return a;
    });
    const groups=Array.from({length:levels+1},()=>[]),witness=[],current=[];
    function rec(i,from,x,y,z,v){
        if(i){
            groups[i].push([x,y,z,v]);
            if(!witness[i])witness[i]=current.map(h=>sets[h]);
        }
        if(i===levels)return;
        for(let j=from;j<masks.length;j++){
            const t=masks[j];
            if((x&t[0])|(y&t[1])|(z&t[2])|(v&t[3]))continue;
            current.push(j);rec(i+1,j+1,x|t[0],y|t[1],z|t[2],v|t[3]);current.pop();
        }
    }
    rec(0,0,0,0,0,0);
    return {groups,witness};
}
function allCuts(edges,n,max){
    // Branch on a still-intact hyperedge. Ban earlier choices to obtain disjoint subtrees.
    const banned=new Uint8Array(n+1),marks=[],answers=[];
    let calls=0;
    function explore(rows,left){
        calls++;
        if(!rows.length){answers.push(marks.slice().sort((a,b)=>a-b));return}
        if(!left)return;
        const freq=new Uint32Array(n+1);
        let tiny=null,best=n+1;
        for(const r of rows){
            let available=0;
            for(let q=0;q<4;q++){
                let mask=r[q];while(mask){
                    const i=q*32+31-Math.clz32(mask&-mask);mask&=mask-1;
                    if(banned[i])continue;
                    freq[i]++;available++;
                }
            }
            if(!available)return;
            if(available<best){best=available;tiny=r}
        }
        let total=0;
        const ordered=[];
        for(let i=1;i<=n;i++)if(freq[i])ordered.push(i);
        ordered.sort((a,b)=>freq[b]-freq[a]||a-b);
        for(let i=0;i<Math.min(ordered.length,left);i++)total+=freq[ordered[i]];
        if(total<rows.length)return;
        const branch=ordered.filter(i=>tiny[i>>5]&(1<<i));
        for(const i of branch){
            if(left===1&&freq[i]<rows.length)break;
            marks.push(i);
            explore(rows.filter(r=>!(r[i>>5]&(1<<i))),left-1);
            marks.pop();banned[i]=1;
        }
        for(const i of branch)banned[i]=0;
    }
    explore(edges,max);
    return {calls,answers};
}
function allOptima(edges,n,limit){
    let total=0;
    for(let k=0;k<=limit;k++){
        const trial=allCuts(edges,n,k);total+=trial.calls;
        if(trial.answers.length){
            const seen=new Set(trial.answers.map(a=>a.join(',')));
            if(seen.size!==trial.answers.length)throw Error('Duplicate');
            const canonical=trial.answers.filter(a=>a.every(x=>1<x&&x<n));
            let self=0;
            for(const a of canonical)if(a.every((x,j)=>a[a.length-1-j]===n+1-x))self++;
            const reps=canonical.filter(a=>a.join(',')<=a.map(i=>n+1-i).reverse().join(','));
            if(reps.length*2!==canonical.length+self)throw Error('Non-symmetric optimum collection');
            return {minimum:k,largest:n-k,count:seen.size,fullSpan:canonical.length,reflectionOrbits:reps.length,self,nodes:total,representatives:reps};
        }
    }
    return {minimumAtLeast:limit+1,largestAtMost:n-limit-1,nodes:total};
}
const witnesses=[
    [47,[2],46,12],[61,[2,3,59,60],57,5],[62,[2],61,30],
    [91,[5,6,86,87],87,5],[90,[14],89,30],[94,[2,93],92,2]
];
const cache=new Map();
function catalogue(k,n){
    if(!cache.has(k))cache.set(k,catalog(k,Math.max(...inputs.filter(e=>e[0]===k).map(e=>e[3]))));
    const data=cache.get(k);
    return {rows:data.rows.filter(a=>a[k-1]<=n),nodes:data.nodes};
}
function computeAll(inputs){
    const report=[];
    for(const [k,t,h,nmax] of inputs){
        const data=catalogue(k,nmax);
        const [span,cut,size,number]=witnesses[report.length];
        if(span-cut.length!==size||Math.max(...cut)>span||new Set(cut).size!==cut.length)throw Error('Invalid deletion set');
        const started=enumerateFamilies(data.rows,k,h-1,t);
        if(started.groups[t].length)throw Error('H lower bound');
        let record=h-1,rows=[];
        for(let n=h;n<=nmax;n++){
            const {groups,witness}=enumerateFamilies(data.rows,k,n,t);
            if(n===span && !groups[t].every(mask=>cut.some(i=>mask[i>>5]&(1<<i))))throw Error('Uncovered family');
            if(!groups[t].length)throw Error('No packing witness');
            const result=allOptima(groups[t],n,n-record);
            if(!result.count)throw Error('Hitting set consistency');
            record=result.largest;
            rows.push({n,rulers:groups[1].length,families:groups[t].length,...result});
            if(n===h)rows[0].packing=witness[t];
        }
        if(record!==size || rows[rows.length-1].count!==number)throw Error('Unexpected optimum');
        report.push({k,t,deletion:{span,cut},H:h,nmax,shapes:data.rows.length,visits:data.nodes,largestAvoiding:record,Yminimum:record+1,rows});
    }
    return report;
}
const inputs=[[9,2,46,50],[10,1,56,65],[10,3,61,64],[12,1,86,95],[12,2,89,94],[12,3,92,95]];
const result=computeAll(inputs);
for(const t of result){
    const left=catalogue(t.k,t.nmax).rows;
    const direct=rulers(t.k,t.nmax).out;
    const a=new Set(direct.map(p=>p.join(',')));
    if(left.length!==direct.length||!left.every(p=>a.has(p.map(x=>x-1).join(','))))throw Error('Independent catalogues disagree');
}
console.log(JSON.stringify(result));
