import {createRequire} from 'module';const {chromium}=createRequire('/opt/')('playwright');import http from 'http';import fs from 'fs';
const s=http.createServer((q,r)=>{const f='.'+decodeURIComponent(q.url.split('?')[0]);if(!fs.existsSync(f)){console.log('404',f);r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('js')?'text/javascript':f.endsWith('html')?'text/html':'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(8123);
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});const p=await b.newPage();
p.on('console',m=>console.log('C',m.type(),m.text().slice(0,1500)));p.on('pageerror',e=>console.log('E',e.message,(e.stack||'').slice(0,500)));
await p.goto('http://localhost:8123/ep3.html');await p.waitForTimeout(+process.argv[2]||60000);await b.close();process.exit(0)
