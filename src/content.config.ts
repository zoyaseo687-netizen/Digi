import {defineCollection} from 'astro:content';
import {glob} from 'astro/loaders';
import {z} from 'astro/zod';
const s=z.string().nullish(), list=z.array(z.string()).nullish(), flag=z.boolean().default(false);
const num=z.preprocess(v=>v===''?null:v,z.number().nonnegative().nullish());
const seo=z.object({title:s,description:s}).nullish();
const polar=s.refine(v=>!v||/^https:\/\/(buy|sandbox)\.polar\.sh\/\S+$/.test(v),'Use a Polar checkout link');
const load=(base:string,ext='json')=>glob({pattern:'*.'+ext,base:'src/content/'+base});
export const collections={
 products:defineCollection({loader:load('products'),schema:z.object({title:z.string(),date:z.preprocess(v=>v||null,z.coerce.date().nullish()),summary:z.string(),description:s,price:z.number().nonnegative(),salePrice:num,currency:z.string().default('USD'),image:s,alt:s,gallery:list,checkout:polar,category:s,tags:list,features:list,featured:flag,badge:s,published:flag,order:num,
  details:z.object({included:s,formats:s,dimensions:s,printing:s,usage:s,license:s}).nullish(),faqs:z.array(z.object({question:s,answer:s})).nullish(),seo})}),
 categories:defineCollection({loader:load('categories'),schema:z.object({name:z.string(),description:s,seo})}),
 pages:defineCollection({loader:load('pages','md'),schema:z.object({title:z.string(),published:flag,seo})}),
 blog:defineCollection({loader:load('blog','md'),schema:z.object({title:z.string(),published:flag,date:z.preprocess(v=>v||null,z.coerce.date().nullish()),image:s,summary:s,seo})})
};
