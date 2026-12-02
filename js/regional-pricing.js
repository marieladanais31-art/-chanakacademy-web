/**
 * js/regional-pricing.js
 * CATÁLOGO ÚNICO DE PRECIOS — única fuente de verdad del sitio.
 *
 * REGLA DEL PROYECTO: aquí solo entran importes CONFIRMADOS por dirección,
 * documentados en un PDF oficial o en la configuración de pago. Si un importe
 * no está confirmado, su bloque lleva status:'on_request' y la web muestra
 * "Solicitar plan de colegiatura" en lugar de una cifra. Nunca se inventa un precio.
 *
 * Fuentes de los importes publicados:
 *  - ES Dual Diploma ....... Chanak_Dual_Diploma_Espana_2026-27.pdf (pág. 11)
 *  - MX Dual Diploma ....... Chanak_Dual_Diploma_Mexico_2026-27_PROPUESTA.pdf (pág. 8)
 *  - Diagnóstico 50 € ...... landing /diagnostico/ + Stripe
 *  - ES alta Dual Diploma .. assets/site-config.js (evaluación 35 € · matrícula 210 €)
 *  - ES alta Off-Campus ... matrícula 180 € + primera mensualidad (confirmado por
 *                            dirección el 2026-09-18; sustituye al «desde 250 €» de la home)
 *  - UAE / Dubái ........... _private/commercial-pricing.php
 *
 * Pendientes de aprobación de dirección: la mensualidad de Off-Campus en México,
 * Panamá e Internacional (España 70 € y EE. UU. sí están aprobadas),
 * Dual Diploma US / PA / Internacional, y los productos modulares.
 *
 * El enlace al SIS NO se toca desde aquí: buildSisEnrollmentUrl() conserva
 * exactamente los mismos parámetros que ya estaban en producción.
 */

window.SUPPORTED_REGIONS = {
  ES: {
    code: 'ES',
    name: 'España / Europa',
    shortName: 'España',
    nameEn: 'Spain / Europe',
    shortNameEn: 'Spain',
    flag: '🇪🇸',
    currency: 'EUR',
    symbol: '€',
    locale: 'es-ES',
    phonePrefix: '+34'
  },
  MX: {
    code: 'MX',
    name: 'México',
    shortName: 'México',
    nameEn: 'Mexico',
    shortNameEn: 'Mexico',
    flag: '🇲🇽',
    // currency = lo que se envía al SIS. NO se cambia: el SIS ya espera USD.
    // displayCurrency = lo único que ve la familia. México publica en pesos.
    currency: 'USD',
    displayCurrency: 'MXN',
    symbol: '$',
    locale: 'es-MX',
    phonePrefix: '+52'
  },
  PA: {
    code: 'PA',
    name: 'Panamá',
    shortName: 'Panamá',
    nameEn: 'Panama',
    shortNameEn: 'Panama',
    flag: '🇵🇦',
    currency: 'USD',
    symbol: '$',
    locale: 'es-PA',
    phonePrefix: '+507'
  },
  US: {
    code: 'US',
    name: 'Estados Unidos',
    shortName: 'Estados Unidos',
    nameEn: 'United States',
    shortNameEn: 'United States',
    flag: '🇺🇸',
    currency: 'USD',
    symbol: '$',
    locale: 'en-US',
    phonePrefix: '+1'
  },
  GLOBAL: {
    code: 'GLOBAL',
    name: 'Internacional',
    shortName: 'Internacional',
    nameEn: 'International',
    shortNameEn: 'International',
    flag: '🌐',
    currency: 'USD',
    symbol: '$',
    locale: 'es',
    phonePrefix: '+1'
  }
};

/** Texto único que se muestra cuando un precio no está aprobado todavía. */
window.CHANAK_PRICE_ON_REQUEST = {
  es: 'Plan de colegiatura personalizado',
  en: 'Personalized tuition plan'
};

