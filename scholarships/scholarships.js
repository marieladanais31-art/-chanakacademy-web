/**
 * Chanak International Academy · /scholarships/ landing
 * Interactive 7-state selector, bilingual switcher (EN | ES, zero reload) and the
 * advisory/itemized-invoice form (POST /enviar-formulario.php, unchanged payload).
 * English is the primary default language.
 */
(function () {
  "use strict";

  // BILINGUAL DICTIONARY (EN is primary, ES has 100% key parity)
  var I18N = {
    en: {
      page_title: "Accredited K–12 Online Private School Using State ESA Funds | Chanak International Academy",
      page_desc: "MSA-CESS accredited K–12 private online school (FLDOE #134620). Use Florida, Arizona, Alabama, South Carolina, New Hampshire, Utah or Wyoming ESA funds. Bilingual, Christ-centered Mastery Learning with itemized invoices.",
      topbar_text: "Approved provider in 7 state school-choice programs · Itemized invoices",
      topbar_fldoe: "Florida DOE Private School Code #134620 · Chanak TrainUp Education, Inc.",
      nav_sub: "State ESA &amp; School Choice Programs",
      nav_cta: "Request Itemized Invoice",
      hero_badge: "2026–2027 SCHOOL CHOICE &amp; STATE ESA FUNDS · K–12",
      hero_h1: "Accredited K–12 Private Online School — Tuition Covered by Your State ESA Funds",
      hero_lead: "Bilingual (English &amp; Spanish), Christ-centered Mastery Learning education with 1:1 academic mentoring, official transcripts, and an accredited U.S. High School Diploma.",
      trust1: "MSA-CESS Accredited (FL175)",
      trust2: "Florida DOE Registered (#134620)",
      trust3: "501(c)(3) Nonprofit Organization",
      trust4: "7 Approved States · Itemized Invoices",
      hero_cta1: "Check Your State &amp; Apply →",
      hero_cta2: "Request Itemized Invoice",
      hero_cred: "Operated by Chanak TrainUp Education, Inc. · Accredited by MSA-CESS (Institution Code FL175, Nov 6, 2026 – Jan 1, 2034) · Member of the Dallas Baptist University (DBU) Global Community.",
      sel_badge: "STEP 1 · CHOOSE YOUR STATE",
      sel_title: "Find Your State Program in One Click",
      sel_lead: "Select your state to see the approved program, the platform where you pay, and exactly how billing works.",
      sel_tablist: "Select your state",
      st_fl_name: "Florida",
      st_az_name: "Arizona",
      st_al_name: "Alabama",
      st_sc_name: "South Carolina",
      st_nh_name: "New Hampshire",
      st_ut_name: "Utah",
      st_wy_name: "Wyoming",
      lbl_platform: "Platform &amp; program",
      lbl_approved: "Approved program",
      lbl_billing: "Billing",
      lbl_note: "Good to know",
      st_fl_plat: "Step Up For Students / EMA · PEP &amp; FES-UA",
      st_fl_prog: "<strong>Home Education Support Program</strong> (Service ID: 20169280). EMA service category: Home Education Instructional Program.",
      st_fl_bill: "Monthly Tuition via EMA · Catalog Item IDs: <strong>$275/mo (K–5 · ID 20172869)</strong> | <strong>$320/mo (6–8 · ID 20169280)</strong> | <strong>$365/mo (9–12 · ID 20172870)</strong>. One-time $295 setup (Item ID: 20174498) is currently under EMA review and can be paid through EMA only if approved.",
      st_fl_note: "Designed specifically for families registered under Florida Home Education (s. 1002.41, F.S.) or the Step Up PEP/FES-UA scholarship (Service ID: 20169280). Includes monthly academic progress reports, course grade records, and curated portfolio documentation for annual Florida homeschool evaluations. Full-time private school enrollment and accredited diploma services are offered separately under private-pay agreements.",
      st_az_plat: "ClassWallet · Arizona ESA",
      st_az_prog: "<strong>Full-Time Accredited Private Online School (Full Enrollment K–12)</strong> + standalone academic courses.",
      st_az_bill: "Quarterly in advance via ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> per quarter + $295 one-time setup.",
      st_az_note: "Identical tuition for scholarship and private-pay families.",
      st_al_plat: "ClassWallet · CHOOSE Act",
      st_al_prog: "<strong>Full Enrollment K–12</strong> (Participating School track) + standalone academic courses.",
      st_al_bill: "Quarterly in advance via ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> per quarter + $295 one-time setup.",
      st_al_note: "Identical tuition for scholarship and private-pay families.",
      st_sc_plat: "ClassWallet · ESTF",
      st_sc_prog: "<strong>Full Enrollment K–12</strong> + standalone core academic courses (English, Spanish, Early Reading).",
      st_sc_bill: "Quarterly in advance via ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> per quarter + $295 one-time setup.",
      st_sc_note: "Standalone Life Skills / Leadership workshops are not available in South Carolina.",
      st_nh_plat: "ClassWallet · Education Freedom Accounts (EFA)",
      st_nh_prog: "<strong>Full Enrollment K–12</strong> + standalone core academic courses.",
      st_nh_bill: "Quarterly in advance via ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> per quarter + $295 one-time setup.",
      st_nh_note: "Identical tuition for scholarship and private-pay families.",
      st_ut_plat: "Odyssey · Utah Fits All (UFA)",
      st_ut_prog: "<strong>Full Enrollment K–12</strong> + all approved Odyssey offerings: standalone academic courses, Live Interactive Bundle ($520/mo) and Life Skills Workshops ($120/mo).",
      st_ut_bill: "Monthly direct payment inside Odyssey: <strong>$275 (K–5) · $320 (6–8) · $365 (9–12)</strong> per month + $295 one-time setup.",
      st_ut_note: "Life Skills Workshops and the Live Interactive Bundle are available through Odyssey.",
      st_wy_plat: "Odyssey · Wyoming ESA",
      st_wy_prog: "<strong>Full Enrollment K–12</strong> + all approved Odyssey offerings: standalone academic courses and Life Skills Workshops ($120/mo).",
      st_wy_bill: "Monthly direct payment inside Odyssey: <strong>$275 (K–5) · $320 (6–8) · $365 (9–12)</strong> per month + $295 one-time setup.",
      st_wy_note: "Life Skills Workshops are available through Odyssey.",
      btn_invoice: "Request Itemized Invoice →",
      btn_apply: "Apply for Private School Enrollment →",
      btn_ema: "Enroll with Step Up / EMA →",
      btn_guide: "View state guide →",
      prog_badge: "STEP 2 · TWO CLEAR PATHWAYS",
      prog_title: "Choose the Program That Fits Your Family",
      prog_lead: "Full Enrollment is our primary offer. Florida families using Step Up / EMA have a dedicated home education support program.",
      p1_tag: "Featured · Primary Offer",
      p1_title: "Accredited Private Online School (Full Enrollment K–12)",
      p1_states: "<strong>States:</strong> Utah, Wyoming, Arizona, Alabama, South Carolina, New Hampshire.",
      p1_f1: "<strong>Official School of Record</strong> (FLDOE #134620 &amp; MSA-CESS FL175)",
      p1_f2: "Official report cards, transcripts and an <strong>accredited U.S. High School Diploma</strong>",
      p1_f3: "<strong>60/20/20 Mastery Learning</strong> curriculum: 60% core U.S. academics, 20% heritage language &amp; culture, 20% life skills &amp; biblical worldview",
      p1_f4: "Live weekly English (ELA) classes",
      p1_f5: "1:1 academic mentor",
      p1_f6: "24/7 access to Chanak SIS &amp; LMS",
      p1_price: "<strong>$275/mo (K–5)</strong> · <strong>$320/mo (6–8)</strong> · <strong>$365/mo (9–12)</strong> (10 months) + <strong>$295 one-time setup &amp; initial assessment</strong>",
      p2_tag: "Florida Exclusive",
      p2_title: "Home Education Support Program (Step Up / EMA)",
      p2_states: "<strong>States:</strong> Florida only (PEP &amp; FES-UA · Service ID 20169280).",
      p2_f1: "Placement assessment",
      p2_f2: "Individualized Learning Plan (ILP)",
      p2_f3: "Assigned weekly academic mentor",
      p2_f4: "Weekly 60-minute small-group cohort session",
      p2_f5: "Monthly progress reports",
      p2_f6: "Portfolio documentation",
      p2_price: "<strong>$275/mo (K–5)</strong> · <strong>$320/mo (6–8)</strong> · <strong>$365/mo (9–12)</strong> + <strong>$295 one-time setup</strong> (Item ID 20174498, under EMA review)",
      p2_boundary: "Designed specifically for families registered under Florida Home Education (s. 1002.41, F.S.) or the Step Up PEP/FES-UA scholarship (Service ID: 20169280). Includes monthly academic progress reports, course grade records, and curated portfolio documentation for annual Florida homeschool evaluations. Full-time private school enrollment and accredited diploma services are offered separately under private-pay agreements.",
      price_badge: "TUITION &amp; PAYMENT SCHEDULE",
      price_title: "Full Enrollment K–12: Simple, Transparent Pricing",
      price_lead: "One scale for every family and every payment platform.",
      price_th_band: "Grade band",
      price_th_month: "Monthly (10 months)",
      price_th_quarter: "Quarterly (ClassWallet)",
      price_th_year: "Annual total (incl. $295 setup)",
      price_setup_lbl: "One-time Initial Assessment &amp; Academic Setup Fee",
      price_setup_val: "$295",
      price_setup_note: "Applies once at enrollment across all payment plans.",
      price_k5: "Elementary (Grades K–5)",
      price_68: "Middle School (Grades 6–8)",
      price_912: "High School (Grades 9–12)",
      price_per_month: "/ month",
      price_per_quarter: "/ quarter",
      price_per_year: "/ year",
      price_note: "We invoice each service with an itemized invoice. Identical tuition for scholarship and private-pay families; zero platform surcharges. Curriculum books and materials are selected per the student's ILP and purchased separately.",
      crs_badge: "OPTIONAL · LIVE CLASSES &amp; BUNDLES",
      crs_title: "Standalone Live Courses for Homeschool Families",
      crs_lead: "Individual live classes that do not require full enrollment. Availability varies by state.",
      crs_abc_tag: "Grades K–1",
      crs_abc_title: "ABC Early Reading &amp; Literacy Intensive",
      crs_abc_desc: "20 live 60-minute sessions per month (max. 3 students).",
      crs_abc_price: "$1,110",
      crs_eng_tag: "Grades K–12",
      crs_eng_title: "Academic English &amp; Literacy Live Classes",
      crs_eng_desc: "8 live 60-minute sessions per month.",
      crs_eng_price: "$240",
      crs_spa_tag: "Grades K–12",
      crs_spa_title: "Spanish Language &amp; Literacy Live Classes",
      crs_spa_desc: "8 live 60-minute sessions per month.",
      crs_spa_price: "$240",
      crs_per_month: "/ month",
      crs_avail: "<strong>Available in:</strong> UT, WY, AZ, AL, SC, NH.",
      crs_ody_tag: "Odyssey exclusive",
      crs_ody_title: "Live Interactive Bundle &amp; Life Skills Workshops",
      crs_ody_b: "<strong>Live Interactive Bundle</strong> (Spanish, English &amp; Life Skills, K–12): <strong>$520/month</strong> (Utah Odyssey).",
      crs_ody_w: "<strong>Leadership, Ethics &amp; Practical Life Skills Workshop</strong> (K–5, 6–8, 9–12): <strong>$120/month</strong>, 4 live 60-minute group sessions per month.",
      crs_ody_avail: "Available exclusively via Odyssey in Utah (UFA) and Wyoming (ESA). Not offered as a standalone item in ClassWallet states.",
      flow_badge: "STEP 3 · ENROLL",
      flow_title: "Three Simple Steps to Get Started",
      flow_s1_t: "Choose Your State &amp; Program",
      flow_s1_d: "Pick your state above and the pathway that fits your student.",
      flow_s2_t: "Receive Your Itemized Invoice (Within 1 Business Day)",
      flow_s2_d: "Send the form below and our bilingual admissions team prepares your itemized invoice.",
      flow_s3_t: "Submit in ClassWallet / Odyssey / EMA &amp; Start Classes",
      flow_s3_d: "Search for CHANAK TRAINUP EDUCATION INC. in your platform, submit the invoice and begin.",
      form_badge: "INITIAL INQUIRY &amp; ITEMIZED INVOICE",
      form_title: "Request Your Itemized Invoice or Guidance",
      form_lead: "Submit your details and our bilingual academic advisory team will follow up with your state-specific guidance and invoice.",
      comp_title: "Important Compliance Information",
      comp_1: "Final expense eligibility is determined by each state's scholarship program administrator. Each program administrator determines which expenses are eligible. Approval depends on each state's program, the specific service, and the student. Chanak does not guarantee coverage or funding amounts.",
      comp_2: "Official transcripts and diplomas are issued exclusively under Full Enrollment. Designed specifically for families registered under Florida Home Education (s. 1002.41, F.S.) or the Step Up PEP/FES-UA scholarship (Service ID: 20169280). Includes monthly academic progress reports, course grade records, and curated portfolio documentation for annual Florida homeschool evaluations. Full-time private school enrollment and accredited diploma services are offered separately under private-pay agreements.",
      comp_3: "Membership in the Dallas Baptist University (DBU) Global Community does not imply automatic admission or scholarships, and DBU does not accredit Chanak.",
      comp_4: "Chanak never asks families for their ClassWallet, Odyssey or Step Up / EMA passwords.",
      faq_badge: "FREQUENTLY ASKED QUESTIONS",
      faq_title: "Common Questions About State ESA Funds",
      faq1_q: "How do I pay Chanak with state scholarship funds?",
      faq1_a: "Chanak issues an itemized invoice for each service. In ClassWallet states (AZ, AL, SC, NH) you upload it under Pay Vendor; in Odyssey states (UT, WY) you select Chanak inside Odyssey; in Florida you select the Home Education Support Program in the EMA marketplace.",
      faq2_q: "How do I find Chanak in my platform?",
      faq2_a: "Search for our legal entity: CHANAK TRAINUP EDUCATION INC. (Chanak International Academy). Florida EMA Service ID: 20169280.",
      faq3_q: "Is Chanak accredited, and are the transcripts and diploma official?",
      faq3_a: "Yes. Chanak International Academy is accredited by MSA-CESS (Institution Code FL175) and registered with the Florida Department of Education (#134620). Official transcripts and the U.S. High School Diploma are issued under Full Enrollment only.",
      faq4_q: "Is tuition different if I use a scholarship?",
      faq4_a: "No. Tuition is identical for scholarship and private-pay families, with no platform surcharges. Each program administrator determines which expenses are eligible.",
      faq5_q: "Do you support families in Spanish, and is the education Christian?",
      faq5_a: "Yes. Mentoring, classes and family communication are offered in English and Spanish, within a Christ-centered Mastery Learning model.",
      footer_desc: "Private K–12 school registered with the Florida Department of Education (#134620) and accredited by MSA-CESS. Operated by Chanak TrainUp Education, Inc., a 501(c)(3) nonprofit.",
      footer_msa: "Accredited by MSA-CESS",
      footer_states: "States &amp; Platforms",
      footer_contact: "Headquarters &amp; Contact",
      footer_legal: "Chanak TrainUp Education, Inc. (d/b/a Chanak International Academy), 501(c)(3) nonprofit, FLDOE #134620, Accredited by MSA-CESS (FL175). State scholarship usage is subject to student eligibility and each state's program guidelines. All rights reserved &copy; 2026–2027.",
      lbl_parent: "Parent / Guardian Name *",
      ph_parent: "e.g. Maria Perez",
      lbl_email: "Email Address *",
      ph_email: "name@example.com",
      lbl_phone: "Phone / WhatsApp (Optional)",
      ph_phone: "+1 (555) 000-0000",
      lbl_state: "State of Residence *",
      lbl_prog_type: "Academic Pathway / Program Type *",
      opt_prog_type_select: "-- Select Academic Pathway --",
      opt_prog_type_private: "Full Private School Enrollment K–12 (Transcripts & Diploma)",
      opt_prog_type_pep: "Florida Home Education Support (Step Up / PEP · Service ID: 20169280)",
      opt_prog_type_other: "Other State ESA / EFA Funding (AZ, UT, WY, AL, SC, NH)",
      lbl_program_name: "Scholarship Program (Optional)",
      ph_program_name: "e.g. Arizona ESA, Utah Fits All, PEP...",
      lbl_grade: "Student Grade Band (Optional)",
      opt_select_grade: "-- Select Grade / Age Band --",
      opt_grade_k5: "Elementary School (Grades K–5 / Ages 5–11)",
      opt_grade_68: "Middle School (Grades 6–8 / Ages 11–14)",
      opt_grade_912: "High School (Grades 9–12 / Ages 14–18)",
      lbl_service: "Service of Interest (Optional)",
      opt_serv_support: "Full Enrollment Tuition ($275–$365/mo) / Florida Home Education Support",
      opt_serv_eval: "Enrollment, Initial Assessment and ILP Setup ($295)",
      opt_serv_info: "General State Scholarship Information",
      lbl_pref_lang: "Preferred Communication Language (Optional)",
      opt_lang_es: "Español",
      opt_lang_en: "English",
      opt_lang_both: "Ambos / Both (Bilingual)",
      lbl_schedule: "Preferred Contact Window & Time Zone (Optional)",
      opt_sched_any: "Any time / Flexible",
      opt_sched_m_et: "Morning (Eastern Time - ET)",
      opt_sched_a_et: "Afternoon (Eastern Time - ET)",
      opt_sched_m_ct: "Morning (Central Time - CT)",
      opt_sched_a_ct: "Afternoon (Central Time - CT)",
      opt_sched_m_mt: "Morning (Mountain Time - MT)",
      opt_sched_a_mt: "Afternoon (Mountain Time - MT)",
      opt_sched_m_pt: "Morning (Pacific Time - PT)",
      opt_sched_a_pt: "Afternoon (Pacific Time - PT)",
      lbl_privacy: "I agree to be contacted by Chanak regarding this inquiry in accordance with the <a href=\"/privacidad/en/\" target=\"_blank\" rel=\"noopener\" style=\"color:var(--navy);font-weight:600;text-decoration:underline\">Privacy Policy</a>. *",
      lbl_newsletter: "Keep me updated with educational resources and school choice updates (optional).",
      btn_submit_form: "Send Inquiry / Request Information →",
      btn_submitting: "Sending Inquiry…",
      form_success: "✓ Thank you! Your inquiry has been received. Our admissions team will review your state details and reach out within 24 business hours.",
      form_error: "Please enter your name, a valid email address, state, and accept the response consent to proceed.",
    },
    es: {
      page_title: "Escuela Privada Online K–12 Acreditada con Fondos ESA Estatales | Chanak International Academy",
      page_desc: "Escuela privada online K–12 acreditada por MSA-CESS (FLDOE #134620). Usa fondos ESA de Florida, Arizona, Alabama, Carolina del Sur, New Hampshire, Utah o Wyoming. Mastery Learning bilingüe y cristocéntrico con facturas detalladas.",
      topbar_text: "Proveedor aprobado en 7 programas estatales de elección escolar · Facturas detalladas",
      topbar_fldoe: "Código FLDOE de escuela privada #134620 · Chanak TrainUp Education, Inc.",
      nav_sub: "Fondos ESA y Elección Escolar",
      nav_cta: "Solicitar Factura Detallada",
      hero_badge: "FONDOS ESA ESTATALES Y ELECCIÓN ESCOLAR 2026–2027 · K–12",
      hero_h1: "Escuela Privada Online K–12 Acreditada — Matrícula Cubierta con tus Fondos ESA Estatales",
      hero_lead: "Educación bilingüe (inglés y español), cristocéntrica y con Mastery Learning, con mentoría académica 1:1, transcripts oficiales y un High School Diploma estadounidense acreditado.",
      trust1: "Acreditada por MSA-CESS (FL175)",
      trust2: "Registrada en el FLDOE (#134620)",
      trust3: "Organización sin fines de lucro 501(c)(3)",
      trust4: "7 Estados Aprobados · Facturas Detalladas",
      hero_cta1: "Revisa tu Estado y Aplica →",
      hero_cta2: "Solicitar Factura Detallada",
      hero_cred: "Operada por Chanak TrainUp Education, Inc. · Acreditada por MSA-CESS (código FL175, 6 nov 2026 – 1 ene 2034) · Miembro de la Global Community de Dallas Baptist University (DBU).",
      sel_badge: "PASO 1 · ELIGE TU ESTADO",
      sel_title: "Encuentra el Programa de tu Estado en un Clic",
      sel_lead: "Selecciona tu estado para ver el programa aprobado, la plataforma donde pagas y cómo funciona la facturación.",
      sel_tablist: "Selecciona tu estado",
      st_fl_name: "Florida",
      st_az_name: "Arizona",
      st_al_name: "Alabama",
      st_sc_name: "Carolina del Sur",
      st_nh_name: "New Hampshire",
      st_ut_name: "Utah",
      st_wy_name: "Wyoming",
      lbl_platform: "Plataforma y programa",
      lbl_approved: "Programa aprobado",
      lbl_billing: "Facturación",
      lbl_note: "Conviene saber",
      st_fl_plat: "Step Up For Students / EMA · PEP y FES-UA",
      st_fl_prog: "<strong>Home Education Support Program</strong> (Service ID: 20169280). Categoría de servicio en EMA: Programa de instrucción para educación en el hogar.",
      st_fl_bill: "Cuota mensual del servicio vía EMA · IDs del catálogo: <strong>$275/mes (K–5 · ID 20172869)</strong> | <strong>$320/mes (6–8 · ID 20169280)</strong> | <strong>$365/mes (9–12 · ID 20172870)</strong>. La cuota única de $295 (Item ID: 20174498) está actualmente en revisión en EMA y solo podrá pagarse mediante EMA si se aprueba.",
      st_fl_note: "Diseñado específicamente para familias registradas bajo Florida Home Education (s. 1002.41, F.S.) o con beca Step Up PEP/FES-UA (Service ID: 20169280). Incluye reportes mensuales de progreso académico, registro de calificaciones de los cursos y documentación organizada para el portafolio anual exigido en Florida. La matrícula escolar completa y emisión de diploma acreditado se gestionan de forma independiente fuera del programa PEP.",
      st_az_plat: "ClassWallet · Arizona ESA",
      st_az_prog: "<strong>Escuela Privada Online Acreditada a Tiempo Completo (Full Enrollment K–12)</strong> + cursos académicos independientes.",
      st_az_bill: "Trimestral por adelantado vía ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> por trimestre + $295 de configuración única.",
      st_az_note: "Matrícula idéntica para familias con beca y con pago privado.",
      st_al_plat: "ClassWallet · CHOOSE Act",
      st_al_prog: "<strong>Full Enrollment K–12</strong> (vía de escuela participante) + cursos académicos independientes.",
      st_al_bill: "Trimestral por adelantado vía ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> por trimestre + $295 de configuración única.",
      st_al_note: "Matrícula idéntica para familias con beca y con pago privado.",
      st_sc_plat: "ClassWallet · ESTF",
      st_sc_prog: "<strong>Full Enrollment K–12</strong> + cursos académicos básicos independientes (inglés, español, lectura inicial).",
      st_sc_bill: "Trimestral por adelantado vía ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> por trimestre + $295 de configuración única.",
      st_sc_note: "Los talleres independientes de Life Skills / Liderazgo no están disponibles en Carolina del Sur.",
      st_nh_plat: "ClassWallet · Education Freedom Accounts (EFA)",
      st_nh_prog: "<strong>Full Enrollment K–12</strong> + cursos académicos básicos independientes.",
      st_nh_bill: "Trimestral por adelantado vía ClassWallet: <strong>$825 (K–5) · $960 (6–8) · $1,095 (9–12)</strong> por trimestre + $295 de configuración única.",
      st_nh_note: "Matrícula idéntica para familias con beca y con pago privado.",
      st_ut_plat: "Odyssey · Utah Fits All (UFA)",
      st_ut_prog: "<strong>Full Enrollment K–12</strong> + todas las ofertas aprobadas en Odyssey: cursos académicos independientes, Paquete de Clases en Vivo ($520/mes) y Talleres de Life Skills ($120/mes).",
      st_ut_bill: "Pago mensual directo dentro de Odyssey: <strong>$275 (K–5) · $320 (6–8) · $365 (9–12)</strong> por mes + $295 de configuración única.",
      st_ut_note: "Los Talleres de Life Skills y el Paquete de Clases en Vivo están disponibles a través de Odyssey.",
      st_wy_plat: "Odyssey · Wyoming ESA",
      st_wy_prog: "<strong>Full Enrollment K–12</strong> + todas las ofertas aprobadas en Odyssey: cursos académicos independientes y Talleres de Life Skills ($120/mes).",
      st_wy_bill: "Pago mensual directo dentro de Odyssey: <strong>$275 (K–5) · $320 (6–8) · $365 (9–12)</strong> por mes + $295 de configuración única.",
      st_wy_note: "Los Talleres de Life Skills están disponibles a través de Odyssey.",
      btn_invoice: "Solicitar Factura Detallada →",
      btn_apply: "Aplicar a la Matrícula en Escuela Privada →",
      btn_ema: "Inscribirse con Step Up / EMA →",
      btn_guide: "Ver guía del estado →",
      prog_badge: "PASO 2 · DOS VÍAS CLARAS",
      prog_title: "Elige el Programa que Mejor se Ajusta a tu Familia",
      prog_lead: "Full Enrollment es nuestra oferta principal. Las familias de Florida con Step Up / EMA cuentan con un programa específico de apoyo a la educación en el hogar.",
      p1_tag: "Destacado · Oferta principal",
      p1_title: "Escuela Privada Online Acreditada (Full Enrollment K–12)",
      p1_states: "<strong>Estados:</strong> Utah, Wyoming, Arizona, Alabama, Carolina del Sur, New Hampshire.",
      p1_f1: "<strong>Escuela de registro oficial</strong> (FLDOE #134620 y MSA-CESS FL175)",
      p1_f2: "Boletines, transcripts oficiales y <strong>High School Diploma estadounidense acreditado</strong>",
      p1_f3: "Currículo <strong>Mastery Learning 60/20/20</strong>: 60% académico estadounidense, 20% lengua y cultura de origen, 20% life skills y cosmovisión bíblica",
      p1_f4: "Clases semanales en vivo de inglés (ELA)",
      p1_f5: "Mentor académico 1:1",
      p1_f6: "Acceso 24/7 a Chanak SIS y LMS",
      p1_price: "<strong>$275/mes (K–5)</strong> · <strong>$320/mes (6–8)</strong> · <strong>$365/mes (9–12)</strong> (10 meses) + <strong>$295 de configuración única y evaluación inicial</strong>",
      p2_tag: "Exclusivo de Florida",
      p2_title: "Home Education Support Program (Step Up / EMA)",
      p2_states: "<strong>Estados:</strong> solo Florida (PEP y FES-UA · Service ID 20169280).",
      p2_f1: "Evaluación de nivel inicial",
      p2_f2: "Plan de Aprendizaje Individualizado (ILP)",
      p2_f3: "Mentor académico semanal asignado",
      p2_f4: "Sesión semanal de 60 minutos en cohorte de grupo pequeño",
      p2_f5: "Informes mensuales de progreso",
      p2_f6: "Documentación de portafolio",
      p2_price: "<strong>$275/mes (K–5)</strong> · <strong>$320/mes (6–8)</strong> · <strong>$365/mes (9–12)</strong> + <strong>$295 de configuración única</strong> (Item ID 20174498, en revisión en EMA)",
      p2_boundary: "Diseñado específicamente para familias registradas bajo Florida Home Education (s. 1002.41, F.S.) o con beca Step Up PEP/FES-UA (Service ID: 20169280). Incluye reportes mensuales de progreso académico, registro de calificaciones de los cursos y documentación organizada para el portafolio anual exigido en Florida. La matrícula escolar completa y emisión de diploma acreditado se gestionan de forma independiente fuera del programa PEP.",
      price_badge: "MATRÍCULA Y CALENDARIO DE PAGOS",
      price_title: "Full Enrollment K–12: Precios Simples y Transparentes",
      price_lead: "Una sola escala para todas las familias y todas las plataformas de pago.",
      price_th_band: "Etapa",
      price_th_month: "Mensual (10 meses)",
      price_th_quarter: "Trimestral (ClassWallet)",
      price_th_year: "Total anual (incl. $295 de configuración)",
      price_setup_lbl: "Cuota única de Evaluación Inicial y Configuración Académica",
      price_setup_val: "$295",
      price_setup_note: "Se aplica una sola vez al matricularse, en todos los planes de pago.",
      price_k5: "Primaria (Grados K–5)",
      price_68: "Secundaria (Grados 6–8)",
      price_912: "Bachillerato (Grados 9–12)",
      price_per_month: "/ mes",
      price_per_quarter: "/ trimestre",
      price_per_year: "/ año",
      price_note: "Facturamos cada servicio con factura detallada. Matrícula idéntica para familias con beca y con pago privado; sin recargos de plataforma. Los libros y materiales se eligen según el ILP del estudiante y se compran por separado.",
      crs_badge: "OPCIONAL · CLASES EN VIVO Y PAQUETES",
      crs_title: "Cursos en Vivo Independientes para Familias Homeschool",
      crs_lead: "Clases en vivo individuales que no requieren matrícula completa. La disponibilidad varía según el estado.",
      crs_abc_tag: "Grados K–1",
      crs_abc_title: "ABC Early Reading y Literacy Intensive",
      crs_abc_desc: "20 sesiones en vivo de 60 minutos al mes (máx. 3 estudiantes).",
      crs_abc_price: "$1,110",
      crs_eng_tag: "Grados K–12",
      crs_eng_title: "Clases en Vivo de Inglés Académico y Literacy",
      crs_eng_desc: "8 sesiones en vivo de 60 minutos al mes.",
      crs_eng_price: "$240",
      crs_spa_tag: "Grados K–12",
      crs_spa_title: "Clases en Vivo de Lengua Española y Literacy",
      crs_spa_desc: "8 sesiones en vivo de 60 minutos al mes.",
      crs_spa_price: "$240",
      crs_per_month: "/ mes",
      crs_avail: "<strong>Disponible en:</strong> UT, WY, AZ, AL, SC, NH.",
      crs_ody_tag: "Exclusivo de Odyssey",
      crs_ody_title: "Paquete de Clases en Vivo y Talleres de Life Skills",
      crs_ody_b: "<strong>Paquete de Clases Interactivas en Vivo</strong> (español, inglés y Life Skills, K–12): <strong>$520/mes</strong> (Odyssey Utah).",
      crs_ody_w: "<strong>Taller de Liderazgo, Ética y Life Skills Prácticas</strong> (K–5, 6–8, 9–12): <strong>$120/mes</strong>, 4 sesiones grupales en vivo de 60 minutos al mes.",
      crs_ody_avail: "Disponible exclusivamente a través de Odyssey en Utah (UFA) y Wyoming (ESA). No se ofrece como ítem independiente en los estados de ClassWallet.",
      flow_badge: "PASO 3 · MATRICÚLATE",
      flow_title: "Tres Pasos Simples para Comenzar",
      flow_s1_t: "Elige tu Estado y Programa",
      flow_s1_d: "Selecciona tu estado arriba y la vía que se ajusta a tu estudiante.",
      flow_s2_t: "Recibe tu Factura Detallada (en 1 Día Hábil)",
      flow_s2_d: "Envía el formulario y nuestro equipo bilingüe de admisiones prepara tu factura detallada.",
      flow_s3_t: "Envíala en ClassWallet / Odyssey / EMA y Comienza las Clases",
      flow_s3_d: "Busca CHANAK TRAINUP EDUCATION INC. en tu plataforma, envía la factura y empieza.",
      form_badge: "CONSULTA INICIAL Y FACTURA DETALLADA",
      form_title: "Solicita tu Factura Detallada u Orientación",
      form_lead: "Envía tus datos y nuestro equipo bilingüe de asesoría académica te responderá con la orientación de tu estado y tu factura.",
      comp_title: "Información Importante de Cumplimiento",
      comp_1: "La elegibilidad final de los gastos la determina el administrador del programa de becas de cada estado. Cada administrador del programa determina qué gastos son elegibles. La aprobación depende del programa de cada estado, del servicio y del estudiante. Chanak no garantiza cobertura ni montos.",
      comp_2: "Los transcripts y diplomas oficiales se emiten exclusivamente bajo Full Enrollment. Diseñado específicamente para familias registradas bajo Florida Home Education (s. 1002.41, F.S.) o con beca Step Up PEP/FES-UA (Service ID: 20169280). Incluye reportes mensuales de progreso académico, registro de calificaciones de los cursos y documentación organizada para el portafolio anual exigido en Florida. La matrícula escolar completa y emisión de diploma acreditado se gestionan de forma independiente fuera del programa PEP.",
      comp_3: "Ser miembro de la Global Community de Dallas Baptist University (DBU) no implica admisión ni becas automáticas, y DBU no acredita a Chanak.",
      comp_4: "Chanak nunca solicita a las familias sus contraseñas de ClassWallet, Odyssey ni Step Up / EMA.",
      faq_badge: "PREGUNTAS FRECUENTES",
      faq_title: "Preguntas Comunes sobre los Fondos ESA Estatales",
      faq1_q: "¿Cómo pago a Chanak con fondos de beca estatal?",
      faq1_a: "Chanak emite una factura detallada por cada servicio. En los estados de ClassWallet (AZ, AL, SC, NH) la subes en Pay Vendor; en los estados de Odyssey (UT, WY) seleccionas a Chanak dentro de Odyssey; en Florida eliges el Home Education Support Program en el marketplace de EMA.",
      faq2_q: "¿Cómo encuentro a Chanak en mi plataforma?",
      faq2_a: "Busca nuestra entidad legal: CHANAK TRAINUP EDUCATION INC. (Chanak International Academy). Service ID en EMA de Florida: 20169280.",
      faq3_q: "¿Chanak está acreditada y son oficiales los transcripts y el diploma?",
      faq3_a: "Sí. Chanak International Academy está acreditada por MSA-CESS (código FL175) y registrada ante el Departamento de Educación de Florida (#134620). Los transcripts oficiales y el High School Diploma estadounidense se emiten solo bajo Full Enrollment.",
      faq4_q: "¿La matrícula cambia si uso una beca?",
      faq4_a: "No. La matrícula es idéntica para familias con beca y con pago privado, sin recargos de plataforma. Cada administrador del programa determina qué gastos son elegibles.",
      faq5_q: "¿Atienden en español y la educación es cristiana?",
      faq5_a: "Sí. La mentoría, las clases y la comunicación con la familia se ofrecen en inglés y español, dentro de un modelo Mastery Learning cristocéntrico.",
      footer_desc: "Escuela privada K–12 registrada ante el Departamento de Educación de Florida (#134620) y acreditada por MSA-CESS. Operada por Chanak TrainUp Education, Inc., organización sin fines de lucro 501(c)(3).",
      footer_msa: "Acreditada por MSA-CESS",
      footer_states: "Estados y Plataformas",
      footer_contact: "Sede y Contacto",
      footer_legal: "Chanak TrainUp Education, Inc. (d/b/a Chanak International Academy), organización sin fines de lucro 501(c)(3), FLDOE #134620, Acreditada por MSA-CESS (FL175). El uso de fondos estatales está sujeto a la elegibilidad del estudiante y a las normas de cada programa estatal. Todos los derechos reservados &copy; 2026–2027.",
      lbl_parent: "Nombre completo del padre, madre o tutor *",
      ph_parent: "Ej. María Pérez",
      lbl_email: "Correo electrónico *",
      ph_email: "correo@ejemplo.com",
      lbl_phone: "Teléfono / WhatsApp (Opcional)",
      ph_phone: "+1 (555) 000-0000",
      lbl_state: "Estado de residencia *",
      lbl_prog_type: "Modalidad Académica / Tipo de Programa *",
      opt_prog_type_select: "-- Seleccionar Modalidad --",
      opt_prog_type_private: "Matrícula Completa Escuela Privada K–12 (Transcripts y Diploma)",
      opt_prog_type_pep: "Acompañamiento Homeschool Florida PEP (Step Up Service ID: 20169280)",
      opt_prog_type_other: "Otros Fondos Estatales ESA / EFA (AZ, UT, WY, AL, SC, NH)",
      lbl_program_name: "Programa o fondo estatal (Opcional)",
      ph_program_name: "Ej. Arizona ESA, Utah Fits All, PEP...",
      lbl_grade: "Grado o etapa escolar (Opcional)",
      opt_select_grade: "-- Seleccionar Grado / Edad --",
      opt_grade_k5: "Primaria / Elementary (Grados K–5 / 5–11 años)",
      opt_grade_68: "Secundaria / Middle School (Grados 6–8 / 11–14 años)",
      opt_grade_912: "Bachillerato / High School (Grados 9–12 / 14–18 años)",
      lbl_service: "Servicio de interés (Opcional)",
      opt_serv_support: "Matrícula Full Enrollment ($275–$365/mes) / Florida Home Education Support",
      opt_serv_eval: "Matrícula, evaluación inicial y Plan ILP ($295)",
      opt_serv_info: "Información general sobre fondos de mi estado",
      lbl_pref_lang: "Idioma preferido de atención (Opcional)",
      opt_lang_es: "Español",
      opt_lang_en: "English",
      opt_lang_both: "Ambos / Both (Bilingüe)",
      lbl_schedule: "Preferencia horaria y zona horaria (Opcional)",
      opt_sched_any: "Cualquier horario / Flexible",
      opt_sched_m_et: "Mañana (Zona Este - ET)",
      opt_sched_a_et: "Tarde (Zona Este - ET)",
      opt_sched_m_ct: "Mañana (Zona Central - CT)",
      opt_sched_a_ct: "Tarde (Zona Central - CT)",
      opt_sched_m_mt: "Mañana (Zona Montaña - MT)",
      opt_sched_a_mt: "Tarde (Zona Montaña - MT)",
      opt_sched_m_pt: "Mañana (Zona Pacífico - PT)",
      opt_sched_a_pt: "Tarde (Zona Pacífico - PT)",
      lbl_privacy: "Acepto que Chanak me contacte para responder a esta consulta según la <a href=\"/privacidad/\" target=\"_blank\" rel=\"noopener\" style=\"color:var(--navy);font-weight:600;text-decoration:underline\">Política de Privacidad</a>. *",
      lbl_newsletter: "Deseo recibir novedades y recursos educativos sobre elección escolar (opcional).",
      btn_submit_form: "Enviar Consulta / Solicitar Información →",
      btn_submitting: "Enviando Consulta…",
      form_success: "✓ ¡Gracias! Tu consulta ha sido recibida con éxito. Nuestro equipo revisará la información de tu estado y te contactará en un plazo máximo de 24 horas laborables.",
      form_error: "Por favor, indica tu nombre, un correo válido, tu estado de residencia y acepta la casilla de respuesta a la consulta para continuar.",
    }
  };

  // State selector → form prefill (values map to the EXISTING form field options)
  var STATE_FORM = {
    fl: { code: "FL", progType: "us_homeschool_stepup_pep", progName: "Florida Step Up / EMA (PEP & FES-UA)" },
    az: { code: "AZ", progType: "us_private_school_full", progName: "Arizona ESA" },
    al: { code: "AL", progType: "us_private_school_full", progName: "Alabama CHOOSE Act" },
    sc: { code: "SC", progType: "us_private_school_full", progName: "South Carolina ESTF" },
    nh: { code: "NH", progType: "us_private_school_full", progName: "New Hampshire EFA" },
    ut: { code: "UT", progType: "us_private_school_full", progName: "Utah Fits All (UFA)" },
    wy: { code: "WY", progType: "us_private_school_full", progName: "Wyoming ESA" }
  };
  var STATE_IDS = ["al", "az", "fl", "nh", "sc", "ut", "wy"];

  // CURRENT LANGUAGE STATE: English is primary by default
  var currentLang = "en";
  try {
    var urlParams = new URLSearchParams(window.location.search);
    var urlLang = urlParams.get("lang");
    var savedLang = localStorage.getItem("chanak_lang");
    if (urlLang === "es" || urlLang === "en") {
      currentLang = urlLang;
    } else if (savedLang === "es" || savedLang === "en") {
      currentLang = savedLang;
    }
  } catch (e) {}

  // APPLY LANGUAGE TO DOM (Zero reload, preserves form values)
  function applyLanguage(lang) {
    currentLang = lang;
    try {
      localStorage.setItem("chanak_lang", lang);
    } catch (e) {}

    document.documentElement.setAttribute("lang", lang);
    document.documentElement.setAttribute("data-lang", lang);

    var dict = I18N[lang];
    if (!dict) return;

    if (dict.page_title) document.title = dict.page_title;
    var metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc && dict.page_desc) metaDesc.setAttribute("content", dict.page_desc);

    document.querySelectorAll(".lang-btn").forEach(function (btn) {
      var on = btn.getAttribute("data-lang") === lang;
      btn.classList.toggle("active", on);
      btn.setAttribute("aria-pressed", on ? "true" : "false");
    });

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      if (dict[key]) {
        el.innerHTML = dict[key];
      }
    });

    document.querySelectorAll("[data-i18n-placeholder]").forEach(function (el) {
      var key = el.getAttribute("data-i18n-placeholder");
      if (dict[key]) {
        el.setAttribute("placeholder", dict[key]);
      }
    });

    document.querySelectorAll("[data-label-key]").forEach(function (el) {
      var key = el.getAttribute("data-label-key");
      if (dict[key]) {
        el.setAttribute("data-label", dict[key].replace(/&amp;/g, "&"));
      }
    });

    document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      var key = el.getAttribute("data-i18n-aria");
      if (dict[key]) {
        el.setAttribute("aria-label", dict[key]);
      }
    });
  }

  // INTERACTIVE STATE SELECTOR (tabs, no reload)
  function selectState(id, focusTab) {
    if (STATE_IDS.indexOf(id) === -1) return;
    STATE_IDS.forEach(function (sid) {
      var tab = document.getElementById("tab-" + sid);
      var panel = document.getElementById("panel-" + sid);
      var on = sid === id;
      if (tab) {
        tab.setAttribute("aria-selected", on ? "true" : "false");
        tab.setAttribute("tabindex", on ? "0" : "-1");
        tab.classList.toggle("active", on);
        if (on && focusTab) tab.focus();
      }
      if (panel) {
        if (on) panel.removeAttribute("hidden");
        else panel.setAttribute("hidden", "");
      }
    });
  }

  function prefillForm(id) {
    var cfg = STATE_FORM[id];
    if (!cfg) return;
    var st = document.getElementById("fState");
    var pt = document.getElementById("fProgType");
    var pn = document.getElementById("fProgName");
    if (st) st.value = cfg.code;
    if (pt) pt.value = cfg.progType;
    if (pn && !pn.value) pn.value = cfg.progName;
  }

  function initStateSelector() {
    var tabs = document.querySelectorAll('[role="tab"][data-state]');
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        selectState(tab.getAttribute("data-state"), false);
      });
      tab.addEventListener("keydown", function (e) {
        var idx = STATE_IDS.indexOf(tab.getAttribute("data-state"));
        var next = null;
        if (e.key === "ArrowRight" || e.key === "ArrowDown") next = STATE_IDS[(idx + 1) % STATE_IDS.length];
        else if (e.key === "ArrowLeft" || e.key === "ArrowUp") next = STATE_IDS[(idx - 1 + STATE_IDS.length) % STATE_IDS.length];
        else if (e.key === "Home") next = STATE_IDS[0];
        else if (e.key === "End") next = STATE_IDS[STATE_IDS.length - 1];
        if (next) {
          e.preventDefault();
          selectState(next, true);
        }
      });
    });

    // CTAs that carry the chosen state into the existing form (links keep their href)
    document.querySelectorAll("[data-prefill-state]").forEach(function (el) {
      el.addEventListener("click", function () {
        prefillForm(el.getAttribute("data-prefill-state"));
      });
    });

    // Deep link: ?state=az
    try {
      var wanted = (new URLSearchParams(window.location.search).get("state") || "").toLowerCase();
      var alias = { "south-carolina": "sc", "new-hampshire": "nh", "florida": "fl", "arizona": "az", "alabama": "al", "utah": "ut", "wyoming": "wy" };
      wanted = alias[wanted] || wanted;
      if (STATE_IDS.indexOf(wanted) !== -1) selectState(wanted, false);
    } catch (e) {}
  }

  // INITIALIZATION ON DOM READY
  document.addEventListener("DOMContentLoaded", function () {
    // 1. Language Toggle Listeners
    document.querySelectorAll(".lang-btn").forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.preventDefault();
        var targetLang = btn.getAttribute("data-lang");
        if (targetLang && targetLang !== currentLang) {
          applyLanguage(targetLang);
        }
      });
    });

    // 2. State selector
    initStateSelector();

    // 3. Real Backend Integration with /enviar-formulario.php
    var form = document.getElementById("advisoryForm");
    if (form) {
      form.addEventListener("submit", async function (e) {
        e.preventDefault();
        var alertSuccess = document.getElementById("formAlertSuccess");
        var alertError = document.getElementById("formAlertError");
        var submitBtn = document.getElementById("fSubmitBtn") || form.querySelector('button[type="submit"]');
        var dict = I18N[currentLang];

        var parentName = (document.getElementById("fParent") && document.getElementById("fParent").value) || "";
        var email = (document.getElementById("fEmail") && document.getElementById("fEmail").value) || "";
        var state = (document.getElementById("fState") && document.getElementById("fState").value) || "";
        var privacyChecked = document.getElementById("fPrivacy") && document.getElementById("fPrivacy").checked;

        // Validation of minimal required fields for initial inquiry
        if (!parentName.trim() || !email.trim() || !state || !privacyChecked) {
          if (alertError) {
            alertError.textContent = dict.form_error;
            alertError.style.display = "block";
          }
          if (alertSuccess) alertSuccess.style.display = "none";
          return;
        }

        if (alertError) alertError.style.display = "none";
        if (submitBtn) {
          submitBtn.disabled = true;
          submitBtn.textContent = dict.btn_submitting;
        }

        try {
          var formData = new FormData();
          formData.set("nombre", parentName.trim());
          formData.set("parent_name", parentName.trim());
          formData.set("email", email.trim());

          var phoneVal = (document.getElementById("fPhone") && document.getElementById("fPhone").value) || "";
          if (phoneVal.trim()) {
            formData.set("whatsapp", phoneVal.trim());
            formData.set("phone", phoneVal.trim());
          }

          formData.set("state", state);
          formData.set("pais", "Estados Unidos");
          formData.set("country_code", "US");

          var progNameVal = (document.getElementById("fProgName") && document.getElementById("fProgName").value) || "";
          if (progNameVal.trim()) {
            formData.set("programa_estatal", progNameVal.trim());
          }

          var progTypeVal = (document.getElementById("fProgType") && document.getElementById("fProgType").value) || "";
          if (progTypeVal) {
            formData.set("program_type", progTypeVal);
            formData.set("modalidad_programa", progTypeVal);
          }

          var gradeVal = (document.getElementById("fGrade") && document.getElementById("fGrade").value) || "";
          if (gradeVal) {
            formData.set("etapa_educativa", gradeVal);
            formData.set("student_grade", gradeVal);
          }

          var serviceVal = (document.getElementById("fProgram") && document.getElementById("fProgram").value) || "";
          if (serviceVal) {
            formData.set("servicio", serviceVal);
            formData.set("service_interest", serviceVal);
          }

          var langPrefVal = (document.getElementById("fPrefLang") && document.getElementById("fPrefLang").value) || "";
          if (langPrefVal) {
            formData.set("preferred_language", langPrefVal);
            formData.set("idioma_atencion", langPrefVal);
          }

          var scheduleVal = (document.getElementById("fSchedule") && document.getElementById("fSchedule").value) || "";
          if (scheduleVal) {
            formData.set("preferencia_horaria", scheduleVal);
            formData.set("preferred_schedule", scheduleVal);
          }

          var newsCheck = document.getElementById("fNewsletter") && document.getElementById("fNewsletter").checked;
          if (newsCheck) {
            formData.set("newsletter_opt_in", "si");
            formData.set("newsletter", "si");
          }

          formData.set("consentimiento_consulta", "si");
          formData.set("necesidad", "classwallet");
          formData.set("origen", "Scholarships Hub (/scholarships/)");
          formData.set("language", currentLang);

          var params = new URLSearchParams(window.location.search);
          ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"].forEach(function (k) {
            if (params.has(k)) formData.set(k, params.get(k));
          });

          var response = await fetch("/enviar-formulario.php", {
            method: "POST",
            body: formData
          });

          var result = await response.json().catch(function () { return {}; });

          if (!response.ok || result.success !== true) {
            throw new Error(result.message || "Submission failed");
          }

          // CONVERSION TRACKING EVENT (SEO & Analytics)
          if (window.dataLayer && Array.isArray(window.dataLayer)) {
            window.dataLayer.push({
              event: "scholarship_inquiry_submitted",
              form_name: "advisoryForm",
              language: currentLang
            });
          }
          if (window.ChanakTracking && typeof window.ChanakTracking.lead === "function") {
            window.ChanakTracking.lead("scholarships", { language: currentLang });
          }
          window.dispatchEvent(new CustomEvent("chanak_lead_submitted", {
            detail: { type: "scholarships", lang: currentLang }
          }));

          if (alertSuccess) {
            alertSuccess.textContent = dict.form_success;
            if (result.dossier) {
              var dLink = document.createElement("div");
              dLink.style.marginTop = "10px";
              dLink.innerHTML = '<a href="' + result.dossier + '" target="_blank" rel="noopener" style="color:#047857;font-weight:700;text-decoration:underline">📄 ' + (currentLang === "en" ? "Download information pack (PDF)" : "Descargar dossier informativo (PDF)") + '</a>';
              alertSuccess.appendChild(dLink);
            }
            alertSuccess.style.display = "block";
          }
          form.reset();
        } catch (err) {
          if (alertError) {
            alertError.textContent = currentLang === "en"
              ? "We could not record your submission. Please retry or email offcampus@chanakacademy.org directly."
              : "No pudimos registrar tu solicitud. Por favor intenta de nuevo o escríbenos a offcampus@chanakacademy.org.";
            alertError.style.display = "block";
          }
        } finally {
          if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.textContent = dict.btn_submit_form;
          }
        }
      });
    }

    // 4. Initial Language Apply (English by default)
    applyLanguage(currentLang);
  });
})();
