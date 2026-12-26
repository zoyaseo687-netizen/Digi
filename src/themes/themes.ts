// colours: main, heading, background, text, button, button text
export const themes={
 minimal:{label:'Minimal Studio',colors:['#111111','#000000','#FFFFFF','#111111','#111111','#FFFFFF'],head:'Inter',body:'Inter',radius:'0px'},
 boutique:{label:'Warm Boutique',colors:['#C65D32','#304D3C','#FAF6EF','#292723','#A94D27','#FFFFFF'],head:'Playfair Display',body:'Inter',radius:'4px'},
 pastel:{label:'Creative Pastel',colors:['#F6C9D8','#5B3F78','#FFF8FB','#3D3148','#7A549C','#FFFFFF'],head:'Fredoka',body:'Nunito',radius:'999px'},
 business:{label:'Professional Business',colors:['#1D3557','#14284B','#F5F6F8','#1F2933','#1D3557','#FFFFFF'],head:'Source Sans 3',body:'Source Sans 3',radius:'3px'},
 luxury:{label:'Luxury Editorial',colors:['#8A7356','#211E1A','#F1EEE8','#2B2825','#211E1A','#F1EEE8'],head:'Cormorant Garamond',body:'Jost',radius:'0px'}
};
export function resolve(b:any){
 const id=(b.theme in themes?b.theme:'boutique') as keyof typeof themes, t=themes[id];
 const own=(k:string,i:number)=>b.customColors&&b[k]?b[k]:t.colors[i];
 const pick=(v:string,d:string)=>v&&v!=='theme'?v:d;
 const head=pick(b.headingFont,t.head), body=pick(b.bodyFont,t.body);
 const style=`--primary:${own('primary',0)};--secondary:${own('secondary',1)};--bg:${own('background',2)};--ink:${own('text',3)};--btn:${own('button',4)};--btn-ink:${own('buttonText',5)};--head:'${head}';--font:'${body}';--radius:${pick(b.radius,t.radius)}`;
 const fonts='https://fonts.googleapis.com/css2?'+[...new Set([head,body])].map(f=>'family='+f.replaceAll(' ','+')+':wght@400;600').join('&')+'&display=swap';
 return {id,style,fonts};
}