/**
 * Enlace Chanak por país (dado por dirección 2026-09-19). Es el punto de
 * contacto que se muestra en Off-Campus y Dual Diploma; NO es "representante
 * legal" de ninguna entidad — las únicas entidades legales del proyecto son
 * Chanak Academy (Florida, FLDOE #134620) y Asociación EducaFe (España, NIF
 * G19357789). Un país sin entrada aquí simplemente no muestra el bloque.
 */
window.CHANAK_CONTACTS = {
  US: { name: 'Karen Pujols' },
  MX: { name: 'Karen Vidal' },
  ES: { name: 'Elias Vidal' },
  PA: { name: 'Mariela Andrade' }
};

/**
 * MATRIZ 2026-2027 (aplicada el 2026-11-16 por indicación de dirección).
 * Full Enrollment · Guided Virtual School: mismo precio nominal en USD en TODOS los países.
 * La matrícula anual se cobra UNA vez por estudiante y curso (no se duplica al pagar por trimestre o año).
 * Estas cifras se muestran en /tarifas/ y /en/tuition/ (HTML estático generado por tools/build_site.py):
 * si cambian aquí, hay que cambiarlas también en PRICING de ese script y volver a generar.
 * Las equivalencias en moneda local NO aprobadas no se publican. Única aprobada: US$80 = 70 € (Homeschool Guiado, España).
 */
window.CHANAK_FULL_ENROLLMENT = (function () {
  var cat = window.CHANAK_CATALOG && window.CHANAK_CATALOG.offCampus;
  if (cat && cat.viaB && Array.isArray(cat.viaB.tiers)) {
    return {
      cycle: '2026-2027',
      currency: 'USD',
      enrollmentFee: cat.viaB.setupFeeUsd,
      installments: cat.viaB.monthsPerYear,
      tiers: cat.viaB.tiers.map(function (t) {
        return {
          key: t.band === 'K–5' ? 'k5' : (t.band === '6–8' ? 'g68' : 'g912'),
          grades: t.band,
          monthly: t.monthlyUsd,
          quarterly: t.quarterlyUsd,
          annualTuition: t.annualTuitionUsd,
          totalYear: t.annualTotalUsd
        };
      }),
      guidedHomeschoolSpain: { usdMonthly: 80, eurMonthly: 70, eurEnrollmentFee: 180 }
    };
  }
  return {
    cycle: '2026-2027', currency: 'USD', enrollmentFee: 295, installments: 10,
    tiers: [
      { key: 'k5',  grades: 'K–5',  monthly: 275, quarterly: 825,  annualTuition: 2750, totalYear: 3045 },
      { key: 'g68', grades: '6–8',  monthly: 320, quarterly: 960,  annualTuition: 3200, totalYear: 3495 },
      { key: 'g912', grades: '9–12', monthly: 365, quarterly: 1095, annualTuition: 3650, totalYear: 3945 }
    ],
    guidedHomeschoolSpain: { usdMonthly: 80, eurMonthly: 70, eurEnrollmentFee: 180 }
  };
})();
window.CHANAK_ENROLLMENT_POLICY = {
  version: '2026-11-16',
  es: { label: 'Matrícula anual (incluye diagnóstico académico, PEI e inducción)', text: 'La matrícula anual incluye el diagnóstico académico inicial, la elaboración del Plan Educativo Individualizado (PEI) y la inducción de incorporación. Una vez abonada, no se devuelve, salvo los derechos de desistimiento, cancelación, reembolso u otros derechos irrenunciables que establezca la legislación aplicable.' },
  en: { label: 'Annual Enrollment Fee (includes academic diagnostic assessment, Individualized Education Plan and onboarding/orientation)', text: 'The annual enrollment fee includes the initial academic assessment, the Individualized Education Plan (IEP/PEI), and student/family onboarding. Once paid, the fee is non-refundable, except where applicable law grants mandatory withdrawal, cancellation, refund, or other non-waivable rights.' }
};

