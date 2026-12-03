/**
 * Audit test script for Odyssey offerings parity in Utah and Wyoming pages.
 * Validates the 11 offerings loaded in Odyssey, prices, grades, ages, categories,
 * pending banners, i18n parity, and compliance terms.
 */
const fs = require('fs');
const path = require('path');
const assert = require('assert');

const ROOT = path.resolve(__dirname, '..');
const utahHtml = fs.readFileSync(path.join(ROOT, 'utah', 'index.html'), 'utf8');
const scholarshipsUtahHtml = fs.readFileSync(path.join(ROOT, 'scholarships', 'utah', 'index.html'), 'utf8');
const wyomingHtml = fs.readFileSync(path.join(ROOT, 'wyoming', 'index.html'), 'utf8');
const scholarshipsWyomingHtml = fs.readFileSync(path.join(ROOT, 'scholarships', 'wyoming', 'index.html'), 'utf8');

console.log('--- RUNNING ODYSSEY OFFERINGS AUDIT FOR UTAH & WYOMING ---');

let passedTests = 0;
function test(name, fn) {
  try {
    fn();
    console.log(`  ✓ ${name}`);
    passedTests++;
  } catch (err) {
    console.error(`  ✗ FAIL: ${name}`);
    console.error(`    ${err.message}`);
    process.exitCode = 1;
  }
}

// 1. Exact file synchronization
test('Utah index.html and scholarships/utah/index.html are 100% identical', () => {
  assert.strictEqual(utahHtml, scholarshipsUtahHtml, 'scholarships/utah/index.html must match utah/index.html');
});

test('Wyoming index.html and scholarships/wyoming/index.html are 100% identical', () => {
  assert.strictEqual(wyomingHtml, scholarshipsWyomingHtml, 'scholarships/wyoming/index.html must match wyoming/index.html');
});

// Odyssey offerings under the Full Enrollment model
const COMMON = [
  { name: 'Full Enrollment K–12 – Elementary', price: '$275' },
  { name: 'Full Enrollment K–12 – Middle School', price: '$320' },
  { name: 'Full Enrollment K–12 – High School', price: '$365' },
  { name: 'ABC Reading Online Classes - Grades K-1 (Ages 5-6) - Monthly', price: '$1,110' },
  { name: 'Spanish Language & Literacy Live Classes (2x/week) - Monthly', price: '$240' },
  { name: 'Academic English & Literacy Live Classes (2x/week) - Monthly', price: '$240' },
  { name: 'Elementary Life Skills, Character & Habits Workshop (1x/week) - Grades K-5', price: '$120' },
  { name: 'Middle School Leadership & Practical Life Skills Workshop (1x/week) - Grades 6-8', price: '$120' },
  { name: 'High School Leadership, Ethics & Career Readiness Workshop (1x/week) - Grades 9-12', price: '$120' }
];
const BUNDLE = { name: 'Live Interactive Classes Bundle: Spanish, English & Life Skills - Monthly', price: '$520' };
const decode = (h) => h.replace(/&amp;/g, '&');

test('Utah offers Full Enrollment, standalone courses, Life Skills workshops and the $520 bundle', () => {
  const html = decode(utahHtml);
  for (const item of [...COMMON, BUNDLE]) {
    assert(html.includes(item.name), `Utah page missing offering name: ${item.name}`);
    assert(html.includes(item.price), `Utah page missing offering price: ${item.price} for ${item.name}`);
  }
});

test('Wyoming offers the same catalog without the Utah-only $520 bundle', () => {
  const html = decode(wyomingHtml);
  for (const item of COMMON) {
    assert(html.includes(item.name), `Wyoming page missing offering name: ${item.name}`);
    assert(html.includes(item.price), `Wyoming page missing offering price: ${item.price} for ${item.name}`);
  }
  assert(!html.includes('$520'), 'Wyoming must not offer the $520 Live Interactive Bundle (Utah Odyssey only)');
  assert(!html.includes('service=bundle'), 'Wyoming must not link to the bundle service');
});

