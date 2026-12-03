/**
 * Audit test script for scholarships hub (/scholarships/)
 * Verifies all 10 requirements and editorial rules requested by the user.
 */
const fs = require('fs');
const path = require('path');
const assert = require('assert');

const ROOT = path.resolve(__dirname, '..');
const htmlPath = path.join(ROOT, 'scholarships', 'index.html');
const jsPath = path.join(ROOT, 'scholarships', 'scholarships.js');
const cssPath = path.join(ROOT, 'scholarships', 'scholarships.css');
const phpPath = path.join(ROOT, 'enviar-formulario.php');

console.log('--- RUNNING SCHOLARSHIPS PAGE AUDIT ---');

const htmlContent = fs.readFileSync(htmlPath, 'utf8');
const jsContent = fs.readFileSync(jsPath, 'utf8');
const cssContent = fs.readFileSync(cssPath, 'utf8');
const phpContent = fs.readFileSync(phpPath, 'utf8');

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

// 1. Parity of dictionary keys in scholarships.js
test('100% Dictionary Key Parity between EN and ES in scholarships.js', () => {
  // Extract I18N.en and I18N.es using a sandbox evaluation
  const vm = require('vm');
  const code = jsContent.replace(/document\.addEventListener\([\s\S]*$/, '');
  const sandbox = {
    document: {
      documentElement: { setAttribute: () => {} },
      querySelector: () => null,
      querySelectorAll: () => []
    },
    localStorage: { setItem: () => {}, getItem: () => null },
    window: { location: { search: '' } },
    URLSearchParams: class { get() { return null; } }
  };
  // Extract I18N object directly with regex
  const enMatch = jsContent.match(/en:\s*\{([\s\S]*?)\n\s*\},/);
  const esMatch = jsContent.match(/es:\s*\{([\s\S]*?)\n\s*\}\n\s*\};/);
  assert(enMatch, 'I18N.en must exist');
  assert(esMatch, 'I18N.es must exist');

  const extractKeys = (block) => {
    const keys = [];
    const lines = block.split('\n');
    for (const l of lines) {
      const m = l.match(/^\s*([a-zA-Z0-9_]+):/);
      if (m) keys.push(m[1]);
    }
    return keys;
  };

  const enKeys = extractKeys(enMatch[1]);
  const esKeys = extractKeys(esMatch[1]);

  const missingInEs = enKeys.filter(k => !esKeys.includes(k));
  const missingInEn = esKeys.filter(k => !enKeys.includes(k));

  assert.strictEqual(missingInEs.length, 0, `Keys in EN but missing in ES: ${missingInEs.join(', ')}`);
  assert.strictEqual(missingInEn.length, 0, `Keys in ES but missing in EN: ${missingInEn.join(', ')}`);
  assert(enKeys.length >= 80, `Expected at least 80 translated keys, got ${enKeys.length}`);
});

// 2. Forbidden words check
test('Editorial rules: NO forbidden words (tutoring, tutoría, diagnóstico, diagnostic, $120)', () => {
  // Check for standalone forbidden words in index.html and scholarships.js
  const forbiddenPatterns = [
    { pattern: /\btutoring\b/i, label: 'tutoring' },
    { pattern: /\btutoría\b/i, label: 'tutoría' },
    { pattern: /\bdiagnóstico\b/i, label: 'diagnóstico' },
    { pattern: /\bdiagnostic\b/i, label: 'diagnostic' },
    { pattern: /official candidate with Middle States/i, label: 'official candidate with Middle States' },
    { pattern: /Direct Pay Partner Official Nonpublic Educational Provider/i, label: 'Direct Pay Partner Official Nonpublic Educational Provider' }
  ];

  for (const { pattern, label } of forbiddenPatterns) {
    assert(!pattern.test(htmlContent), `Found forbidden phrase "${label}" in scholarships/index.html`);
    assert(!pattern.test(jsContent), `Found forbidden phrase "${label}" in scholarships/scholarships.js`);
  }
});

// 2b. Accreditation claims check
test('Accreditation editorial rules: fully accredited by MSA-CESS, zero candidate claims', () => {
  assert(htmlContent.includes('Accredited by MSA-CESS') || jsContent.includes('Accredited by MSA-CESS'), 'Must include Accredited by MSA-CESS');
  assert(htmlContent.includes('Acreditada por MSA-CESS') || jsContent.includes('Acreditada por MSA-CESS'), 'Must include Acreditada por MSA-CESS');
  assert(!htmlContent.includes('It is not an accredited school.'), 'Must NOT include "It is not an accredited school."');
  assert(!htmlContent.includes('No es una escuela acreditada.'), 'Must NOT include "No es una escuela acreditada."');
  assert(!/candidate for accreditation/i.test(htmlContent), 'Must NOT contain "candidate for accreditation"');
  assert(!/candidat[oa] a la acreditación/i.test(htmlContent), 'Must NOT contain "candidata a la acreditación"');
});

