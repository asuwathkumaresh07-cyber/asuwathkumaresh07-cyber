// Capture the running original EASATA frontend in an isolated browser.
const { chromium } = require('../.capture-tools/node_modules/playwright');
const fs = require('node:fs');
const path = require('node:path');

(async () => {
  const mobile = process.env.PROFILE_CAPTURE_MOBILE === '1';
  const out = path.resolve(__dirname, mobile ? '../captures/easata-mobile' : '../captures/easata-v2');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const context = await browser.newContext({ viewport: mobile ? { width: 430, height: 980 } : { width: 1440, height: 1000 }, deviceScaleFactor: 1 });
  // Use the app's own email preference: recordings never send notifications.
  await context.addInitScript(() => localStorage.setItem('easata-auto-email', '0'));
  const page = await context.newPage();
  let number = 0;
  async function capture(scene, count = 8) {
    await page.waitForTimeout(500);
    for (let i = 0; i < count; i++) {
      await page.screenshot({ path: path.join(out, `${String(number++).padStart(4, '0')}-${scene}.png`) });
      await page.waitForTimeout(120);
    }
    console.log('Captured', scene);
  }
  await page.goto('http://127.0.0.1:5173/simulate/dashboard', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1200);
  await capture('dashboard', 12);
  await page.goto('http://127.0.0.1:5173/simulate', { waitUntil: 'domcontentloaded' });
  await page.getByRole('button', { name: /High risk \(attack\)/ }).click();
  await capture('scenario', 10);
  await page.getByRole('button', { name: 'Simulate the attack', exact: true }).click();
  await page.waitForTimeout(1000);
  await capture('risk-result', 12);
  const openAlert = page.getByRole('button', { name: /Open alert/i }).first();
  if (await openAlert.count()) {
    await openAlert.click();
    await page.waitForTimeout(1000);
    await capture('evidence', 14);
  } else {
    await page.goto('http://127.0.0.1:5173/simulate/alerts', { waitUntil: 'domcontentloaded' });
    await capture('alerts', 12);
    const link = page.locator('a[href^="/simulate/alerts/"]').first();
    if (await link.count()) {
      await link.click();
      await capture('evidence', 14);
    }
  }
  await page.goto('http://127.0.0.1:5173/simulate/dashboard', { waitUntil: 'domcontentloaded' });
  await capture('updated-dashboard', 10);
  await browser.close();
  console.log('Saved', number, 'real browser frames.');
})().catch(error => { console.error(error); process.exit(1); });
