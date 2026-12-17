const fs=require('fs'),http=require('http'),crypto=require('crypto'),vm=require('vm');
const code=fs.readFileSync(process.argv[2]||require('path').join(__dirname,'..','server','AIHM2.gs.txt'),'utf8')+`
function loadSince_(x){return {rows:{"students#a1":JSON.stringify({id:'ক-০১',name:'রেদওয়ান মাহমুদ',group:'ক',status:'ok',_id:'a1',_o:1,father:'জামাল'}),"les|2026-12-08|ক-০১|sabak":JSON.stringify({st:2,para:'২৯',page:'১৯'}),nurCfg:JSON.stringify({teach:['মাওলানা তাহের আহমদ চৌধুরী','উস্তাদ ৭']})},now:1}}
function pins_(){return {P:{dir:'1111',office:'2222',sub:'5555',routine:'9999'},T:[{id:'a',group:'ক',active:true,pin:'3333'},{id:'b',group:'খ',active:true,pin:'4444'}]}}
function doPost(e){try{const b2=JSON.parse(e.postData.contents);if(b2&&b2.v===2)return AIHM2.post(b2)}catch(x){}return ContentService.createTextOutput('{"result":"old"}')}`;
const sheets={};let props={};
function mkSheet(name){const d=[];return sheets[name]={d,
  getLastRow(){return d.length},deleteRows(r,n){d.splice(r-1,n)},getLastColumn(){return d.reduce((m,r)=>Math.max(m,r.length),0)},getName(){return name},
  copyTo(){const c=mkSheet('tmp'+Math.random());c.d.push(...d.map(r=>r.slice()));c.setName=function(n){delete sheets[this._n];sheets[n]=this;return this};return c},
  getRange(r,c,n,m){n=n||1;m=m||1;return{getValues(){const o=[];for(let i=0;i<n;i++){const row=d[r-1+i]||[];const x=[];for(let j=0;j<m;j++){let v=row[c-1+j];if(typeof v==='string'&&v[0]==="'")v=v.slice(1);x.push(v===undefined?'':v)}o.push(x)}return o},
    setValues(v){for(let i=0;i<v.length;i++){while(d.length<r+i)d.push([]);const row=d[r-1+i];for(let j=0;j<v[i].length;j++)row[c-1+j]=v[i][j]}}}}}}
const ctx={
 SpreadsheetApp:{getActiveSpreadsheet(){return{getSheetByName(n){return sheets[n]||null},insertSheet(n){return mkSheet(n)},getSheets(){return Object.keys(sheets).map(k=>Object.assign(sheets[k],{getName:()=>k}))},deleteSheet(s){for(const k in sheets)if(sheets[k]===s)delete sheets[k]}}}},
 PropertiesService:{getScriptProperties(){return{getProperty(k){return k in props?props[k]:null},setProperty(k,v){props[k]=String(v)},deleteProperty(k){delete props[k]},getProperties(){return Object.assign({},props)}}}},
 LockService:{getScriptLock(){return{waitLock(){},releaseLock(){}}}},
 Utilities:{sleep(){},getUuid(){return crypto.randomUUID()},DigestAlgorithm:{SHA_256:1},Charset:{UTF_8:1},computeDigest(a,s){return [...crypto.createHash('sha256').update(s).digest()]},base64Encode(b){return Buffer.from(b).toString('base64')},base64Decode(s){return [...Buffer.from(s,'base64')]},newBlob(bytes,type,name){return{bytes,type,name}},formatDate(){return '2026-12-10'}},
 Utilities_x:1,DriveApp:(()=>{const F={},X={};let n=0;const fo=id=>({getId:()=>id,isTrashed:()=>false,createFile(bl){const fid='f'+(++n);X[fid]={bl,parent:id};return{getId:()=>fid}}});return{createFolder(nm){const id='fo'+(++n);F[id]=nm;return fo(id)},getFolderById(id){if(!F[id])throw new Error('no');return fo(id)},getFileById(id){const x=X[id];if(!x)throw new Error('nofile');return{getName:()=>x.bl.name,getParents(){let d=false;return{hasNext:()=>!d,next(){d=true;return{getId:()=>x.parent}}}},getBlob:()=>({getContentType:()=>x.bl.type,getBytes:()=>x.bl.bytes})}}}})(),
 ContentService:{MimeType:{JSON:1},createTextOutput(t){return{t,setMimeType(){return this}}}}, console};
vm.createContext(ctx);vm.runInContext(code,ctx);
http.createServer((q,s)=>{let b='';q.on('data',c=>b+=c);q.on('end',()=>{let r;
  if(q.url==='/__dump'){const sh=sheets['নতুন অ্যাপের তথ্য'];s.end(JSON.stringify({rows:sh?sh.d:[],props,sheets:Object.keys(sheets)}));return}
  if(q.url==='/__load'){let sh=sheets['নতুন অ্যাপের তথ্য']||mkSheet('নতুন অ্যাপের তথ্য');sh.d.length=0;JSON.parse(b).forEach(r=>sh.d.push(r));s.end('ok '+sh.d.length);return}
  if(q.url==='/__reset'){for(const k in sheets)delete sheets[k];props={};s.end('ok');return}
  try{r=ctx.doPost({postData:{contents:b}}).t}catch(e){r=JSON.stringify({error:'crash '+e.message})}
  s.end(r)})}).listen(8787,()=>console.log('up'));
