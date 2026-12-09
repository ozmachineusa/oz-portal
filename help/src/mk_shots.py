s=open('index.html',encoding='utf-8').read()
stub=r"""const sb=(()=>{const D=()=>window.__data||{};let seq=100;
 const Q=t=>{const st={f:[],op:'select',p:null,one:false};const rows=()=>(D()[t]||(D()[t]=[]));
  const run=()=>{if(st.op==='insert'){const a=(Array.isArray(st.p)?st.p:[st.p]).map(x=>({id:++seq,...x}));rows().push(...a);return st.one?{data:a[0],error:null}:{data:a,error:null}}
   if(st.op==='delete'){const hit=rows().filter(r=>st.f.every(f=>f(r)));hit.forEach(h=>rows().splice(rows().indexOf(h),1));return{data:null,error:null}}
   if(st.op==='update'){const hit=rows().filter(r=>st.f.every(f=>f(r)));hit.forEach(h=>Object.assign(h,st.p));return st.one?{data:hit[0]||null,error:null}:{data:hit,error:null}}
   const d=rows().filter(r=>st.f.every(f=>f(r)));return st.one?{data:d[0]??null,error:null}:{data:d,error:null}};
  const api=new Proxy({},{get(_,k){if(k==='then')return(a,b)=>Promise.resolve(run()).then(a,b);
   if(k==='insert'||k==='update'||k==='upsert')return p=>{st.op=k==='upsert'?'insert':k;st.p=p;return api};if(k==='delete')return()=>{st.op='delete';return api};
   if(k==='eq')return(c,v)=>{st.f.push(r=>String(r[c])===String(v));return api};if(k==='neq')return(c,v)=>{st.f.push(r=>r[c]!==v);return api};
   if(k==='in')return(c,v)=>{st.f.push(r=>v.map(String).includes(String(r[c])));return api};
   if(k==='single'||k==='maybeSingle')return()=>{st.one=true;return api};return()=>api}});return api};
 return{from:Q,auth:{getSession:async()=>({data:{session:null}}),onAuthStateChange:()=>({data:{subscription:{unsubscribe(){}}}}),getUser:async()=>({data:{user:null}}),signOut:async()=>({})},
  storage:{from:()=>({createSignedUrl:async(p)=>({data:{signedUrl:(window.__files||{})[p]||''}}),upload:async()=>({error:null})})},functions:{invoke:async()=>({data:{ok:true,sent_to:['x'],customer:true,parts:{sent:true,items:2,sent_to:'sales@ozmachineusa.com, support@ozmachineusa.com'}}})},rpc:async()=>({data:null,error:null})}})();"""
a="const sb=supabase.createClient(SB_URL,SB_KEY);";assert s.count(a)==1;s=s.replace(a,stub)
b="let MODELS=[],MB={},me=null,user=null,gone='';";assert s.count(b)==1
s=s.replace(b,b+"window.__go=(m,u,h)=>{me=m;user=u;pwAsk='';history.replaceState(null,'',h);return route()};")
open('t_.html','w',encoding='utf-8').write(s)
