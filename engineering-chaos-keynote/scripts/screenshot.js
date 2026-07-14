const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({
    executablePath: '/usr/local/bin/google-chrome',
    args: ['--no-sandbox']
  });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('http://localhost:8080/index.html', { waitUntil: 'networkidle' });
  await page.waitForTimeout(800);

  const total = await page.evaluate(() => document.querySelectorAll('.slides > section').length);
  console.log('Total slides:', total);

  const outDir = path.join(__dirname, '..', 'shots');
  require('fs').mkdirSync(outDir, { recursive: true });

  for (let i = 0; i < total; i++) {
    await page.evaluate((idx) => { Reveal.slide(idx); }, i);
    await page.waitForTimeout(650);
    // Show all fragments for screenshot completeness
    await page.evaluate(() => {
      document.querySelectorAll('.slides section.present .fragment').forEach(f => f.classList.add('visible'));
    });
    await page.waitForTimeout(1700);
    const fname = path.join(outDir, `slide-${String(i + 1).padStart(2, '0')}.png`);
    await page.screenshot({ path: fname });
    console.log('Captured', fname);
  }

  await browser.close();
})();
