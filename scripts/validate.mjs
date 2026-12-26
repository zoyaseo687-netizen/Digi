import {readdirSync,existsSync} from 'node:fs';
const errors=[], walk=d=>existsSync(d)?readdirSync(d,{recursive:true,withFileTypes:true}).filter(f=>f.isFile()).map(f=>f.name):[];
for(const dir of ['products','categories','pages','blog']){
 const seen=new Map();
 for(const f of walk('src/content/'+dir).filter(f=>f!=='.gitkeep')){
  const slug=f.replace(/\.\w+$/,'').toLowerCase().replace(/[^a-z0-9]+/g,'-');
  if(seen.has(slug))errors.push(`Two ${dir} share one web address: ${seen.get(slug)} and ${f}. Rename one.`);
  seen.set(slug,f);
 }
}
for(const f of [...walk('public'),...walk('src/assets')])
 if(/\.(zip|rar|7z|pdf|svg|psd|ai|eps|xlsx?|docx?|lrtemplate|xmp|dng)$/i.test(f))errors.push(`${f} looks like a product file. Remove it and upload it to Polar instead.`);
if(errors.length){console.error(errors.join('\n'));process.exit(1)}