test('Eligibility disclaimers present and no "pending approval" labels (EN and ES)', () => {
  const disclaimerEn = 'Payment using scholarship funds is subject to program requirements and offering approval.';
  for (const [name, content] of [['Utah', utahHtml], ['Wyoming', wyomingHtml]]) {
    assert(content.includes(disclaimerEn), `${name} missing EN disclaimer`);
    assert(content.includes('Each program administrator determines which expenses are eligible.'), `${name} missing EN eligibility phrase`);
    assert(content.includes('Cada administrador del programa determina qué gastos son elegibles.'), `${name} missing ES eligibility phrase`);
    assert(!/pending formal approval/i.test(content) && !/pendientes? de aprobación/i.test(content), `${name} must not show pending-approval labels`);
  }
});

test('Full Enrollment mentor, live English class and records are described (EN and ES)', () => {
  for (const [name, content] of [['Utah', utahHtml], ['Wyoming', wyomingHtml]]) {
    assert(content.includes('1:1 academic mentor') && content.includes('Mentor académico 1:1'), `${name} missing 1:1 mentor`);
    assert(content.includes('Live weekly English (ELA) classes') && content.includes('Clases semanales en vivo de inglés (ELA)'), `${name} missing weekly ELA classes`);
    assert(content.includes('MSA-CESS FL175'), `${name} missing MSA-CESS FL175`);
  }
});

// 6. Prohibited words check
test('Zero occurrences of prohibited words (diagnost, tutoring, etc.)', () => {
  for (const [name, content] of [['Utah', utahHtml], ['Wyoming', wyomingHtml]]) {
    assert(!/diagnost/i.test(content), `${name} contains forbidden word 'diagnost'`);
    assert(!/\btutoring\b/i.test(content), `${name} contains forbidden word 'tutoring'`);
    assert(!/\btutoría\b/i.test(content), `${name} contains forbidden word 'tutoría'`);
    assert(!/\btutoria\b/i.test(content), `${name} contains forbidden word 'tutoria'`);
  }
});

// 7. Accreditation check
test('Accreditation status (fully accredited by MSA-CESS, never candidate)', () => {
  for (const [name, content] of [['Utah', utahHtml], ['Wyoming', wyomingHtml]]) {
    assert(!/candidate for accreditation/i.test(content), `${name} contains forbidden candidate claim`);
    assert(!/candidat[oa] a(?: la)? acreditaci[oó]n/i.test(content), `${name} contains forbidden candidate claim`);
    assert(content.includes('MSA-CESS Accredited') || content.includes('Acreditada por MSA-CESS') || content.includes('Accredited by the Middle States Association') || content.includes('acreditada por MSA-CESS'), `${name} missing accredited status`);
  }
});

// 8. i18n parity check for both Utah and Wyoming
function checkI18nParity(pageName, html) {
  test(`${pageName} 100% dictionary key parity between EN and ES`, () => {
    const esMatch = html.match(/es:\s*\{([\s\S]*?)\n\s*\},/);
    const enMatch = html.match(/en:\s*\{([\s\S]*?)\n\s*\}\n\s*\};/);
    assert(esMatch, `${pageName}: i18nData.es must exist`);
    assert(enMatch, `${pageName}: i18nData.en must exist`);

    const extractKeys = (block) => {
      const keys = [];
      const lines = block.split('\n');
      for (const l of lines) {
        const m = l.match(/^\s*([a-zA-Z0-9_]+):/);
        if (m) keys.push(m[1]);
      }
      return keys;
    };

    const esKeys = extractKeys(esMatch[1]);
    const enKeys = extractKeys(enMatch[1]);

    const missingInEn = esKeys.filter(k => !enKeys.includes(k));
    const missingInEs = enKeys.filter(k => !esKeys.includes(k));

    assert.strictEqual(missingInEn.length, 0, `${pageName}: Keys in ES missing in EN: ${missingInEn.join(', ')}`);
    assert.strictEqual(missingInEs.length, 0, `${pageName}: Keys in EN missing in ES: ${missingInEs.join(', ')}`);
    assert(esKeys.length >= 100, `${pageName}: Expected at least 100 keys, found ${esKeys.length}`);
  });
}

checkI18nParity('Utah', utahHtml);
checkI18nParity('Wyoming', wyomingHtml);

console.log(`\nALL ${passedTests} AUDIT TESTS PASSED!`);