window.CHANAK_PRICING = {
  updated: '2026-09-18',
  cycle: '2026-2027',

  markets: {

    /* ---------------------------------------------------------------- ES */
    ES: {
      currency: 'EUR',
      symbol: '€',

      diagnostic: {
        status: 'published',
        title: 'Diagnóstico Académico',
        price: '50 €',
        description: 'Evaluación completa de nivel (149 preguntas) y propuesta de programa. Servicio independiente para familias que aún no han elegido programa.'
      },

      off_campus: {
        status: 'published',
        title: 'Off-Campus · Escuela completa K-12 a distancia',
        enrollmentFee: '180 €',
        enrollmentIncludes: 'Incluye diagnóstico académico y Plan Educativo Individualizado (PEI).',
        installments: 'mensual',
        includes: 'Revisión y orientación del mentor con la familia (1 hora al mes) · Acceso a plataforma LMS y SIS · Plan Educativo Individualizado (PEI)',
        note: 'Al formalizar se abonan 250 €: matrícula de 180 € más la primera mensualidad de 70 €.',
        tiers: [
          { key: 'elementary', title: 'Primaria (K-5)', monthly: '70 €/mes', description: 'Currículo estadounidense K-5 con Plan Educativo Individualizado y seguimiento en el SIS.' },
          { key: 'middle_high', title: 'Secundaria y Bachillerato (6-12)', monthly: '70 €/mes', description: 'Currículo estadounidense completo, créditos y expediente emitidos por Chanak, colegio registrado en Florida (FLDOE #134620).' }
        ],
        footnote: 'Mensualidad única para todos los niveles. Libros y material curricular no incluidos; adquiridos directamente por los padres. Coste orientativo para España/Europa con distribuidor oficial CEE: A.C.E. 700–880 €/año en grados 1–4 y 530–680 €/año en grados 5–12 (kit ABCs lectoescritura: 690–760 € al incluir manuales maestros y Score Keys); o alternativas cristocéntricas como Christian Light (CLE) 360–400 €/año (lectura 165 €) o LIFEPAC 405–455 €/año (lectura 100 €). Calcular siempre gastos de envío adicionales según destino.',
        en: {
          enrollmentIncludes: 'Includes the academic diagnostic and the Individualized Education Plan (IEP/PEI).',
          installments: '',
          includes: 'Monthly mentor review and guidance with the family (1 hour per month) · LMS and SIS platform access · Individualized Education Plan (IEP/PEI)',
          note: 'At enrollment, €250 is due: the €180 enrollment fee plus the first monthly payment of €70.',
          tiers: [
            { key: 'elementary', title: 'Elementary (K-5)', monthly: '€70', description: 'U.S. K-5 curriculum with an Individualized Education Plan and progress tracking in the SIS.' },
            { key: 'middle_high', title: 'Middle and High School (6-12)', monthly: '€70', description: 'Full U.S. curriculum, credits and transcript issued by Chanak, a Florida-registered school (FLDOE #134620).' }
          ],
          footnote: 'One single monthly fee for all levels. Books and curriculum materials are not included; they are purchased directly by parents. Approximate cost for Spain/Europe through the official CEE distributor: A.C.E. €700–880/year in grades 1–4 and €530–680/year in grades 5–12 (ABCs literacy kit: €690–760 when teacher manuals and Score Keys are included); or Christ-centered alternatives such as Christian Light (CLE) €360–400/year (reading €165) or LIFEPAC €405–455/year (reading €100). Always add shipping costs according to destination.'
        },
      },

      dual_diploma: {
        status: 'published',
        title: 'Chanak Dual Diploma · Bachillerato y FP',
        assessmentFee: '35 €',
        assessmentLabel: 'Examen diagnóstico de inglés',
        enrollmentFee: '210 €',
        installments: '10 mensualidades',
        includes: '1 hora semanal de Inglés académico en vivo · 1 hora semanal de Life Skills & Leadership en vivo · 3 horas de trabajo individual en plataforma o módulos a elección · Compatible con Bachillerato y FP · Mentoría · LMS y SIS · transcript oficial',
        routes: [
          { key: 'r4', title: 'Ruta 4 años', level: '3.º ESO · Grade 9', hours: '3-5 h/sem', monthly: '110 €', totalFirstYear: '1.310 €' },
          { key: 'r3', title: 'Ruta 3 años', level: '4.º ESO · Grade 10', hours: '3-5 h/sem', monthly: '129 €', totalFirstYear: '1.500 €' },
          { key: 'r2', title: 'Ruta 2 años', level: '1.º Bach · Grade 11', hours: '3-5 h/sem', monthly: '148 €', totalFirstYear: '1.690 €' },
          { key: 'r1', title: 'Ruta intensiva', level: '2.º Bach · Grade 12', hours: '3-5 h/sem', monthly: '167 €', totalFirstYear: '1.880 €' }
        ],
        footnote: 'La mensualidad se fija al entrar y se mantiene hasta terminar la ruta. El total del primer año incluye matrícula y diez mensualidades; el examen diagnóstico va aparte.'
      }
    },

    /* ---------------------------------------------------------------- MX */
    /* Tarifa publicada en pesos mexicanos por decisión de dirección (2026-09-18).
       Actualizada con tarifas aprobadas de Dual Diploma y Homeschool. */
    MX: {
      currency: 'MXN',
      symbol: '$',

      diagnostic: {
        status: 'published',
        title: 'Evaluación académica',
        price: '$850 MXN',
        description: 'Revisión de expediente y recomendación inicial.'
      },

      off_campus: {
        status: 'published',
        title: 'Off-Campus · Escuela completa K-12 a distancia',
        enrollmentFee: '$4,500 MXN',
        enrollmentIncludes: 'Incluye diagnóstico académico y Plan Educativo Individualizado (PEI).',
        installments: 'mensual',
        includes: 'Revisión y orientación del mentor con la familia (1 hora al mes) · Acceso a plataforma LMS y SIS · Plan Educativo Individualizado (PEI)',
        note: 'Al formalizar se abonan $8,000 MXN: matrícula de $4,500 MXN más la primera mensualidad de $3,500 MXN.',
        tiers: [
          { key: 'elementary', title: 'Primaria (K-5)', monthly: '$3,500 MXN/mes', description: 'Currículo estadounidense K-5 con acompañamiento bilingüe y seguimiento en el SIS.' },
          { key: 'middle_high', title: 'Secundaria y Preparatoria (6-12)', monthly: '$3,500 MXN/mes', description: 'Créditos oficiales de High School y transcript emitido por Chanak.' }
        ],
        footnote: 'Mensualidad única para todos los niveles. Material y currículo no incluidos; adquiridos directamente por los padres de editoriales en EE. UU. Precios orientativos de referencia: AOP LIFEPAC (~$45–$50 USD por materia o $440–$485 USD año completo), Christian Light Education / CLE (~$55 USD por materia o $390–$430 USD año completo con guías) o A.C.E. ($320–$390 USD/año secundaria y $460–$530 USD/año primaria). Calcular siempre gastos de envío según destino.',
        en: {
          enrollmentIncludes: 'Includes the academic diagnostic and the Individualized Education Plan (IEP/PEI).',
          installments: '',
          includes: 'Monthly mentor review and guidance with the family (1 hour per month) · LMS and SIS platform access · Individualized Education Plan (IEP/PEI)',
          note: 'At enrollment, $8,000 MXN is due: the $4,500 MXN enrollment fee plus the first monthly payment of $3,500 MXN.',
          tiers: [
            { key: 'elementary', title: 'Elementary (K-5)', monthly: '$3,500 MXN', description: 'U.S. K-5 curriculum with bilingual support and progress tracking in the SIS.' },
            { key: 'middle_high', title: 'Middle and High School (6-12)', monthly: '$3,500 MXN', description: 'Official High School credits and a transcript issued by Chanak.' }
          ],
          footnote: 'One single monthly fee for all levels. Materials and curriculum are not included; parents buy them directly from U.S. publishers. Approximate reference prices: AOP LIFEPAC (~$45–$50 USD per subject or $440–$485 USD for a full year), Christian Light Education / CLE (~$55 USD per subject or $390–$430 USD for a full year with guides) or A.C.E. ($320–$390 USD/year in middle and high school and $460–$530 USD/year in elementary). Always add shipping costs according to destination.'
        },
      },

      dual_diploma: {
        status: 'published',
        title: 'Chanak Dual Diploma',
        assessmentFee: '$850 MXN',
        assessmentLabel: 'Evaluación académica',
        enrollmentFee: '$4,300 MXN',
        installments: '10 mensualidades',
        includes: '1 hora semanal de Inglés académico en vivo · 1 hora semanal de Life Skills & Leadership en vivo · 3 horas de trabajo individual en plataforma o módulos a elección · Plan de Estudio · SIS · LMS · mentoría personalizada',
        routes: [
          { key: 'r4', title: 'Ruta 4 años', level: '3.º Secundaria · Grade 9', hours: '3-4 h/sem', monthly: '$3,400 MXN', totalYear: '$34,000 MXN' },
          { key: 'r3', title: 'Ruta 3 años', level: 'Inicio Prepa · Grade 10', hours: '4-5 h/sem', monthly: '$4,100 MXN', totalYear: '$41,000 MXN' },
          { key: 'r2', title: 'Ruta 2 años', level: 'Etapa avanzada · Grade 11', hours: '5-6 h/sem + Summer', monthly: '$5,800 MXN', totalYear: '$58,000 MXN' },
          { key: 'r1', title: 'Ruta acelerada', level: 'Último ciclo · Grade 12', hours: 'Plan modular + Summer', monthly: '$6,500 MXN', totalYear: '$65,000 MXN' }
        ],
        footnote: 'Tarifa México del ciclo 2026-2027 en pesos mexicanos. El total anual se calcula a 10 mensualidades; la matrícula y la evaluación académica se abonan aparte. La familia recibe el Plan de Estudio y la inversión correspondiente por escrito antes de formalizar.'
      }
    },

    /* ---------------------------------------------------------------- PA */
    PA: {
      currency: 'USD',
      symbol: '$',

      diagnostic: {
        status: 'published',
        title: 'Evaluación académica',
        price: 'US$50',
        description: 'Revisión de expediente y recomendación inicial.'
      },

      off_campus: {
        status: 'published',
        title: 'Off-Campus · Escuela completa K-12 a distancia',
        enrollmentFee: 'US$180',
        enrollmentIncludes: 'Incluye diagnóstico académico y Plan Educativo Individualizado (PEI).',
        installments: 'mensual',
        includes: 'Revisión y orientación del mentor con la familia (1 hora al mes) · Acceso a plataforma LMS y SIS · Plan Educativo Individualizado (PEI)',
        note: 'Al formalizar se abonan US$260: matrícula de US$180 más la primera mensualidad de US$80.',
        tiers: [
          { key: 'elementary', title: 'Primaria (K-5)', monthly: 'US$80/mes', description: 'Currículo estadounidense K-5 con acompañamiento bilingüe y seguimiento en el SIS.' },
          { key: 'middle_high', title: 'Secundaria y Media (6-12)', monthly: 'US$80/mes', description: 'Créditos oficiales de High School y transcript emitido por Chanak.' }
        ],
        footnote: 'Mensualidad única para todos los niveles. Material y currículo no incluidos; adquiridos directamente por la familia de las editoriales en EE. UU. Precios orientativos de referencia en EE. UU.: AOP LIFEPAC (~$45–$50 USD por materia individual o $440–$485 USD/año set completo de 5 materias), Christian Light Education / CLE (~$55 USD por materia o $390–$430 USD/año con guías de maestro) o A.C.E. ($320–$390 USD/año en secundaria y $460–$530 USD/año en primaria). Calcular siempre gastos de envío internacional según destino.',
        en: {
          enrollmentIncludes: 'Includes the academic diagnostic and the Individualized Education Plan (IEP/PEI).',
          installments: '',
          includes: 'Monthly mentor review and guidance with the family (1 hour per month) · LMS and SIS platform access · Individualized Education Plan (IEP/PEI)',
          note: 'At enrollment, US$260 is due: the US$180 enrollment fee plus the first monthly payment of US$80.',
          tiers: [
            { key: 'elementary', title: 'Elementary (K-5)', monthly: 'US$80', description: 'U.S. K-5 curriculum with bilingual support and progress tracking in the SIS.' },
            { key: 'middle_high', title: 'Middle and High School (6-12)', monthly: 'US$80', description: 'Official High School credits and a transcript issued by Chanak.' }
          ],
          footnote: 'One single monthly fee for all levels. Materials and curriculum are not included; the family buys them directly from U.S. publishers. Approximate reference prices in the U.S.: AOP LIFEPAC (~$45–$50 USD per individual subject or $440–$485 USD/year for the full 5-subject set), Christian Light Education / CLE (~$55 USD per subject or $390–$430 USD/year with teacher guides) or A.C.E. ($320–$390 USD/year in middle and high school and $460–$530 USD/year in elementary). Always add international shipping costs according to destination.'
        },
      },

      dual_diploma: {
        status: 'published',
        title: 'Chanak Dual Diploma',
        assessmentFee: 'US$50',
        assessmentLabel: 'Evaluación académica inicial',
        enrollmentFee: 'US$250',
        installments: '10 mensualidades',
        includes: '1 hora semanal de Inglés académico en vivo · 1 hora semanal de Life Skills & Leadership en vivo · 3 horas de trabajo individual en plataforma o módulos a elección · Plan de Estudio · SIS · LMS · mentoría',
        routes: [
          { key: 'from', title: 'Según grado de entrada', level: 'Grade 9 a Grade 12', hours: '3-6 h/sem', monthly: 'US$140', totalYear: 'desde US$1,400 al año' }
        ],
        footnote: 'Inversión anual desde US$1,400 según el grado de entrada. La tabla completa por ruta se entrega con el Plan de Estudio personalizado, antes de formalizar la matrícula.'
      }
    },

    /* ---------------------------------------------------------------- US */
    /* Programa Principal: U.S. K-12 Off-Campus.
       Programa Secundario: Finaliza tu High School / Adult High School Completion (desde $2,500 USD). */
    US: {
      currency: 'USD',
      symbol: '$',

      diagnostic: {
        status: 'published',
        title: 'Academic Diagnostic',
        price: '$58 USD',
        description: 'Full level assessment and personalized program recommendation.'
      },

      // PROGRAMA PRINCIPAL EN EE. UU.
      off_campus: {
        status: 'published',
        title: 'U.S. K-12 Off-Campus · Private Umbrella School',
        enrollmentFee: '$295 USD',
        enrollmentIncludes: 'Includes academic diagnostic and Individualized Education Plan (PEI).',
        installments: '10 monthly payments',
        includes: 'SIS platform (sis.chanakacademy.org) · Progress portal (portal.chanakacademy.org) · LMS · assigned mentor · virtual language-reinforcement groups',
        tiers: [
          { key: 'elementary',  title: 'Elementary (K-5)',            monthly: '$275 USD', totalYear: '$3,045 USD',
            description: 'FLDOE #134620 registration, individualized learning plan, official transcripts and bilingual family support.' },
          { key: 'middle_high', title: 'Middle School (6-8)', monthly: '$320 USD', totalYear: '$3,495 USD',
            description: 'Full U.S. college-prep curriculum, official credits, transcript issuance and counseling.' },
          { key: 'high',        title: 'High School (9-12)',          monthly: '$365 USD', totalYear: '$3,945 USD',
            description: 'Graduation track with College & Career Readiness, SAT prep and counseling.' }
        ],
        footnote: 'Annual tuition includes enrollment plus ten monthly payments. State scholarship funding is subject to approved service and student eligibility. Textbooks and curriculum materials are not included and are purchased directly by parents from U.S. publishers. Reference cost in the U.S.: AOP LIFEPAC (~$45–$50 USD per subject or $440–$485 USD/year for 5-subject boxed set with teacher guides; Grade 1 reading $108 USD); Christian Light Education / CLE (~$55 USD per subject, $277 USD/year student worktexts or $390–$430 USD/year with teacher guides; reading package $177 USD); or A.C.E. ($320–$390 USD/year in grades 5–12 and $460–$530 USD/year in grades 1–4; ABCs kit $380–$440 USD). Chanak Life Skills materials are included at no extra cost.'
      },

      // PROGRAMA SECUNDARIO: Adult High School Completion (desde $2,500 USD)
      dual_diploma: {
        status: 'published',
        title: 'Finaliza tu High School · Adult High School Completion',
        assessmentFee: '$58 USD',
        assessmentLabel: 'Evaluación diagnóstica y revisión de expediente',
        enrollmentFee: null,
        installments: 'precio único según evaluación diagnóstica',
        includes: 'Revisión individual de créditos previos · vía acelerada de un año · mentor asignado · plataforma 24/7 · diploma de High School emitido por Chanak',
        routes: [
          { key: 'adult_completion', title: 'Vía Acelerada para Adultos', level: 'Adult High School Completion', hours: '1 año · según evaluación diagnóstica', monthly: null, totalYear: 'desde $2,500 USD' }
        ],
        footnote: 'Un solo programa desde $2,500 USD, diseñado para completarse mediante una vía acelerada de un año. La duración, asignaturas requeridas y precio final dependen de la evaluación diagnóstica y la revisión del expediente previo.'
      }
    },

    /* ------------------------------------------------------------ GLOBAL */
    GLOBAL: {
      currency: 'USD',
      symbol: '$',

      diagnostic: {
        status: 'published',
        title: 'Academic Diagnostic',
        price: 'US$58',
        description: 'Full level assessment and personalized program recommendation.'
      },

      off_campus: {
        status: 'published',
        title: 'Full Enrollment · Guided Virtual School (International)',
        enrollmentFee: 'US$295',
        installments: '10 monthly / 4 quarterly / 1 annual tuition',
        includes: '3 live ELA/English sessions weekly · 1 live Life Skills session weekly · Weekly student mentoring · Approved curriculum and digital platforms · SIS records, evaluation and official transcripts',
        footnote: 'Prices in USD, the same in all countries. Annual enrollment US$295 once per student; quarterly or annual tuition alternatives available. Personalized written confirmation before payment. Guided Homeschool is a separate plan from US$80/month.',
        tiers: [
          { key: 'elementary', title: 'Full Enrollment K–5', monthly: 'US$275', quarterly: 'US$687.50', totalYear: 'US$3,045' },
          { key: 'middle', title: 'Full Enrollment 6–8', monthly: 'US$320', quarterly: 'US$800', totalYear: 'US$3,495' },
          { key: 'high', title: 'Full Enrollment 9–12', monthly: 'US$365', quarterly: 'US$912.50', totalYear: 'US$3,945' }
        ]
      },

      dual_diploma: {
        status: 'on_request',
        title: 'Chanak Dual Diploma',
        note: 'International tuition pending board approval.',
        routes: []
      }
    }
  },

  /**
   * Mercados con tarifa propia gestionada fuera del selector general.
   * Fuente: _private/commercial-pricing.php (no modificar aquí sin sincronizar).
   */
  specialMarkets: {
    UAE:   { currency: 'AED', monthly: 795,  annual: 8745,  enrollmentFee: 650, label: 'United Arab Emirates' },
    Dubai: { currency: 'AED', monthly: 1035, annual: 11385, enrollmentFee: 845, label: 'Dubai' }
  }
};