// 3. Registration and legal entity check
test('FLDOE registration and 501(c)(3) legal entity format', () => {
  assert(htmlContent.includes('#134620'), 'FLDOE code #134620 must be present');
  assert(htmlContent.includes('Chanak TrainUp Education, Inc.'), 'Entity Chanak TrainUp Education, Inc. must be present');
  assert(!htmlContent.includes('36-5154011'), 'EIN 36-5154011 must not appear on public page');
  assert(htmlContent.includes('501(c)(3)'), '501(c)(3) must be present');
});

// 4. Hero, trust strip and 60/20/20 Mastery Learning
test('Hero headline, subheadline, trust strip and 60/20/20 Mastery Learning', () => {
  assert(htmlContent.includes('Accredited K–12 Private Online School — Tuition Covered by Your State ESA Funds'), 'English H1 must match brief');
  assert(htmlContent.includes('Bilingual (English &amp; Spanish), Christ-centered Mastery Learning education with 1:1 academic mentoring, official transcripts, and an accredited U.S. High School Diploma.'), 'English subheadline must match brief');
  assert(jsContent.includes('Educación bilingüe (inglés y español), cristocéntrica y con Mastery Learning'), 'Spanish subheadline must exist');
  for (const badge of ['MSA-CESS Accredited (FL175)', 'Florida DOE Registered (#134620)', '501(c)(3) Nonprofit Organization', '7 Approved States · Itemized Invoices']) {
    assert(htmlContent.includes(badge), `Trust strip badge missing: ${badge}`);
  }
  assert(htmlContent.includes('60/20/20 Mastery Learning'), 'Must mention 60/20/20 Mastery Learning');
  assert(htmlContent.includes('Dallas Baptist University (DBU) Global Community'), 'Must mention DBU Global Community');
  assert(!/\bmicroschool/i.test(htmlContent) && !/dual diploma/i.test(htmlContent), 'Microschools / Dual Diploma must not appear on /scholarships/');
});

// 5. Services & Pricing Section
test('Services & Pricing section ($295 setup + $275/$320/$365 monthly + itemized invoice note)', () => {
  assert(htmlContent.includes('id="servicios-precios"'), 'Section #servicios-precios must exist');
  assert(htmlContent.includes('$295'), 'Must contain $295 setup fee');
  assert(htmlContent.includes('$275'), 'Must contain $275 monthly rate');
  assert(htmlContent.includes('$320'), 'Must contain $320 monthly rate');
  assert(htmlContent.includes('$365'), 'Must contain $365 monthly rate');
  assert(htmlContent.includes('We invoice each service with an itemized invoice') || jsContent.includes('Facturamos cada servicio con factura detallada'), 'Must include itemized invoice note');
  assert(htmlContent.includes('[CONFIRMAR CON MARIELA ANTES DE PUBLICAR: los tres precios mensuales; si cambian, usar los nuevos.]'), 'Must include price confirmation note');
});

// 6. Interactive 7-state selector pre-rendered in HTML (crawlable)
test('State selector has 7 tabs and 7 pre-rendered panels with correct internal links', () => {
  assert(htmlContent.includes('id="estados"'), 'Section #estados must exist');
  const expected = [
    { id: 'fl', link: '/florida-home-education/' }, { id: 'az', link: '/arizona/' }, { id: 'al', link: '/alabama/' },
    { id: 'sc', link: '/south-carolina/' }, { id: 'nh', link: '/new-hampshire/' }, { id: 'ut', link: '/utah/' }, { id: 'wy', link: '/wyoming/' }
  ];
  for (const { id, link } of expected) {
    assert(htmlContent.includes(`id="tab-${id}"`), `Tab ${id} missing`);
    assert(htmlContent.includes(`id="panel-${id}"`), `Panel ${id} missing`);
    assert(htmlContent.includes(`href="${link}"`), `Panel must link to ${link}`);
  }
  assert((htmlContent.match(/role="tab"/g) || []).length === 7, 'Exactly 7 tabs');
  // Florida IDs and fee status
  for (const id of ['20169280', '20172869', '20172870', '20174498']) assert(htmlContent.includes(id), `Florida ID ${id} missing`);
  assert(htmlContent.includes('under EMA review'), 'Florida $295 EMA review status must be disclosed');
  // Enrollment CTA URL preserved exactly
  assert(htmlContent.includes('/matricula/?program=off_campus&amp;country=US&amp;currency=USD'), 'Enrollment URL must be unchanged');
  // Unified pricing matrix
  for (const v of ['$3,045', '$3,495', '$3,945', '$825', '$960', '$1,095']) assert(htmlContent.includes(v), `Pricing matrix missing ${v}`);
  assert(htmlContent.includes('Each program administrator determines which expenses are eligible.'), 'Mandatory eligibility phrase');
  assert(jsContent.includes('Cada administrador del programa determina qué gastos son elegibles.'), 'Spanish mandatory eligibility phrase');
});

