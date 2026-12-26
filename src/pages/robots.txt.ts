import s from '../content/settings.json';
export const GET=()=>new Response('User-agent: *\nAllow: /\n'+(s.url?.startsWith('https://')?`Sitemap: ${new URL('/sitemap.xml',s.url)}\n`:''));