/**
 * Compatibilidad hacia atrás: js/regional-selector.js y las páginas ya
 * publicadas leen REGIONAL_PRICING_CATALOG[pais].off_campus.elementary.monthlyFee.
 * Se deriva del catálogo único para que no existan dos listas de precios.
 */
(function buildLegacyCatalog() {
  var out = {};
  var onRequest = window.CHANAK_PRICE_ON_REQUEST.es;

  Object.keys(window.CHANAK_PRICING.markets).forEach(function (code) {
    var m = window.CHANAK_PRICING.markets[code];
    var oc = m.off_campus || {};
    var dd = m.dual_diploma || {};

    function tier(key) {
      var t = (oc.tiers || []).filter(function (x) { return x.key === key; })[0] || {};
      var published = oc.status === 'published';
      return {
        title: t.title || '',
        description: t.description || '',
        enrollmentFee: published ? (oc.enrollmentFee || '') : (oc.enrollmentFee || ''),
        monthlyFee: published ? (t.monthly || onRequest) : onRequest,
        installments: published ? (oc.installments || '') : '',
        totalYear: published ? (t.totalYear || '') : '',
        onRequest: !published
      };
    }

    var firstRoute = (dd.routes || [])[0] || {};
    var ddPublished = dd.status === 'published';

    out[code] = {
      currency: m.currency,
      symbol: m.symbol,
      off_campus: {
        elementary: tier('elementary'),
        middle_high: tier('middle_high')
      },
      dual_diploma: {
        standard: {
          title: dd.title || '',
          description: dd.footnote || dd.note || '',
          enrollmentFee: ddPublished ? (dd.enrollmentFee || '') : '',
          monthlyFee: ddPublished
            ? (firstRoute.monthly ? ('desde ' + (/\/(mes|mo|month)/i.test(firstRoute.monthly) ? firstRoute.monthly : firstRoute.monthly + '/mes')) : (firstRoute.totalYear || firstRoute.totalFirstYear || onRequest))
            : onRequest,
          installments: ddPublished ? (dd.installments || '') : '',
          totalYear: ddPublished ? (firstRoute.totalFirstYear || firstRoute.totalYear || '') : '',
          onRequest: !ddPublished
        }
      }
    };
  });

  window.REGIONAL_PRICING_CATALOG = out;
})();