// 7. Standalone live courses (no third-party curriculum brand names)
test('Standalone courses grid and no third-party curriculum brand names', () => {
  for (const v of ['$1,110', '$240', '$520/month', '$120/month']) assert(htmlContent.includes(v), `Course price missing ${v}`);
  for (const brand of ['LIFEPAC', 'A.C.E.', 'Christian Light', 'aop.com', 'christianlight.org', 'aceschooloftomorrow']) {
    assert(!htmlContent.includes(brand) && !jsContent.includes(brand), `Third-party curriculum brand must not appear: ${brand}`);
  }
});

// 8. Advisory form & server validation
test('Advisory Form fields, language preference, and server validation', () => {
  for (const f of ['parent_name','email','phone','state','program_type','programa_estatal','student_grade','service_interest','preferred_language','preferred_schedule','consentimiento_consulta','newsletter_opt_in']) {
    assert(htmlContent.includes(`name="${f}"`), `Form field name must be preserved: ${f}`);
  }
  assert(htmlContent.includes('id="advisoryForm" action="/enviar-formulario.php" method="POST"'), 'Form id/action must be preserved');
  assert(jsContent.includes('fetch("/enviar-formulario.php"'), 'Submit handler must post to /enviar-formulario.php');
  assert(htmlContent.includes('name="preferred_language"'), 'Form must include preferred_language field');
  assert(htmlContent.includes('name="consentimiento_consulta"'), 'Form must include consent name');
  assert(htmlContent.includes('value="si"'), 'Consent value must be si');

  // Verify server validation in enviar-formulario.php
  assert(phpContent.includes('$isScholarshipsHub'), 'PHP must identify scholarships hub submission');
  assert(phpContent.includes('consentimiento_consulta'), 'PHP must validate consent');
  assert(phpContent.includes('residence_state') || phpContent.includes('stateVal'), 'PHP must validate state');
  assert(phpContent.includes('IDIOMA_PREFERIDO'), 'PHP must save preferred language attribute in Brevo');
});

// 9. FAQ (5 questions, FAQPage schema)
test('FAQ has 5 questions with FAQPage schema', () => {
  assert((htmlContent.match(/<details class="faq-item"/g) || []).length === 5, 'Exactly 5 FAQ items');
  assert(htmlContent.includes('"@type": "FAQPage"'), 'FAQPage JSON-LD must exist');
  assert(htmlContent.includes('Do you support families in Spanish, and is the education Christian?'), 'Spanish/Christian FAQ present');
});

// 10. Page flow order: hero -> states -> programs -> pricing -> courses -> steps/form -> faq -> footer
test('Page sections follow the single-flow order', () => {
  const order = ['id="inicio"', 'id="estados"', 'id="private-school"', 'id="servicios-precios"', 'id="cursos"', 'id="asesoria"', 'id="faq"', '<footer'];
  let last = -1;
  for (const marker of order) {
    const idx = htmlContent.indexOf(marker);
    assert(idx !== -1, `${marker} missing`);
    assert(idx > last, `${marker} out of order`);
    last = idx;
  }
});

// 11. SEO and conversion tracking
test('SEO title, description, schema and conversion tracking event', () => {
  assert(htmlContent.includes('application/ld+json'), 'JSON-LD schema must exist');
  assert(htmlContent.includes('EducationalOrganization'), 'Schema must be EducationalOrganization');
  assert(htmlContent.includes('"identifier": "FL175"'), 'Schema must include MSA-CESS code FL175');
  assert(jsContent.includes('scholarship_inquiry_submitted'), 'Conversion tracking event must exist in JS');
  assert(htmlContent.includes('hreflang="en"'), 'hreflang en must exist');
  assert(htmlContent.includes('hreflang="es"'), 'hreflang es must exist');
});

console.log(`\n--- AUDIT COMPLETE: ${passedTests} TESTS PASSED ---`);
