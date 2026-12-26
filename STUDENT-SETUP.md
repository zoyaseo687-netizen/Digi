# Set up your store
You only need a web browser and an email address. Button names can change. If yours differ, ask your instructor.

## 1. GitHub (stores your website)
1. Sign up at github.com and verify your email.
2. Open your instructor's template link. Click **Use this template > Create a new repository**.
3. Owner: you. Give it a name. Choose **Private**. Click **Create repository**.

## 2. Cloudflare (puts it online)
1. Sign up at dash.cloudflare.com.
2. Open **Workers & Pages > Create application**. At the bottom choose the **Pages** option (**Get started / Continue to Pages**), then **Import an existing Git repository**.
3. Connect GitHub. Choose **Only select repositories** and pick your store. Click **Install & Authorize**.
4. Select the store, then **Begin setup**. Enter exactly:
   - Production branch: `main`
   - Framework preset: `Astro`
   - Build command: `npm run build`
   - Build output directory: `dist`
   - Root directory: leave empty
5. Click **Save and Deploy**. Keep your `.pages.dev` address.

## 3. Pages CMS (your dashboard)
1. Go to app.pagescms.org and **sign in with GitHub**.
2. Install its GitHub App on your account. Choose only your store repository. It needs permission to read and write your files.
3. Search for your repository and open it.

After every **Save**, wait a few minutes, then refresh your website.

## 4. Make it yours
- **Store design > Store details:** name, email, social links. Website address: your `.pages.dev` address, starting with `https://`.
- **Store design > Colours, logo and fonts:** choose a theme and add your logo. To change colours, switch on **Use my own colours**.
- **Store design > Homepage:** headline, introduction, banner.
- Remove the "Demo store" announcement.
- **Pages and blog > About, FAQ and policies:** write your own text, then switch on **Show on website**. You are responsible for your policies.

## 5. Polar (takes payments)
1. Sign up at polar.sh and create an organization for your store.
2. Create a product. Set a one-time price. Add a **File Downloads** benefit and upload your **original file here only**.
3. Go to **Products > Checkout Links > New Link**, choose the product and copy the link.
4. Open **Finance > Account**. Complete the checklist: your details, identity check and payout account. Submit for review. You cannot take payments until Polar approves you.

## 6. Add your first product
1. In Pages CMS open **My shop > Products**. Open the demo fox and change it, or click **Add product**.
2. Add the title, short description and price.
3. Upload **preview images only**. Never upload the file customers pay for.
4. Paste your checkout link. Use the same price and currency as Polar.
5. Switch on **Show on website** and **Save**.
6. Delete demo products you do not want.

## Everyday changes
- **Another product:** make it in Polar with its own file and link, then repeat step 6.
- **Price:** change it in Polar **and** in Pages CMS.
- **Pictures:** open the product, remove the old picture, upload the new one, save.
- **Hide a product:** switch off **Show on website**.

## 7. Your own domain (optional, usually paid yearly)
1. Buy a domain.
2. In Cloudflare open your Pages project > **Custom domains > Set up a domain**. Follow the steps. For a domain without `www`, the domain must use Cloudflare nameservers.
3. Do not only add a DNS record by hand. Add the domain in the Pages project first.
4. When it shows **Active**, change **Website address** in Pages CMS.

## Before you share your shop
Open it on a phone. Click every Buy button and check the product, price and file in Polar. Ask your instructor how to test a purchase safely.

## Get template updates
Only when your instructor announces one: on GitHub open your repository > **Actions > Update my store template > Run workflow**. Type the source and version you were given. A green tick means done. A red cross means nothing was changed: send your instructor a screenshot.

## Problems
| Problem | What to do |
|---|---|
| Cannot see the repository | On GitHub: Settings > Applications > the app > Configure, and add the repository |
| Change not showing | Cloudflare > your project > Deployments. If the newest one failed, undo your last edit and save |
| Product missing | Switch on Show on website |
| Button says not available | Paste the checkout link |
| Checkout link refused | Copy it from Checkout Links. It starts with https://buy.polar.sh/ |
| Picture missing | Use JPG, PNG, WebP or AVIF, upload again |
| Customer cannot download | In Polar, check the product has the File Downloads benefit |
