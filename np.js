/* Nameplate photo → fields. The photo goes to the Supabase Edge Function "read-nameplate", which asks Claude. */
(function(){
const norm=s=>String(s||'').toUpperCase().replace(/[^A-Z0-9]/g,'');
const ROMAN={1:'I',2:'II',3:'III',4:'IV',5:'V',6:'VI',7:'VII',8:'VIII',9:'IX',10:'X'};
/* model text from the plate → entry of models.json ({id,n,c}) */
function matchModel(txt,models){
  if(!txt)return null;const t=norm(txt),t2=t.replace(/(\d+)$/,(m,d)=>ROMAN[d]||d);
  let best=null,bl=0;
  for(const m of models){const n=norm(m.n);for(const s of [t,t2]){
    if(s===n)return m;
    const l=Math.min(n.length,s.length);if(l>=4&&l>bl&&(s.startsWith(n)||n.startsWith(s))){best=m;bl=l}}}
  return best}
/* shrink the photo to max 1600 px JPEG; returns {blob,b64} */
async function shrink(file,max=1600){
  const url=URL.createObjectURL(file);const img=new Image();img.src=url;await img.decode();
  const k=Math.min(1,max/Math.max(img.naturalWidth,img.naturalHeight)),c=document.createElement('canvas');
  c.width=Math.round(img.naturalWidth*k);c.height=Math.round(img.naturalHeight*k);c.getContext('2d').drawImage(img,0,0,c.width,c.height);URL.revokeObjectURL(url);
  const blob=await new Promise(r=>c.toBlob(r,'image/jpeg',.88));
  const b64=await new Promise(r=>{const fr=new FileReader();fr.onload=()=>r(String(fr.result).split(',')[1]);fr.readAsDataURL(blob)});
  return {blob,b64}}
async function read(sb,b64){
  const {data,error}=await sb.functions.invoke('read-nameplate',{body:{image:b64,media_type:'image/jpeg'}});
  if(error){let m=error.message;try{const j=await error.context.json();m=j.error+(j.detail?' – '+j.detail:'')}catch(e){}if(/credit balance/i.test(m))m='the reading service has no credit left (Anthropic console → Billing)';throw new Error(m)}
  return data}
const year=s=>{const m=String(s||'').match(/(19|20)\d\d/);return m?+m[0]:null};
window.Nameplate={matchModel,shrink,read,year};
})();
