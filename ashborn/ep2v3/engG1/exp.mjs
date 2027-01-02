// node exp.mjs cast ezra,sera,...   |   node exp.mjs shot s01,s02
import {createRequire} from 'module';const require=createRequire(import.meta.url);import {chromium} from 'playwright-core'; import http from 'http'; import fs from 'fs'; import path from 'path';
const D=path.dirname(new URL(import.meta.url).pathname),O=path.join(D,'..','x');const [,,mode,arg]=process.argv;
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);if(q.method=='POST'){const f=path.join(O,path.normalize(u.replace('/save/','/')));fs.mkdirSync(path.dirname(f),{recursive:true});const w=fs.createWriteStream(f);q.pipe(w);w.on('finish',()=>{r.writeHead(200);r.end()});return}
 fs.readFile(path.join(D,path.normalize(u)),(e,b)=>{r.writeHead(e?404:200,{'content-type':{'.js':'text/javascript','.html':'text/html'}[path.extname(u)]||'application/octet-stream'});r.end(b)})}).listen(0,'127.0.0.1');await new Promise(r=>srv.on('listening',r));
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--no-sandbox']});const p=await b.newPage();p.setDefaultTimeout(600000);p.on('console',m=>console.log(m.text().slice(0,500)));p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,800)));
await p.goto(`http://127.0.0.1:${srv.address().port}/exp.html`,{waitUntil:'commit'});await p.waitForFunction('window.done');
let bad=0;if(mode=='cast')await p.evaluate(a=>exportCast(a),arg.split(','));else for(const s of arg.split(','))try{console.log(s,await p.evaluate(a=>runShot(a),s))}catch(e){bad=1;console.log('FAIL',s,e.message.slice(0,700))}
await b.close();srv.close();process.exit(bad);
