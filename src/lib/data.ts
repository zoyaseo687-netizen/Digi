import {getCollection} from 'astro:content';
export const products=async()=>(await getCollection('products',p=>p.data.published)).sort((a,b)=>Number(b.data.featured)-Number(a.data.featured)||(a.data.order??10)-(b.data.order??10));
export const infoPages=async()=>getCollection('pages',p=>p.data.published);
export const posts=async()=>(await getCollection('blog',p=>p.data.published)).sort((a,b)=>+(b.data.date??0)-+(a.data.date??0));
export const categories=async()=>{const used=new Set((await products()).map(p=>p.data.category));return getCollection('categories',c=>used.has(c.id))};
const files=import.meta.glob<{default:ImageMetadata}>('/src/assets/uploads/**/*.{jpg,jpeg,png,webp,avif,JPG,JPEG,PNG}',{eager:true});
export const img=(p?:string|null)=>p?files[p]?.default:undefined;
export const safe=(u?:string|null)=>u&&/^https:\/\//.test(u)?u:undefined;
