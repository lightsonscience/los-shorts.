import fs from 'fs';const s=fs.readFileSync(new URL('./probe.mjs',import.meta.url),'utf8');
fs.writeFileSync(new URL('./cams_.mjs',import.meta.url),s.slice(0,s.indexOf('for(const[i,a,c]of SH)'))+"const R=await p.evaluate(()=>shots.map(s=>camsOf(s[0])));fs.writeFileSync(path.join(D,'cams.json'),JSON.stringify(R));console.log(R.length);await b.close();process.exit(0)");