/**
 * Generador de URL hacia la pasarela del SIS.
 * SIN CAMBIOS respecto a producción: mismos parámetros, mismo destino.
 */
window.buildSisEnrollmentUrl = function (program, grade, countryCode) {
  var country = (countryCode || window.getCurrentCountry() || 'GLOBAL').toUpperCase();
  var region = window.SUPPORTED_REGIONS[country] || window.SUPPORTED_REGIONS.GLOBAL;
  var currency = region.currency;

  var params = new URLSearchParams({
    country: country,
    program: program || 'off_campus',
    grade: grade || 'standard',
    currency: currency,
    status: 'pending_review',
    source: 'web_main'
  });
  return 'https://sis.chanakacademy.org/matricula?' + params.toString();
};

/**
 * Resolver de dossiers informativos. Sin cambios.
 */
window.getDossierUrl = function (program, countryCode) {
  var country = (countryCode || window.getCurrentCountry() || 'ES').toLowerCase();
  var prog = (program === 'dual' || program === 'dual_diploma') ? 'dual-diploma' : 'off-campus';
  if (country === 'es') {
    return '/assets/dossiers/dossier-' + prog + '.pdf?v=202609';
  }
  return '/assets/dossiers/dossier-' + prog + '-' + country + '.pdf?v=202609';
};

