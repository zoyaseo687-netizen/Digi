import {products,categories,posts,infoPages} from '../lib/data';
import s from '../content/settings.json';
export async function GET(){
 const base=s.url?.startsWith('https://')?s.url:'';
 const paths=base?['/','/shop/',...(await products()).map(p=>`/products/${p.id}/`),...(await categories()).map(c=>`/categories/${c.id}/`),...(await posts()).map(p=>`/blog/${p.id}/`),...(await infoPages()).map(p=>`/${p.id}/`)]:[];
 return new Response(`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${paths.map(p=>`<url><loc>${new URL(p,base).href}</loc></url>`).join('')}</urlset>`,{headers:{'Content-Type':'application/xml'}});
}
