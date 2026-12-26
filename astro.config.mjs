import {defineConfig} from 'astro/config';
import tailwind from '@tailwindcss/vite';
import s from './src/content/settings.json';
export default defineConfig({site:s.url?.startsWith('https://')?s.url:undefined,vite:{plugins:[tailwind()]}});
