import { chromium } from 'playwright';

const PROFILE = '/Users/avada/Library/Caches/ms-playwright/avada-guide-profile';
const URL = 'https://admin.shopify.com/store/abby-florist-store/apps/air-reviews-1/embed';

const ctx = await chromium.launchPersistentContext(PROFILE, {
  headless: false,
  viewport: { width: 1600, height: 1000 },
  args: ['--no-first-run'],
});

const page = ctx.pages()[0] ?? await ctx.newPage();
await page.goto(URL, { waitUntil: 'domcontentloaded' });

console.log('=== Browser opened ===');
console.log('1. Log in to Shopify if prompted.');
console.log('2. Wait until Air Reviews homepage finishes loading.');
console.log('3. Press Ctrl+C in this terminal when done.');

await new Promise(() => {});
