import assert from 'node:assert/strict';
import { readFileSync, mkdirSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright-core';

const project = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const screenshotDir = path.join(project, 'angular-client/test-results/screenshots');
mkdirSync(screenshotDir, { recursive: true });
const credentials = Object.fromEntries(
  readFileSync(path.join(project, '.env'), 'utf8')
    .trim().split('\n').map(line => line.trim().split(/=(.*)/s).slice(0, 2)),
);
const root = 'http://127.0.0.1:4200';
const executablePath = process.env.CHROME_EXECUTABLE_PATH ||
  (process.platform === 'darwin' ? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' : '/usr/bin/google-chrome');
const browser = await chromium.launch({
  headless: true, executablePath,
  args: ['--no-first-run', '--disable-gpu', '--disable-dev-shm-usage'],
});

async function signIn(username, password, label) {
  const context = await browser.newContext({
    viewport: { width: 1440, height: 960 }, reducedMotion: 'reduce',
  });
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto(root, { waitUntil: 'domcontentloaded', timeout: 30000 });
  await page.locator('#username').waitFor({ timeout: 30000 });
  if (label === 'viewer') {
    await page.screenshot({ path: path.join(screenshotDir, 'step15-keycloak-login.png') });
  }
  await page.locator('#username').fill(username);
  await page.locator('#password').fill(password);
  await page.locator('#kc-login').click();
  try {
    await page.locator('.page-heading h1').waitFor({ timeout: 30000 });
  } catch (error) {
    console.error('Login failed at route:', page.url().split('?')[0]);
    console.error('Visible UI:', (await page.locator('body').innerText()).slice(0, 550));
    throw error;
  }
  await page.locator('.metric-card strong').first().waitFor({ timeout: 15000 });
  await page.waitForFunction(() => document.querySelectorAll('.name-cell').length >= 2, undefined, { timeout: 25000 });
  assert.equal(errors.length, 0, 'Unexpected Angular client JS errors');
  return { context, page };
}

try {
  const viewer = await signIn('student.user', credentials.SECURITY_LAB_USER_PASSWORD, 'viewer');
  assert.match(await viewer.page.locator('.page-heading h1').innerText(), /Bonjour/);
  assert.equal(await viewer.page.getByRole('link', { name: 'Administration' }).count(), 0);
  await viewer.page.screenshot({
    path: path.join(screenshotDir, 'step15-viewer-dashboard.png'),
    fullPage: true, animations: 'disabled',
  });
  console.log('PASS VIEWER authenticates through Keycloak and loads Spring APIs');

  await viewer.page.goto(root + '/admin', { waitUntil: 'domcontentloaded' });
  await viewer.page.getByRole('heading', { name: 'Accès refusé' }).waitFor({ timeout: 20000 });
  console.log('PASS VIEWER denied Angular admin route');
  await viewer.context.close();

  const admin = await signIn('student.admin', credentials.SECURITY_LAB_ADMIN_PASSWORD, 'admin');
  await admin.page.getByRole('link', { name: 'Administration' }).click();
  await admin.page.getByRole('heading', { name: 'Gérer les ressources' }).waitFor({ timeout: 10000 });
  const testCustomerName = 'Playwright ENSET Client ' + Date.now().toString(36);
  await admin.page.getByLabel('Nom complet').fill(testCustomerName);
  await admin.page.getByLabel('Ville').fill('Casablanca');
  await admin.page.getByRole('button', { name: /Créer le client/ }).click();
  await admin.page.getByRole('status').filter({ hasText: 'créé avec succès' }).waitFor({ timeout: 15000 });
  console.log('PASS ADMIN creates protected customer via JWT and Gateway');

  await admin.page.getByLabel('Nom du produit').fill('Playwright Demo Product');
  await admin.page.getByLabel('Prix (DH)').fill('149.99');
  await admin.page.getByRole('button', { name: /Créer le produit/ }).click();
  await admin.page.getByRole('status').filter({ hasText: 'Produit « Playwright Demo Product » créé avec succès' }).waitFor({ timeout: 15000 });
  console.log('PASS ADMIN creates protected product via JWT and Gateway');
  await admin.page.screenshot({
    path: path.join(screenshotDir, 'step15-admin-creation.png'),
    fullPage: true, animations: 'disabled',
  });

  await admin.page.goto(root);
  await admin.page.locator('.name-cell').filter({ hasText: testCustomerName }).first().waitFor({ timeout: 15000 });
  await admin.page.setViewportSize({ width: 390, height: 844 });
  await admin.page.screenshot({
    path: path.join(screenshotDir, 'step15-mobile-dashboard.png'),
    fullPage: true, animations: 'disabled',
  });
  console.log('PASS responsive mobile view and persisted in-memory API data');

  await admin.page.setViewportSize({ width: 1440, height: 960 });
  await admin.page.getByRole('button', { name: 'Se déconnecter' }).click();
  await admin.page.waitForTimeout(1600);
  await admin.page.locator('#username').waitFor({ timeout: 15000 });
  assert.match(admin.page.url(), /\/realms\/security-lab\/protocol\/openid-connect\/auth/);
  await admin.page.screenshot({
    path: path.join(screenshotDir, 'step16-logout-login-required.png'),
    animations: 'disabled',
  });
  console.log('PASS Keycloak logout invalidates browser session and returns to sign-in');
  await admin.context.close();

  console.log('ANGULAR_KEYCLOAK_PLAYWRIGHT_E2E_SUCCESS');
} finally {
  await browser.close();
}
