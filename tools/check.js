// 実ブラウザ(390/1440)で横はみ出しと画像読込を確認して撮る。使い方: U=<URL> node tools/check.js
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'https://yukitchy.github.io/mina-shigecchi-logo-01/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;
for(const n of ['',...Array.from({length:10},(_,i)=>i+1+'/')])for(const [w,d] of [[1440,'pc'],[390,'sp']]){
 const p=await b.newPage({viewport:{width:w,height:844},deviceScaleFactor:2});await p.goto(U+n,{waitUntil:'networkidle'});
 const g=await p.evaluate(()=>({ov:document.documentElement.scrollWidth>innerWidth+1,broken:[...document.images].filter(i=>!i.naturalWidth).length}));
 const good=!g.ov&&!g.broken;if(!good)bad++;console.log(good?'✅':'❌',n||'board',d,JSON.stringify(g));
 if(!n)await p.screenshot({path:`/tmp/shige-live-${d}.png`});await p.close()}
await b.close();process.exit(bad?1:0)})();
