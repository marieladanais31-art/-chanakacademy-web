<?php
declare(strict_types=1);

/**
 * Receptor único de formularios de chanakacademy.org (Hostinger).
 *
 * Garantía de no-pérdida: el lead se escribe PRIMERO en /_private/leads.csv
 * y DESPUÉS se intentan los correos. Si el envío falla, la respuesta al
 * usuario sigue siendo de éxito y el fallo queda en /_private/mail-errors.log.
 *
 * Envío: si existe /_private/brevo-key.php (devuelve la API key de Brevo),
 * se envía por la API de Brevo (mejor entregabilidad, el dominio recibe en
 * Google Workspace). Si no, se usa mail() de Hostinger.
 *
 * PLAN B si mail() de Hostinger da problemas de entregabilidad y no se quiere
 * usar Brevo: Web3Forms (https://web3forms.com) — endpoint POST con access_key,
 * sin backend propio. Sustituir send_email() por una llamada a su API.
 */

ini_set('display_errors', '0');

/* ══════════════════════════════════════════════════════════════════
   CONFIGURACIÓN EDITABLE
   ══════════════════════════════════════════════════════════════════ */

$CONFIG = [
    'from_email'       => 'offcampus@chanakacademy.org',
    'from_name'        => 'Chanak International Academy',
    'site_url'         => 'https://www.chanakacademy.org',
    'whatsapp_link'    => '',
    'whatsapp_display' => '',
    // Enrutamiento por producto. 'to' admite varios buzones.
    // 'brevo_list' = ID de la lista de contactos en Brevo para ese producto.
    'routes' => [
        'offcampus'   => ['to' => ['offcampus@chanakacademy.org'],   'label' => 'OFF-CAMPUS',          'landing' => '/off-campus/',  'brevo_list' => 3],
        'dual'        => ['to' => ['dualdiploma@chanakacademy.org'], 'label' => 'DUAL DIPLOMA',        'landing' => '/dual-diploma/', 'brevo_list' => 4],
        // CONFIRMADO por Mariela (2026-07-04): diagnóstico va a offcampus@.
        'diagnostico' => ['to' => ['offcampus@chanakacademy.org'],   'label' => 'DIAGNOSTICO',         'landing' => '/diagnostico/', 'brevo_list' => 5],
        'life_skills' => ['to' => ['offcampus@chanakacademy.org'], 'label' => 'LIFE SKILLS', 'landing' => '/', 'brevo_list' => 3],
        'alabama_choose' => ['to' => ['scholarships@chanakacademy.org'], 'label' => 'ALABAMA CHOOSE', 'landing' => '/us/alabama/', 'brevo_list' => 3],
        'florida_pep_ema' => ['to' => ['scholarships@chanakacademy.org'], 'label' => 'FLORIDA PEP (EMA)', 'landing' => '/scholarships/florida/', 'dossier' => '', 'brevo_list' => 3],
        'classwallet' => ['to' => ['scholarships@chanakacademy.org'], 'label' => 'CLASSWALLET DIRECT PAY', 'landing' => '/scholarships/', 'dossier' => '', 'brevo_list' => 3],
        'esa'         => ['to' => ['scholarships@chanakacademy.org'], 'label' => 'FONDOS ESA', 'landing' => '/scholarships/', 'dossier' => '', 'brevo_list' => 3],
        'general'     => ['to' => ['offcampus@chanakacademy.org'], 'label' => 'INFO GENERAL', 'landing' => '/', 'brevo_list' => 6],
        'microschool' => ['to' => ['administration@chanakacademy.org'], 'label' => 'MICROSCHOOL', 'landing' => '/microschools/', 'brevo_list' => 6],
        // Colaboración (páginas /unete/): sin lista propia en Brevo, van a la lista General (6).
        'embajador'   => ['to' => ['administration@chanakacademy.org'], 'label' => 'EMBAJADORES', 'landing' => '/unete/embajadores/', 'brevo_list' => 6],
        'mentor'      => ['to' => ['administration@chanakacademy.org'], 'label' => 'MENTORES', 'landing' => '/unete/mentores/', 'brevo_list' => 6],
        // Ruta heredada por si llega tráfico antiguo de alianzas/iglesias.
        // Sin lista propia en Brevo: va a la lista General (6).
        'hub'         => ['to' => ['administration@chanakacademy.org'], 'label' => 'ALIANZAS 2027', 'landing' => '/alianzas/', 'brevo_list' => 6],
    ],
    // Lista Brevo "Chanak | Newsletter": se añade ADEMÁS de la lista del
    // producto cuando el formulario trae opt-in de newsletter.
    'brevo_newsletter_list' => 7,
];

/* Precios internacionales AED (UAE / Dubai) para Dual Diploma. Única fuente
   de verdad, compartida con dual-diploma-uae/index.php. Editar solo en
   _private/commercial-pricing.php. */
$COMMERCIAL_PRICING = include __DIR__ . '/_private/commercial-pricing.php';

/* Autorespuesta al solicitante, por producto. Placeholders: {nombre},
   {landing}, {whatsapp}, {whatsapp_display}. Texto plano. */
$AUTOREPLY = [
    'offcampus' => [
        'subject' => 'Chanak Off-Campus · Recibimos tu solicitud y estos son los siguientes pasos',
        'body' => "Hola {nombre},\n\n"
            . "Hemos recibido tu solicitud para Chanak Off-Campus. La modalidad indicada es: {plan}.\n\n"
            . "Tenemos dos modalidades distintas:\n"
            . "· Guided Homeschool: US$80 al mes como referencia internacional y mentoría mensual con la familia. La matrícula del programa y sus condiciones se confirman para tu país.\n"
            . "· Full Enrollment: matrícula escolar K–12 a tiempo completo, tres sesiones semanales de ELA/English, Life Skills en vivo y mentoría semanal con el estudiante. Colegiatura en USD: K–5 US$275/mes, 6–8 US$320/mes, 9–12 US$365/mes, durante 10 mensualidades. Matrícula anual US$295 por estudiante, una vez por curso.\n"
            . "Full Enrollment también permite 4 pagos trimestrales o un pago de colegiatura anual, siempre en USD. Los materiales externos o cargos aplicables se especifican antes de confirmar.\n\n"
            . "¿Qué sucede ahora?\n"
            . "1. Nuestro equipo revisará país, grado, modalidad y situación académica y responderá en un día hábil.\n"
            . "2. Recibirás por escrito tu propuesta, requisitos, modalidad curricular y calendario de pagos.\n"
            . "3. Si deseas continuar, presentarás la solicitud de matrícula en https://sis.chanakacademy.org/matricula?program=off_campus&scope=international .\n"
            . "4. Tras verificar la documentación y aprobar la propuesta, Admisiones facilitará una factura o enlace de pago correspondiente al expediente. No efectúes pagos desde enlaces generales antes de aprobar el plan.\n"
            . "5. Confirmado el pago aplicable, Chanak organiza diagnóstico, PEI, inducción y accesos según el programa.\n\n"
            . "Programa: {landing}\n"
            . "Tarifas oficiales: https://www.chanakacademy.org/tarifas/\n"
            . "Dossier opcional: {dossier}\n\n"
            . "Esta solicitud no implica admisión ni genera un cargo. Los documentos académicos se emiten al cumplir los requisitos; la acreditación MSA-CESS corresponde a Chanak International Academy K–12.\n\n"
            . "Admisiones Chanak · offcampus@chanakacademy.org",
    ],
    'offcampus_en' => [
        'subject' => 'Chanak Off-Campus · Your inquiry and next enrollment steps',
        'body' => "Dear {nombre},\n\n"
            . "We received your Off-Campus inquiry. Selected pathway: {plan}.\n\n"
            . "Guided Homeschool includes one family mentoring session per month and guided access to the platform (international reference US$80/month; local enrollment conditions are confirmed in writing).\n"
            . "Full Enrollment provides full-time school enrollment, three weekly live Academic English/ELA sessions, live Life Skills and weekly individual student mentoring. USD tuition for 10 months: K–5 US$275/month; grades 6–8 US$320/month; grades 9–12 US$365/month, plus US$295 annual enrollment fee per student. Quarterly or annual tuition options are also available.\n\n"
            . "NEXT STEPS\n"
            . "1. Admissions reviews the student's grade, location and academic background and responds within one business day.\n"
            . "2. You receive a written program quote and list of documents, materials and payment dates.\n"
            . "3. If ready to apply, go to https://sis.chanakacademy.org/matricula?program=off_campus&scope=international .\n"
            . "4. Pay only against the invoice or payment link issued for your approved application; an inquiry is not an enrollment or a payment authorization.\n"
            . "5. After payment confirmation, Chanak arranges assessment, individualized learning plan and onboarding.\n\n"
            . "Program: {landing}\nOfficial tuition: https://www.chanakacademy.org/tarifas/\n"
            . "Optional PDF dossier: {dossier}\n\n"
            . "Chanak Admissions · offcampus@chanakacademy.org",
    ],
    'dual' => [
        'subject' => 'Hemos recibido tu solicitud · Dual Diploma | Chanak Academy',
        'body' => "Hola {nombre},\n\n"
            . "¡Gracias por tu interés en el programa Dual Diploma de Chanak International Academy!\n\n"
            . "Qué pasará ahora:\n"
            . "· En las próximas 24 horas (días laborables) una persona de nuestro equipo te contactará personalmente.\n"
            . "· Revisaremos contigo la compatibilidad con el colegio actual y resolveremos todas tus dudas.\n\n"
            . "Mientras tanto:\n"
            . "· Programa completo: {landing}\n"
            . "· Consulta las tarifas de tu país: https://www.chanakacademy.org/#tarifas\n"
            . "· Programa 100% digital online en plataforma LMS con tutoría académica; no requiere compra de material físico ni libros PACES.\n"
            . "· Diagnóstico académico: €35 (aprox. USD $40). Matrícula: €210 (aprox. USD $240). Mensualidad: desde €110/mes (aprox. USD $126).\n"
            . "· Total desde €1.310/año en 3.º ESO (aprox. USD $1.494). Referencia USD para Panamá u otros países, cambio BCE 1 EUR = 1.1404 USD (redondeado al alza).\n"
            . "Un saludo,\nEquipo Chanak International Academy\n\n"
            . "Chanak Academy is a registered private school with the Florida Department of Education (FLDOE #134620) and accredited by MSA-CESS. IRS 501(c)(3).\n"
            . "Tu hijo no cambia de colegio: añade el diploma de High School Americano convalidando hasta el 75% de créditos según expediente.",
    ],
    'diagnostico' => [
        'subject' => 'Hemos recibido tu solicitud · Diagnóstico Académico | Chanak Academy',
        'body' => "Hola {nombre},\n\n"
            . "¡Gracias por tu interés en el Diagnóstico Académico de Chanak International Academy!\n\n"
            . "Has elegido el mejor primer paso: la evaluación completa (149 preguntas) muestra el nivel real de tu hijo/a "
            . "y con ella recibirás una propuesta personalizada del programa más adecuado.\n\n"
            . "Qué pasará ahora:\n"
            . "· En las próximas 24 horas (días laborables) te contactaremos para coordinar la evaluación.\n\n"
            . "Mientras tanto:\n"
            . "· Toda la información del Diagnóstico (50€): {landing}\n"
            . "Un saludo,\nEquipo Chanak International Academy\n\n"
            . "Colegio privado americano · FLDOE #134620 (registro verificable públicamente) · IRS 501(c)(3)",
    ],
    'florida_pep_ema' => [
        'subject' => 'Hemos recibido tu solicitud · Florida PEP / Home Education (EMA) | Chanak Academy',
        'body' => "Hola {nombre},\n\n"
            . "¡Gracias por tu interés en los servicios de acompañamiento académico K-12 de Chanak (Service ID 20169280 en EMA / Step Up for Students) para familias de educación en el hogar y beca PEP en Florida!\n\n"
            . "Qué pasará ahora:\n"
            . "· En las próximas 24 horas (días laborables) una persona de nuestro equipo te contactará para confirmar el nivel de tu estudiante y orientarte en el procedimiento de reserva directa en EMA.\n"
            . "· Diseñaremos juntos el Plan de Aprendizaje Individualizado (ILP/PEI) y la selección de áreas de refuerzo.\n\n"
            . "Aviso normativo importante:\n"
            . "El programa Chanak Home Education Instructional Program (Service ID 20169280 en EMA / Step Up For Students) proporciona acompañamiento y mentoría complementaria para familias bajo el estatuto de educación en el hogar o beca PEP. Estos servicios son dirigidos por los padres y no constituyen matrícula escolar formal de registro (School of Record), por lo que no incluyen la emisión de transcripts oficiales de escuela privada, créditos escolares transferibles ni diploma de High School. Las familias reciben reportes periódicos de progreso pedagógico y evidencias de aprendizaje para su portafolio anual.\n\n"
            . "Mientras tanto:\n"
            . "· Detalles del servicio y tarifas: {landing}\n"
            . "· En el portal EMA nos encuentras buscando: Chanak International Academy (Entidad legal: Chanak TrainUp Education Inc. · Provider ID 20169280).\n\n"
            . "Un saludo,\nEquipo Chanak International Academy\nFlorida Home Education Instructional Support",
    ],
    'florida_pep_ema_en' => [
        'subject' => 'We have received your application · Florida PEP / Home Education (EMA) | Chanak Academy',
        'body' => "Dear {nombre},\n\n"
            . "Thank you for your interest in Chanak's K-12 instructional support program (Service ID 20169280 on Step Up / EMA) for homeschool and PEP families in Florida!\n\n"
            . "What happens next:\n"
            . "· Within 24 business hours a member of our team will contact you to confirm your student's placement and guide you through the direct EMA booking process.\n"
            . "· We will prepare the Individualized Learning Plan (ILP/PEI) and tailored mentoring pacing.\n\n"
            . "Important Regulatory Notice:\n"
            . "The Chanak Home Education Instructional Program (Step Up EMA Service ID 20169280) provides academic mentoring and parent-directed support. It is not a school-of-record program and does not issue official school transcripts, credits, or a high school diploma. Families receive periodic Academic Progress Reports and portfolio evidence for their annual homeschool evaluation.\n\n"
            . "In the meantime:\n"
            . "· Service details and approved rates: {landing}\n"
            . "· Find us on the EMA portal by searching: Chanak International Academy (Legal entity: Chanak TrainUp Education Inc. · Provider ID 20169280).\n\n"
            . "Kind regards,\nChanak International Academy\nFlorida Home Education Instructional Support",
    ],
    'alabama_choose' => [
        'subject' => 'Información recibida · Alabama CHOOSE | Chanak Academy',
        'body' => "Hola / Hello {nombre},\n\nGracias por tu interés / Thank you for your interest.\nNuestro equipo te contactará para confirmar el servicio, requisitos y cotización en USD. / Our team will contact you to confirm the service, requirements and USD quote.\n\nInformación / Information: {landing}\nLa solicitud de información no confirma matrícula, elegibilidad ni autorización de pago. / This inquiry does not confirm enrollment, eligibility or payment authorization.\n\nEquipo Chanak International Academy",
    ],
    'classwallet' => [
        'subject' => 'Official Invoice Request Received · ClassWallet Direct Pay | Chanak Academy',
        'body' => "Dear {nombre},\n\n"
            . "Thank you for submitting your enrollment and direct pay invoice request with Chanak International Academy (operated by CHANAK TRAINUP EDUCATION INC)!\n\n"
            . "What happens next:\n"
            . "1. Our admissions team is generating your OFFICIAL ITEMIZED PDF INVOICE compliant with your state scholarship regulations (Arizona ESA, Alabama CHOOSE, SC ESTF, or NH EFA).\n"
            . "2. You will receive this invoice via email within 24 business hours.\n"
            . "3. Upload the invoice to your ClassWallet parent portal under 'Pay Vendor' by searching for our approved provider entity:\n"
            . "   CHANAK TRAINUP EDUCATION INC\n"
            . "4. Submit the invoice for payment authorization with your available program funds.\n\n"
            . "If you need immediate assistance or have questions regarding your state ESA account, you can reply directly to this email or reach us at scholarships@chanakacademy.org.\n\n"
            . "Kind regards,\n"
            . "Admissions & State Scholarship Billing\n"
            . "Chanak International Academy · CHANAK TRAINUP EDUCATION INC\n"
            . "FLDOE #134620 · 501(c)(3) Nonprofit",
    ],
    'general' => [
        'subject' => 'Chanak International Academy · Recibimos tu consulta',
        'body' => "Hola {nombre},\n\n"
            . "Gracias por escribir a Chanak International Academy. Hemos recibido tu solicitud y una persona de Admisiones te responderá en un día hábil.\n\n"
            . "¿Qué puedes estudiar con nosotros?\n"
            . "· Off-Campus K–12: Guided Homeschool (la familia lidera, mentoría familiar mensual) o Full Enrollment (matrícula escolar completa, clases ELA/English, Life Skills y mentoría semanal).\n"
            . "· Dual Diploma (grados 9–12): segunda ruta estadounidense sin dejar el colegio local, con auditoría de créditos y Plan de Ruta individual.\n"
            . "· Microschool & Academic Partnerships: alianzas institucionales para comunidades, colegios e iglesias.\n\n"
            . "Full Enrollment tiene el mismo precio nominal en USD para todos los países: K–5 US$275/mes, 6–8 US$320/mes y 9–12 US$365/mes durante 10 meses; matrícula anual US$295 por estudiante. Guided Homeschool y Dual Diploma tienen tarifas y condiciones distintas según programa y país.\n"
            . "Consulta las tarifas oficiales: {site}/tarifas/\n"
            . "Off-Campus: {site}/off-campus/\n"
            . "Dual Diploma: {site}/dual-diploma/\n"
            . "Microschools: {site}/microschools/\n"
            . "Presentaciones opcionales: {site}/dossiers/\n\n"
            . "La solicitud de información es gratuita y no constituye matrícula ni realiza un cobro. La evaluación diagnóstica, si se contrata como servicio independiente, tiene sus propias condiciones. El expediente, condiciones y pagos se confirman según la modalidad elegida.\n\n"
            . "Chanak International Academy · Acreditada por MSA-CESS para K–12 · FLDOE #134620 (registro de escuela privada)\n"
            . "Un saludo,\nAdmisiones Chanak",
    ],
    'hub' => [
        'subject' => 'Hemos recibido tu solicitud · Alianzas | Chanak Academy',
        'body' => "Hola {nombre},\n\n"
            . "Gracias por tu interés en las alianzas educativas de Chanak International Academy.\n\n"
            . "Nuestro equipo institucional revisará tu mensaje y te contactará para abrir la conversación.\n\n"
            . "Un saludo,\nEquipo Chanak International Academy",
    ],
    'microschool' => [
        'subject' => 'Hemos recibido tu solicitud · Microschools | Chanak Academy',
        'body' => "Hola {nombre},\n\n"
            . "¡Gracias por tu interés en las alianzas y comunidades Microschool de Chanak International Academy!\n\n"
            . "Qué pasará ahora:\n"
            . "· Nuestro equipo directivo e institucional revisará la información de tu comunidad o proyecto.\n"
            . "· Nos pondremos en contacto contigo en las próximas 24-48 horas laborables para coordinar una conversación inicial.\n\n"
            . "Mientras tanto, puedes consultar la información institucional de referencia:\n"
            . "· Microschools (Comunidades y Familias): https://www.chanakacademy.org/microschools/\n"
            . "· Apertura de Microschools (Organizaciones y Centros): https://www.chanakacademy.org/open-a-microschool/\n\n"
            . "Un saludo,\nEquipo Chanak International Academy\n\n"
            . "Chanak International Academy · Private School FLDOE #134620 · Acreditada por MSA-CESS.",
    ],
    'embajador' => [
        'subject' => 'Hemos recibido tu solicitud · Programa de Embajadores | Chanak Academy',
        'body' => "Hola {nombre},\n\n"
            . "Gracias por tu interés en el Programa de Embajadores de Chanak International Academy.\n\n"
            . "Revisamos cada solicitud y te responderemos por correo con la decisión. En este paso no pedimos datos bancarios ni documentos de identidad.\n\n"
            . "Recuerda: las personas o familias que reciben fondos de un programa estatal de educación no pueden participar en el programa.\n\n"
            . "{ambassador_receipt}Materiales del programa: {site}/unete/embajadores/#materiales\n"
            . "Carpeta general del programa: {ambassador_kit}\n"
            . "Si Google Drive te pide acceso, solicítalo con tu correo. También puedes consultar los dossiers públicos: {site}/dossiers/\n"
            . "Si aprobamos tu solicitud y se firma el acuerdo, te enviaremos tu código y tus enlaces personales de matrícula.\n\n"
            . "Más información: {landing}\n\n"
            . "Un saludo,\nEquipo Chanak International Academy\n\n"
            . "Chanak International Academy · Escuela privada registrada en Florida (FLDOE #134620) · Acreditada por MSA-CESS.",
    ],
    'embajador_en' => [
        'subject' => 'We received your application · Ambassador Program | Chanak Academy',
        'body' => "Hello {nombre},\n\n"
            . "Thank you for your interest in the Chanak International Academy Ambassador Program.\n\n"
            . "We review every application and will reply by email with our decision. At this step we do not ask for bank details or identity documents.\n\n"
            . "Please remember: people or families who receive funds from a state education program cannot participate in the program.\n\n"
            . "{ambassador_receipt}Program materials: {site}/en/join/ambassadors/#materiales\n"
            . "Ambassador program folder: {ambassador_kit}\n"
            . "If Google Drive asks for access, request it using your email address. Public brochures are also available: {site}/dossiers/\n"
            . "Once your application is approved and your agreement is signed, we will send your referral code and personal enrollment links.\n\n"
            . "More information: {site}/en/join/ambassadors/\n\n"
            . "Kind regards,\nChanak International Academy\n\n"
            . "Chanak International Academy · Private school registered in Florida (FLDOE #134620) · Accredited by MSA-CESS.",
    ],
    'mentor' => [
        'subject' => 'Hemos recibido tu mensaje · Mentores y colaboradores | Chanak Academy',
        'body' => "Hola {nombre},\n\n"
            . "Gracias por querer acompañar a estudiantes con Chanak International Academy.\n\n"
            . "Nuestro equipo revisará tu mensaje y te escribirá para proponerte una primera conversación. Los requisitos, la formación y las condiciones se confirman en la entrevista.\n\n"
            . "Más información: {landing}\n\n"
            . "Un saludo,\nEquipo Chanak International Academy\n\n"
            . "Chanak International Academy · Escuela privada registrada en Florida (FLDOE #134620) · Acreditada por MSA-CESS.",
    ],
    'mentor_en' => [
        'subject' => 'We received your message · Mentors and collaborators | Chanak Academy',
        'body' => "Hello {nombre},\n\n"
            . "Thank you for wanting to walk alongside students with Chanak International Academy.\n\n"
            . "Our team will review your message and write to propose a first conversation. Requirements, training and terms are confirmed in the interview.\n\n"
            . "More information: {site}/en/join/mentors/\n\n"
            . "Kind regards,\nChanak International Academy\n\n"
            . "Chanak International Academy · Private school registered in Florida (FLDOE #134620) · Accredited by MSA-CESS.",
    ],
    // Autorespuesta específica cuando el lead llega desde /matricula/ (alta intención y continuidad con SIS).
    'matricula' => [
        'subject' => '[Folio {folio}] ¡Bienvenida a Chanak International Academy!',
        'body' => "Hola {nombre},\n\n"
            . "¡Te damos una cálida bienvenida a la familia Chanak! Hemos recibido la solicitud de matrícula para {estudiante} y nos alegra acompañaros en este camino.\n\n"
            . "DATOS REGISTRADOS:\n"
            . "· Folio de referencia: {folio}\n"
            . "· Programa: {servicio}\n"
            . "{linea_hub}\n"
            . "PRÓXIMOS PASOS:\n"
            . "{pasos}\n\n"
            . "La solicitud no constituye admisión definitiva ni autoriza cargos hasta completar los pasos anteriores.\n\n"
            . "Puedes responder directamente a este correo con cualquier duda o documento.\n\n"
            . "Con cariño,\n"
            . "Equipo de Admisiones · Chanak International Academy\n"
            . "FLDOE #134620 · Acreditada por MSA-CESS · 501(c)(3)",
    ],
    'matricula_en' => [
        'subject' => '[Folio {folio}] Welcome to Chanak International Academy!',
        'body' => "Dear {nombre},\n\n"
            . "A warm welcome to the Chanak family! We have received the enrollment application for {estudiante} and we are glad to walk this path with you.\n\n"
            . "APPLICATION DETAILS:\n"
            . "· Folio Reference: {folio}\n"
            . "· Program: {servicio}\n"
            . "{linea_hub}\n"
            . "NEXT STEPS:\n"
            . "{pasos}\n\n"
            . "This application is not a final admission and does not authorize charges until the steps above are completed.\n\n"
            . "You can reply directly to this email with any question or document.\n\n"
            . "Warmly,\n"
            . "Admissions Team · Chanak International Academy\n"
            . "FLDOE #134620 · Accredited by MSA-CESS · 501(c)(3)",
    ],
    // Autorespuesta en inglés para leads UAE/Dubai del Dual Diploma
    // (International Admissions). Placeholders: {nombre}, {landing},
    // {dossier}, {whatsapp}, {whatsapp_display}.
    'dual_uae' => [
        'subject' => 'Chanak International Academy – U.S. Dual Diploma Information',
        'body' => "Dear {nombre},\n\n"
            . "Thank you for your interest in the Chanak International Academy U.S. Dual Diploma.\n\n"
            . "We have received your request and our International Admissions team will review your information and contact you shortly.\n\n"
            . "In the meantime, you can review the information pack for your region below:\n"
            . "· Program page: {landing}\n"
            . "· Information pack (PDF): {dossier}\n\n"
            . "Please note: your information has been received. Eligibility is confirmed during the admissions process, not before.\n\n"
            . "Kind regards,\nChanak International Academy\nInternational Admissions\n\n"
            . "FLDOE #134620 (publicly verifiable) · Accredited by MSA-CESS · Nonprofit 501(c)(3)",
    ],
    'dual_dubai' => [
        'subject' => 'Chanak International Academy – U.S. Dual Diploma Information',
        'body' => "Dear {nombre},\n\n"
            . "Thank you for your interest in the Chanak International Academy U.S. Dual Diploma.\n\n"
            . "We have received your request and our International Admissions team will review your information and contact you shortly.\n\n"
            . "In the meantime, you can review the information pack for Dubai below:\n"
            . "· Program page: {landing}\n"
            . "· Information pack (PDF): {dossier}\n\n"
            . "Please note: your information has been received. Eligibility is confirmed during the admissions process, not before.\n\n"
            . "Kind regards,\nChanak International Academy\nInternational Admissions\n\n"
            . "FLDOE #134620 (publicly verifiable) · Accredited by MSA-CESS · Nonprofit 501(c)(3)",
    ],
];

/* ══════════════════════════════════════════════════════════════════
   UTILIDADES
   ══════════════════════════════════════════════════════════════════ */

function respond_json(int $status, array $payload): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=UTF-8');
    echo json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function clean_value($value): string
{
    if (is_bool($value)) {
        return $value ? 'Si' : 'No';
    }
    if (is_array($value)) {
        $value = implode(', ', array_map('clean_value', $value));
    }
    $value = trim((string) $value);
    $value = strip_tags($value);
    $value = preg_replace('/[\r\n\t]+/', ' ', $value) ?? $value;
    return substr($value, 0, 4000);
}

function first_value(array $data, array $keys): string
{
    foreach ($keys as $key) {
        if (isset($data[$key]) && clean_value($data[$key]) !== '') {
            return clean_value($data[$key]);
        }
    }
    return '';
}

function contains_any(string $text, array $needles): bool
{
    foreach ($needles as $needle) {
        if (strpos($text, $needle) !== false) {
            return true;
        }
    }
    return false;
}

/**
 * Detecta la región comercial internacional (UAE / Dubai) a partir del
 * país y la ciudad enviados en el formulario. Ciudad "Dubai" manda sobre
 * el país (commercial_region = Dubai); cualquier otra ciudad de Emiratos
 * cae en commercial_region = UAE. Devuelve '' si no aplica (todo lo demás
 * sigue el flujo estándar en español/EUR sin cambios).
 */
function detect_commercial_region(string $country, string $city): string
{
    $plainCity = strtolower(str_replace(['á', 'Á', 'í', 'Í'], ['a', 'a', 'i', 'i'], $city));
    if (strpos($plainCity, 'dubai') !== false) {
        return 'Dubai';
    }

    $plainCountry = strtolower(str_replace(['á', 'Á', 'é', 'É'], ['a', 'a', 'e', 'e'], $country));
    $uaeNeedles = ['uae', 'u.a.e', 'united arab emirates', 'emiratos arabes unidos', 'emiratos'];
    if (contains_any($plainCountry, $uaeNeedles)) {
        return 'UAE';
    }

    return '';
}

/**
 * Matrícula: nombre legible del hub/programa estatal (nunca códigos internos).
 * Alabama no nombra ClassWallet ni "CHOOSE" (regla de documentos de ese estado).
 */
function chanak_hub_label(string $hub, bool $en): string
{
    $map = [
        'FL-STEPUP-EMA' => ['Florida · Step Up for Students (EMA)', 'Florida · Step Up for Students (EMA)'],
        'AL-CHOOSE-CW'  => ['Alabama · programa estatal de becas', 'Alabama · state scholarship program'],
        'AZ-ESA-CW'     => ['Arizona · ESA (ClassWallet)', 'Arizona · ESA (ClassWallet)'],
        'UT-UFA-ODY'    => ['Utah · Utah Fits All (Odyssey)', 'Utah · Utah Fits All (Odyssey)'],
        'WY-ESA-ODY'    => ['Wyoming · ESA (Odyssey)', 'Wyoming · ESA (Odyssey)'],
        'NH-EFA-CW'     => ['New Hampshire · EFA (ClassWallet)', 'New Hampshire · EFA (ClassWallet)'],
        'AR-LEARNS-EFA' => ['Arkansas · LEARNS / EFA', 'Arkansas · LEARNS / EFA'],
        'SC-ESTF-CW'    => ['South Carolina · ESTF (ClassWallet)', 'South Carolina · ESTF (ClassWallet)'],
    ];
    return isset($map[$hub]) ? $map[$hub][$en ? 1 : 0] : '';
}

/** Tipo de flujo de matrícula: offcampus | dual | adult | esa_cw | esa_ody | esa_ema | esa_other. */
function chanak_matricula_flow(string $programa, string $hub): string
{
    $programa = strtolower($programa);
    if ($programa === 'esa') {
        if (in_array($hub, ['AZ-ESA-CW', 'NH-EFA-CW', 'SC-ESTF-CW'], true)) { return 'esa_cw'; }
        if (in_array($hub, ['UT-UFA-ODY', 'WY-ESA-ODY'], true)) { return 'esa_ody'; }
        if ($hub === 'FL-STEPUP-EMA') { return 'esa_ema'; }
        return 'esa_other';
    }
    if (strpos($programa, 'dual') !== false) { return 'dual'; }
    if (strpos($programa, 'adult') !== false) { return 'adult'; }
    return 'offcampus';
}

/** Texto del paso a paso (sin precios, sin PII). */
function chanak_matricula_steps(string $flow, bool $en): string
{
    $common = $en
        ? ["Diagnostic test: a short online assessment to see the student's real level.",
           "Individual Education Plan (IEP/PEI): we build it with you from the diagnostic, under our 60/20/20 model and Mastery Learning.",
           "Enrollment contract: you review and sign it electronically.",
           "Admission letter: issued once the file is complete.",
           "Instructions: access to the platform, mentor and Life Skills schedule."]
        : ["Prueba diagnóstica: una evaluación breve en línea para conocer el nivel real del estudiante.",
           "Plan Educativo Individual (PEI): lo construimos contigo a partir del diagnóstico, con el modelo 60/20/20 y Mastery Learning.",
           "Contrato de matrícula: lo revisas y lo firmas de forma electrónica.",
           "Carta de admisión: se emite cuando el expediente está completo.",
           "Instructivos: acceso a la plataforma, mentor y horario de Life Skills."];
    if ($flow === 'esa_ema') {
        // Florida EMA: programa de instrucción en casa (no es escuela de registro): acuerdo de servicios, sin carta de admisión.
        $common = $en
          ? ["Initial assessment: a short online diagnostic to see the student's real level.",
             "Individual learning plan: we build it with you from the assessment.",
             "Service agreement: you review and sign it electronically. This is a parent-directed home education service, not full-time enrollment.",
             "Instructions: access to the platform, mentor and Life Skills schedule."]
          : ["Evaluación inicial: un diagnóstico breve en línea para conocer el nivel real del estudiante.",
             "Plan de aprendizaje individual: lo construimos contigo a partir de la evaluación.",
             "Acuerdo de servicios: lo revisas y lo firmas de forma electrónica. Es un servicio de educación en casa dirigido por los padres, no una matrícula a tiempo completo.",
             "Instructivos: acceso a la plataforma, mentor y horario de Life Skills."];
    }

    $first = [];
    switch ($flow) {
        case 'dual':
            $first = $en
              ? ["The family will be contacted by our team within 24 business hours to confirm details. Please keep your student's latest report card handy for credit validation (Dual Diploma: your child stays in their current school).",
                 "Enrollment: your coordinator confirms the amounts and sends the payment link. No automatic charges are made."]
              : ["Nuestro equipo se pondrá en contacto contigo en 24 horas laborables para confirmar los datos. Ten a mano el último boletín de notas para la convalidación (Dual Diploma: tu hijo/a sigue en su colegio actual).",
                 "Matrícula: tu coordinador confirma los importes y te envía el enlace de pago. No se hace ningún cargo automático."];
            break;
        case 'adult':
            $first = $en
              ? ["Our team will contact you within 24 business hours. Have your previous transcripts ready for credit review.",
                 "Enrollment: your coordinator confirms the amounts and sends the payment link. No automatic charges are made."]
              : ["Nuestro equipo se pondrá en contacto contigo en 24 horas laborables. Ten a mano tus certificados de estudios previos para la revisión de créditos.",
                 "Matrícula: tu coordinador confirma los importes y te envía el enlace de pago. No se hace ningún cargo automático."];
            break;
        case 'esa_cw':
            $first = $en
              ? ["Our team will contact you within 24 business hours to confirm the student and the approved service.",
                 "We send you our itemized invoice (invoice number, student, services, service dates, amounts and total).",
                 "You upload that invoice in YOUR ClassWallet account (parent side) as a payment request. Never share your account login with us.",
                 "The state reviews and, if approved, pays Chanak directly; approval usually takes about 7 to 10 days from your order. Invoices may cover up to one quarter in advance. Approval depends on the state and the review of the service; we cannot guarantee payment."]
              : ["Nuestro equipo se pondrá en contacto contigo en 24 horas laborables para confirmar al estudiante y el servicio aprobado.",
                 "Te enviamos nuestra factura detallada (número de factura, estudiante, servicios, fechas de servicio, importes y total).",
                 "Tú subes esa factura en TU cuenta de ClassWallet (lado del padre) como solicitud de pago. Nunca compartas con nosotros tu usuario o contraseña.",
                 "El estado la revisa y, si la aprueba, paga directamente a Chanak; la aprobación suele tardar entre 7 y 10 días desde tu pedido. Se puede facturar hasta un trimestre por adelantado. La aprobación depende del estado y de la revisión del servicio; no podemos garantizar el pago."];
            break;
        case 'esa_ody':
            $first = $en
              ? ["Our team will contact you within 24 business hours to confirm the student and the approved service.",
                 "We send you the payment link/order published for your state's Odyssey marketplace, with the itemized description of the service.",
                 "You complete the purchase from YOUR Odyssey account. Never share your account login with us.",
                 "Approval and payment depend on the state program and its review of the service; we cannot guarantee payment."]
              : ["Nuestro equipo se pondrá en contacto contigo en 24 horas laborables para confirmar al estudiante y el servicio aprobado.",
                 "Te enviamos el enlace de pago/orden publicado para el marketplace Odyssey de tu estado, con la descripción detallada del servicio.",
                 "Tú completas la compra desde TU cuenta de Odyssey. Nunca compartas con nosotros tu usuario o contraseña.",
                 "La aprobación y el pago dependen del programa estatal y de su revisión del servicio; no podemos garantizar el pago."];
            break;
        case 'esa_ema':
            $first = $en
              ? ["Our team will contact you within 24 business hours to confirm the student and the service.",
                 "Chanak is registered as a provider in EMA (Step Up for Students). We tell you which service of our EMA catalog to select, and send you the supporting documentation you may need.",
                 "You make the request from YOUR EMA account: direct payment (after the service is delivered) or reimbursement with our documents. Never share your account login with us.",
                 "Approval depends on Step Up for Students and the review of each service; we cannot guarantee payment."]
              : ["Nuestro equipo se pondrá en contacto contigo en 24 horas laborables para confirmar al estudiante y el servicio.",
                 "Chanak está registrado como proveedor en EMA (Step Up for Students). Te indicamos qué servicio de nuestro catálogo EMA seleccionar y te enviamos la documentación de soporte que puedas necesitar.",
                 "Tú haces la solicitud desde TU cuenta de EMA: pago directo (una vez prestado el servicio) o reembolso con nuestros documentos. Nunca compartas con nosotros tu usuario o contraseña.",
                 "La aprobación depende de Step Up for Students y de la revisión de cada servicio; no podemos garantizar el pago."];
            break;
        case 'esa_other':
            $first = $en
              ? ["Our team will contact you within 24 business hours to confirm the student and the approved service.",
                 "We send you our itemized invoice and the instructions for your state's scholarship platform, where you upload it from YOUR account. Never share your account login with us.",
                 "Approval and payment depend on the state program; we cannot guarantee payment."]
              : ["Nuestro equipo se pondrá en contacto contigo en 24 horas laborables para confirmar al estudiante y el servicio aprobado.",
                 "Te enviamos nuestra factura detallada y las instrucciones de la plataforma de becas de tu estado, donde la subes desde TU cuenta. Nunca compartas con nosotros tu usuario o contraseña.",
                 "La aprobación y el pago dependen del programa estatal; no podemos garantizar el pago."];
            break;
        default:
            $first = $en
              ? ["Our team will contact you within 24 business hours to confirm details.",
                 "Enrollment: your coordinator confirms the amounts and sends the payment link. No automatic charges are made."]
              : ["Nuestro equipo se pondrá en contacto contigo en 24 horas laborables para confirmar los datos.",
                 "Matrícula: tu coordinador confirma los importes y te envía el enlace de pago. No se hace ningún cargo automático."];
    }
    $steps = array_merge($first, $common);
    $out = [];
    foreach ($steps as $i => $t) { $out[] = ($i + 1) . '. ' . $t; }
    return implode("\n", $out);
}

function private_dir(): string
{
    $dir = __DIR__ . '/_private';
    if (!is_dir($dir)) {
        @mkdir($dir, 0755);
    }
    // Doble protección: la carpeta también está bloqueada desde el .htaccess raíz.
    $ht = $dir . '/.htaccess';
    if (!file_exists($ht)) {
        @file_put_contents($ht, "Require all denied\nDeny from all\n");
    }
    return $dir;
}

function log_mail_error(string $message): void
{
    $line = '[' . date('Y-m-d H:i:s T') . '] ' . $message . "\n";
    @file_put_contents(private_dir() . '/mail-errors.log', $line, FILE_APPEND | LOCK_EX);
}

function brevo_key(): string
{
    $file = private_dir() . '/brevo-key.php';
    if (is_file($file)) {
        $key = @include $file;
        if (is_string($key) && trim($key) !== '') {
            return trim($key);
        }
    }
    return '';
}

function log_brevo(string $message): void
{
    $line = '[' . date('Y-m-d H:i:s T') . '] ' . $message . "\n";
    @file_put_contents(private_dir() . '/brevo.log', $line, FILE_APPEND | LOCK_EX);
}

/**
 * Crea o actualiza el contacto en Brevo y lo suscribe a las listas indicadas.
 * No bloquea el flujo: el lead ya está en leads.csv; cualquier fallo queda
 * en /_private/brevo.log. Si el teléfono no es válido para Brevo (HTTP 400),
 * se reintenta sin el atributo SMS para no perder el contacto.
 */
function brevo_add_contact(string $email, string $name, string $phone, array $listIds, array $extraAttributes = []): bool
{
    $key = brevo_key();
    if ($key === '' || !function_exists('curl_init') || !$listIds) {
        return false;
    }

    // Atributos según la cuenta Brevo de Chanak (español): NOMBRE / WHATSAPP / SMS.
    // $extraAttributes añade PAIS / CIUDAD / REGION_COMERCIAL para leads
    // internacionales (UAE/Dubai) sin afectar al resto de contactos.
    $attributes = $extraAttributes;
    if ($name !== '') {
        $attributes['NOMBRE'] = $name;
    }
    $sms = preg_replace('/[^0-9+]/', '', $phone) ?? '';
    if ($sms !== '' && preg_match('/^\+?[0-9]{9,15}$/', $sms)) {
        $tel = $sms[0] === '+' ? $sms : '+34' . $sms;
        $attributes['SMS']      = $tel;
        $attributes['WHATSAPP'] = $tel;
    }

    $post = function (array $payload) use ($key): array {
        $ch = curl_init('https://api.brevo.com/v3/contacts');
        curl_setopt_array($ch, [
            CURLOPT_POST           => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT        => 12,
            CURLOPT_HTTPHEADER     => [
                'accept: application/json',
                'api-key: ' . $key,
                'content-type: application/json',
            ],
            CURLOPT_POSTFIELDS     => json_encode($payload, JSON_UNESCAPED_UNICODE),
        ]);
        $body   = (string) curl_exec($ch);
        $status = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        $err    = curl_error($ch);
        curl_close($ch);
        return [$status, $body, $err];
    };

    $payload = [
        'email'         => $email,
        'listIds'       => array_values(array_unique($listIds)),
        'updateEnabled' => true,
    ];
    if ($attributes) {
        $payload['attributes'] = $attributes;
    }

    [$status, $body, $err] = $post($payload);
    if ($status >= 200 && $status < 300) {
        return true;
    }

    // Reintento sin teléfono: Brevo rechaza la petición entera si el número
    // no pasa su validación, y preferimos el contacto sin teléfono a nada.
    if ($status === 400 && isset($payload['attributes']['SMS'])) {
        unset($payload['attributes']['SMS'], $payload['attributes']['WHATSAPP']);
        if (!$payload['attributes']) {
            unset($payload['attributes']);
        }
        [$status, $body, $err] = $post($payload);
        if ($status >= 200 && $status < 300) {
            log_brevo('Contacto ' . $email . ' añadido sin SMS (telefono rechazado por Brevo)');
            return true;
        }
    }

    log_brevo('FALLO contacto ' . $email . ' listas=' . implode(',', $listIds)
        . ' HTTP ' . $status . ' ' . $err . ' ' . substr($body, 0, 300));
    return false;
}

/**
 * Envía un correo de texto plano. Devuelve true si algún método lo aceptó.
 * 1) API de Brevo si hay clave en /_private/brevo-key.php (recomendado:
 *    evita problemas SPF al enviar "desde" un dominio con correo en Google).
 * 2) mail() de Hostinger como respaldo.
 */
function send_email(array $to, string $subject, string $body, string $fromEmail, string $fromName, string $replyTo, ?array $attachment = null): bool
{
    $key = brevo_key();
    if ($key !== '' && function_exists('curl_init')) {
        $payload = [
            'sender'      => ['email' => $fromEmail, 'name' => $fromName],
            'to'          => array_map(fn($e) => ['email' => $e], $to),
            'replyTo'     => ['email' => $replyTo],
            'subject'     => $subject,
            'textContent' => $body,
        ];
        if ($attachment !== null) {
            $payload['attachment'] = [['name' => $attachment['name'], 'content' => base64_encode($attachment['bytes'])]];
        }
        $ch = curl_init('https://api.brevo.com/v3/smtp/email');
        curl_setopt_array($ch, [
            CURLOPT_POST           => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT        => 12,
            CURLOPT_HTTPHEADER     => [
                'accept: application/json',
                'api-key: ' . $key,
                'content-type: application/json',
            ],
            CURLOPT_POSTFIELDS     => json_encode($payload, JSON_UNESCAPED_UNICODE),
        ]);
        curl_exec($ch);
        $status = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        $err    = curl_error($ch);
        curl_close($ch);
        if ($status >= 200 && $status < 300) {
            return true;
        }
        log_mail_error('Brevo fallo (HTTP ' . $status . ' ' . $err . ') para: ' . implode(',', $to) . ' — se intenta mail()');
    }

    $encodedSubject = '=?UTF-8?B?' . base64_encode($subject) . '?=';
    $contentType = 'text/plain; charset=UTF-8';
    if ($attachment !== null) {
        $boundary = 'chanak-' . bin2hex(random_bytes(16));
        $contentType = 'multipart/mixed; boundary="' . $boundary . '"';
        $body = "--{$boundary}\r\nContent-Type: text/plain; charset=UTF-8\r\n"
            . "Content-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($body))
            . "--{$boundary}\r\nContent-Type: application/pdf\r\n"
            . "Content-Transfer-Encoding: base64\r\n" . 'Content-Disposition: attachment; filename="' . $attachment['name'] . '"' . "\r\n\r\n"
            . chunk_split(base64_encode($attachment['bytes'])) . "--{$boundary}--\r\n";
    }
    $headers = implode("\r\n", [
        'MIME-Version: 1.0',
        'Content-Type: ' . $contentType,
        'From: ' . $fromName . ' <' . $fromEmail . '>',
        'Reply-To: ' . $replyTo,
        'X-Mailer: PHP/' . phpversion(),
    ]);
    $toHeader = implode(', ', $to);
    return @mail($toHeader, $encodedSubject, $body, $headers);
}

/* ══════════════════════════════════════════════════════════════════
   ENTRADA
   ══════════════════════════════════════════════════════════════════ */

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'OPTIONS') {
    respond_json(204, ['ok' => true]);
}

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'POST') {
    respond_json(200, [
        'ok'      => true,
        'success' => true,
        'message' => 'Endpoint activo para formularios Chanak.',
    ]);
}

$raw         = file_get_contents('php://input') ?: '';
$contentType = $_SERVER['CONTENT_TYPE'] ?? '';
$data        = [];

if (stripos($contentType, 'application/json') !== false && $raw !== '') {
    $decoded = json_decode($raw, true);
    if (is_array($decoded)) {
        $data = $decoded;
    }
} else {
    $data = $_POST;
    if (!$data && $raw !== '') {
        parse_str($raw, $parsed);
        if (is_array($parsed)) {
            $data = $parsed;
        }
    }
}

if (!is_array($data) || !$data) {
    respond_json(422, [
        'ok'      => false,
        'success' => false,
        'message' => 'No se recibieron datos del formulario.',
    ]);
}

/* Honeypot antispam: si un bot rellena estos campos, respondemos éxito
   sin guardar ni enviar nada. */
$honeypot = first_value($data, ['website', 'url', 'company_website']);
if ($honeypot !== '') {
    respond_json(200, ['ok' => true, 'success' => true, 'message' => 'Solicitud recibida.']);
}

$email = first_value($data, ['email', 'guardianEmail', 'guardian_email', 'tutEmail', 'correo', 'mail']);
if ($email === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    respond_json(422, [
        'ok'      => false,
        'success' => false,
        'message' => 'Por favor indica un email valido.',
    ]);
}

$name    = first_value($data, ['nombre', 'nombre_padre', 'responsable_nombre', 'guardianFullName', 'guardianName', 'guardian_name', 'tutNombre', 'name', 'estudiante_nombre', 'studentFullName', 'parent_name']);
$phone   = first_value($data, ['whatsapp', 'telefono', 'phone', 'guardianPhone', 'guardian_phone', 'tutTel', 'tel']);
$country = first_value($data, ['pais', 'country', 'pais_residencia', 'pais_responsable', 'estudiante_pais']);
$city    = first_value($data, ['ciudad', 'city']);

/* ── Validación específica en servidor para el Hub de Becas (/scholarships/) ── */
$isScholarshipsHub = (
    first_value($data, ['necesidad']) === 'classwallet' ||
    stripos(first_value($data, ['origen', 'origin']), 'scholarships') !== false ||
    stripos($_SERVER['HTTP_REFERER'] ?? '', '/scholarships') !== false
);

if ($isScholarshipsHub) {
    if (trim($name) === '') {
        respond_json(422, [
            'ok'      => false,
            'success' => false,
            'message' => 'Por favor indica tu nombre completo.',
        ]);
    }
    $stateVal = first_value($data, ['state', 'estado', 'residence_state']);
    if (trim($stateVal) === '') {
        respond_json(422, [
            'ok'      => false,
            'success' => false,
            'message' => 'Por favor selecciona tu estado de residencia.',
        ]);
    }
    $consentVal = strtolower(first_value($data, ['consentimiento_consulta', 'privacy', 'fPrivacy', 'consent']));
    if (!in_array($consentVal, ['si', 'sí', 'yes', 'on', 'true', '1'], true)) {
        respond_json(422, [
            'ok'      => false,
            'success' => false,
            'message' => 'Por favor acepta la casilla de consentimiento para continuar.',
        ]);
    }
}
$situacionEducativa = first_value($data, ['situacion_educativa', 'currentSituation']);
$etapaEducativa     = first_value($data, ['etapa_educativa', 'educationStage']);
$utmSource   = first_value($data, ['utm_source']);
$utmMedium   = first_value($data, ['utm_medium']);
$utmCampaign = first_value($data, ['utm_campaign']);
$utmContent  = first_value($data, ['utm_content']);
$utmTerm     = first_value($data, ['utm_term']);

$folio       = first_value($data, ['folio', 'application_id', 'folio_id']);
$hub         = first_value($data, ['hub', 'hub_id', 'state_hub', 'hub_name']);
$studentName = first_value($data, ['student_name', 'estudiante_nombre', 'studentFullName', 'student_first_name']);
$service     = first_value($data, ['service', 'servicio', 'programa', 'program']);
$lang        = strtolower(first_value($data, ['language', 'lang', 'idioma', 'idioma_preferido', 'preferred_language'])) ?: 'es';

/* ── Enrutamiento por producto ──
   1º el campo explícito 'necesidad' del formulario de la home;
   2º detección por texto (landings compiladas y rutas antiguas). */
require_once __DIR__ . '/_private/dossier-routing.php';
$route = chanak_resolve_route($data, $_SERVER['HTTP_REFERER'] ?? '');

$routeCfg = $CONFIG['routes'][$route];
$routeCfg['to'] = chanak_route_recipients($route);
$label    = $routeCfg['label'];
$ambassadorReceipt = null;
$isAmbassadorSignature = $route === 'embajador' && (
    isset($data['version_acuerdo']) || isset($data['firma_acuerdo'])
    || first_value($data, ['flujo']) === 'firma-embajadores'
);
if ($isAmbassadorSignature) {
    require_once __DIR__ . '/_private/ambassador-agreement.php';
    $signatureError = chanak_ambassador_signature_error($data);
    if ($signatureError !== null) {
        respond_json(422, ['ok' => false, 'success' => false, 'error_code' => $signatureError]);
    }
    $signLanguage = strpos($lang, 'en') === 0 ? 'en' : 'es';
    $agreementPath = CHANAK_AMBASSADOR_AGREEMENTS[$signLanguage];
    $agreementHash = is_readable(__DIR__ . $agreementPath) ? hash_file('sha256', __DIR__ . $agreementPath) : false;
    $folio = 'AMB-' . strtoupper(bin2hex(random_bytes(6)));
    $ambassadorReceipt = [
        'reference' => $folio,
        'signed_at_utc' => gmdate('Y-m-d H:i:s') . ' UTC',
        'version' => CHANAK_AMBASSADOR_AGREEMENT_VERSION,
        'sha256' => $agreementHash,
        'agreement_url' => $CONFIG['site_url'] . $agreementPath,
        'language' => $signLanguage,
        'form_name' => $name,
        'signature' => clean_value($data['firma_acuerdo']),
        'email' => $email,
        'country' => $country,
        'city' => $city,
        'organization' => first_value($data, ['organizacion']),
        'type' => clean_value($data['tipo_embajador']),
        'message' => clean_value($data['mensaje']),
        'declared_no_state_funds' => true,
        'accepted_program_terms_and_disclosure' => true,
        'accepted_privacy' => true,
        'consented_to_sign' => true,
        'status' => 'pending_chanak_review',
    ];
    if (!$agreementHash || !chanak_store_ambassador_signature($ambassadorReceipt, private_dir())) {
        log_mail_error('No se pudo guardar la firma de embajadores: ' . $folio);
        respond_json(503, ['ok' => false, 'success' => false, 'error_code' => 'agreement_storage']);
    }
}

/* Lead de MATRÍCULA (viene de /matricula/): alta intención — se marca en el
   asunto y usa autorespuesta propia. El enrutamiento y la lista Brevo siguen
   siendo los del programa. */
$esMatricula = $route !== 'embajador' && contains_any(strtolower(implode(' ', [
    first_value($data, ['origen', 'origin']),
    $_SERVER['HTTP_REFERER'] ?? '',
])), ['matricula', 'matrícula']);
if ($esMatricula) {
    $label = 'MATRICULA · ' . $label;
}

/* ── Región comercial internacional (UAE / Dubai) ──
   Solo se activa dentro de la ruta 'dual' (Off-Campus y el resto de
   productos no se ven afectados: Test Case 4 del brief). Cuando aplica,
   cambia la autorespuesta a inglés y el dossier/precio a AED; el resto del
   flujo (CSV, correo interno, Brevo) sigue exactamente igual, solo con el
   dato de región añadido. */
$commercialRegion = $route === 'dual' ? detect_commercial_region($country, $city) : '';
if ($commercialRegion !== '') {
    $label = $label . ' · ' . strtoupper($commercialRegion);
}

$landing  = $CONFIG['site_url'] . $routeCfg['landing'];
$dossierLinks = [
    'offcampus' => $CONFIG['site_url'] . '/assets/dossiers/dossier-off-campus.pdf?v=20260709b',
    'dual'      => $CONFIG['site_url'] . '/assets/dossiers/dossier-dual-diploma.pdf?v=20260709b',
];
$dossier = isset($routeCfg['dossier']) && $routeCfg['dossier'] !== ''
    ? $CONFIG['site_url'] . $routeCfg['dossier']
    : '';
if ($commercialRegion !== '' && isset($COMMERCIAL_PRICING[$commercialRegion]['dossier'])) {
    $dossier = $CONFIG['site_url'] . $COMMERCIAL_PRICING[$commercialRegion]['dossier'];
}
/* Information-pack selection is separate from enrollment and payment. */
require_once __DIR__ . '/_private/dossier-routing.php';
$pack = chanak_information_pack($route, $data, $_SERVER['HTTP_REFERER'] ?? '', $CONFIG['site_url']);
if ($commercialRegion === '' && $pack) {
    $dossier = $pack['initial'];
}

$origin   = first_value($data, ['origen', 'origin']) ?: ($_SERVER['HTTP_REFERER'] ?? ($_SERVER['REQUEST_URI'] ?? ''));
$privateSpain = ($pack['delivery'] ?? '') === 'email_attachment';
$partnerApplication = in_array($origin, ['open_microschool_partner', 'open_microschool_partner_en'], true);
$isEnglishPack = ($pack['language'] ?? $lang) === 'en';
$attachment = null;
$bookingUrl = '';
if ($privateSpain && $partnerApplication) {
    $digits = preg_replace('/[^0-9]/', '', $phone);
    $completeDetails = $name !== '' && $city !== ''
        && first_value($data, ['organizacion']) !== ''
        && first_value($data, ['ruta_proyecto']) !== '';
    if (!$completeDetails || !preg_match('/^[0-9]{7,15}$/D', $digits) || !preg_match('/^[+0-9() .-]+$/D', $phone)) {
        respond_json(422, [
            'success' => false,
            'error_code' => 'project_details',
            'message' => $isEnglishPack
                ? 'Enter a valid telephone number and complete the contact and project information.'
                : 'Indica un teléfono válido y completa los datos de contacto y del proyecto.',
        ]);
    }

    $filename = $isEnglishPack ? 'Chanak_Dossier_Espana_EN.pdf' : 'Chanak_Dossier_Espana_ES.pdf';
    $path = private_dir() . '/dossiers-espana/' . $filename;
    if (is_file($path) && is_readable($path) && filesize($path) <= 8 * 1024 * 1024) {
        $bytes = file_get_contents($path);
        if (is_string($bytes) && str_starts_with($bytes, '%PDF-')) {
            $attachment = ['name' => $filename, 'bytes' => $bytes];
        }
    }

    $bookingUrl = 'https://calendar.app.google/j2ryesk1PdAwjaiJ7';
    $bookingFile = private_dir() . '/microschools-booking-url.txt';
    if (is_file($bookingFile)) {
        $candidate = explode('?', trim((string) file_get_contents($bookingFile)), 2)[0];
        if (preg_match('~^https://(?:calendar\.app\.google/[a-zA-Z0-9_-]+|calendar\.google\.com/calendar/(?:u/[0-9]+/)?appointments/(?:schedules/)?[a-zA-Z0-9_-]+)$~D', $candidate)) {
            $bookingUrl = $candidate;
        }
    }
}

/* ── 1) GUARDAR EL LEAD (antes de cualquier correo) ── */
$csvPath = private_dir() . '/leads.csv';
$isNew   = !file_exists($csvPath);
$fh      = @fopen($csvPath, 'ab');
$leadSaved = false;
if ($fh) {
    if (flock($fh, LOCK_EX)) {
        if ($isNew) {
            fputcsv($fh, ['fecha', 'programa', 'nombre', 'email', 'telefono', 'pais', 'origen']);
        }
        $originLog = clean_value($origin);
        if ($folio !== '') {
            $originLog .= ' [Folio: ' . $folio . ']';
        }
        if ($hub !== '' && $hub !== 'NONE') {
            $originLog .= ' [Hub: ' . $hub . ']';
        }
        fputcsv($fh, [date('Y-m-d H:i:s T'), $label, $name, $email, $phone, $country, $originLog]);
        fflush($fh);
        flock($fh, LOCK_UN);
        $leadSaved = true;
    }
    fclose($fh);
}
if (!$leadSaved) {
    log_mail_error('AVISO: no se pudo escribir el lead en leads.csv (' . $email . ' / ' . $label . ')');
}

/* ── 1b) CONTACTO EN BREVO (lista del producto + newsletter si hay opt-in) ── */
$brevoLists = [$routeCfg['brevo_list']];
// Optional PRIVATE list IDs from the actual Chanak Brevo account.
// This affects only website information leads, NEVER /matricula/ or SIS flows.
// File must return ['microschool'=>123, 'dual'=>124, 'offcampus'=>125].
// Existing routing stays in force until valid IDs are installed.
$leadListFile = __DIR__ . '/_private/brevo-lead-lists.php';
$isWebsiteLead = !$esMatricula && in_array($route, ['microschool', 'dual', 'offcampus'], true);
if ($isWebsiteLead && is_file($leadListFile)) {
    $leadListConfig = @include $leadListFile;
    if (is_array($leadListConfig)) {
        $resolvedListId = null;
        $originCandidates = isset($leadListConfig['origins']) && is_array($leadListConfig['origins'])
            ? $leadListConfig['origins']
            : [];
        foreach ($leadListConfig as $k => $v) {
            if (is_string($k) && $k !== 'origins' && !in_array($k, ['microschool', 'dual', 'offcampus'], true)) {
                $originCandidates[$k] = $v;
            }
        }
        foreach ($originCandidates as $pattern => $candidateId) {
            $pattern = trim((string) $pattern);
            if ($pattern === '' || filter_var($candidateId, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false) {
                continue;
            }
            $matched = str_ends_with($pattern, '*')
                ? str_starts_with($origin, substr($pattern, 0, -1))
                : ($origin === $pattern);
            if ($matched) {
                $resolvedListId = (int) $candidateId;
                break;
            }
        }
        if ($resolvedListId === null && isset($leadListConfig[$route])
            && filter_var($leadListConfig[$route], FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) !== false) {
            $resolvedListId = (int) $leadListConfig[$route];
        }
        if ($resolvedListId !== null) {
            $brevoLists = [$resolvedListId];
        }
    }
}
$newsletterOptIn = strtolower(first_value($data, ['newsletter', 'boletin', 'suscripcion', 'subscribe']));
if (in_array($newsletterOptIn, ['si', 'sí', 'yes', 'on', 'true', '1'], true)) {
    $brevoLists[] = $CONFIG['brevo_newsletter_list'];
}
$brevoExtraAttributes = [];
if ($country !== '') {
    $brevoExtraAttributes['PAIS'] = $country;
}
if ($city !== '') {
    $brevoExtraAttributes['CIUDAD'] = $city;
}
if ($commercialRegion !== '') {
    $brevoExtraAttributes['REGION_COMERCIAL'] = $commercialRegion;
}
if ($situacionEducativa !== '') {
    $brevoExtraAttributes['SITUACION_EDUCATIVA'] = $situacionEducativa;
}
if ($etapaEducativa !== '') {
    $brevoExtraAttributes['ETAPA_EDUCATIVA'] = $etapaEducativa;
}
if ($utmSource !== '') {
    $brevoExtraAttributes['UTM_SOURCE'] = $utmSource;
}
if ($utmMedium !== '') {
    $brevoExtraAttributes['UTM_MEDIUM'] = $utmMedium;
}
if ($utmCampaign !== '') {
    $brevoExtraAttributes['UTM_CAMPAIGN'] = $utmCampaign;
}
if ($utmContent !== '') {
    $brevoExtraAttributes['UTM_CONTENT'] = $utmContent;
}
$preferredLang = first_value($data, ['preferred_language', 'idioma_atencion']);
if ($preferredLang !== '') {
    $brevoExtraAttributes['IDIOMA_PREFERIDO'] = $preferredLang;
}
brevo_add_contact($email, $name, $phone, $brevoLists, $brevoExtraAttributes);

/* ── 2) CORREO INTERNO al equipo ── */
$folioPrefix = $folio !== '' ? '[' . $folio . '] ' : '';
$subjectInterno = $folioPrefix . ($ambassadorReceipt ? 'Solicitud de código con acuerdo firmado [' : 'Solicitud web [') . $label . '] — ' . ($name !== '' ? $name : $email) . ($country !== '' ? ' (' . $country . ')' : '');

$lines = [
    'Nueva solicitud recibida desde chanakacademy.org',
    'Fecha: ' . date('Y-m-d H:i:s T'),
    'Programa: ' . $label,
    'Pagina de origen: ' . clean_value($origin),
    'IP: ' . ($_SERVER['REMOTE_ADDR'] ?? ''),
];
if ($folio !== '') {
    $lines[] = ($ambassadorReceipt ? 'REFERENCIA EMBAJADORES: ' : 'FOLIO SIS: ') . $folio;
}
if ($ambassadorReceipt) {
    $lines[] = 'ACUERDO: ' . $ambassadorReceipt['agreement_url'];
    $lines[] = 'VERSIÓN: ' . $ambassadorReceipt['version'];
    $lines[] = 'SHA-256: ' . $ambassadorReceipt['sha256'];
    $lines[] = 'FECHA DE FIRMA: ' . $ambassadorReceipt['signed_at_utc'];
    $lines[] = 'Revisa la solicitud y formaliza el acuerdo por Chanak. Después genera el código desde https://sis.chanakacademy.org/admin?section=embajadoras';
}
if ($studentName !== '') {
    $lines[] = 'ESTUDIANTE: ' . $studentName;
}
if ($hub !== '' && $hub !== 'NONE') {
    $lines[] = 'HUB ESTATAL: ' . $hub;
}
$lines[] = '';
if ($privateSpain && $partnerApplication && $attachment === null) {
    $lines[] = 'DOSSIER ESPAÑA: envío manual necesario. Adjunta la versión ' . ($isEnglishPack ? 'EN' : 'ES') . ' al responder.';
}
$lines[] = 'DATOS DEL FORMULARIO';
foreach ($data as $key => $value) {
    if (in_array($key, ['website', 'url', 'company_website'], true)) {
        continue;
    }
    $cleanKey   = clean_value((string) $key);
    $cleanValue = clean_value($value);
    if ($cleanValue === '') {
        continue;
    }
    $lines[] = $cleanKey . ': ' . $cleanValue;
}
$lines[] = '';
$lines[] = 'Responder directamente a este correo escribe a la familia (Reply-To).';
$bodyInterno = implode("\n", $lines);

$sentInterno = send_email(
    $routeCfg['to'],
    $subjectInterno,
    $bodyInterno,
    $CONFIG['from_email'],
    $CONFIG['from_name'],
    $email
);
if (!$sentInterno) {
    log_mail_error('FALLO correo interno [' . $label . '] lead=' . $email . ' destino=' . implode(',', $routeCfg['to']));
}

/* ── 3) AUTORESPUESTA a la familia ── */
$isEn = (strpos($lang, 'en') === 0);
$autoreplyKey = $commercialRegion === 'Dubai' ? 'dual_dubai' : ($commercialRegion === 'UAE' ? 'dual_uae' : $route);
if ($esMatricula) {
    $reply = $isEn ? $AUTOREPLY['matricula_en'] : $AUTOREPLY['matricula'];
} elseif ($route === 'florida_pep_ema') {
    $reply = $isEn ? ($AUTOREPLY['florida_pep_ema_en'] ?? $AUTOREPLY['florida_pep_ema']) : $AUTOREPLY['florida_pep_ema'];
} else {
    $reply = ($isEn && isset($AUTOREPLY[$autoreplyKey . '_en'])) ? $AUTOREPLY[$autoreplyKey . '_en'] : ($AUTOREPLY[$autoreplyKey] ?? $AUTOREPLY['general']);
    if ($route === 'microschool' && $pack) {
        $institutionalDual = chanak_normalize((string)($data['ruta_proyecto'] ?? '')) === 'dual-diploma-institucional';
        $spainSite = !$institutionalDual && $pack['country'] === 'ES';
        $reply = [
            'subject' => $institutionalDual
                ? ($isEn ? 'Your Dual Diploma dossier for schools' : 'Tu dossier de Dual Diploma para colegios')
                : ($isEn ? 'Your Chanak site dossier' : 'Tu dossier de sede Chanak'),
            'body' => $isEn
                ? "Hello {nombre},\n\nThank you for sharing your project. Download the PDF for your project: {dossier}\n\nOur team will review your project and contact you to discuss the next steps. You can reply to this email with questions.\n\nChanak International Academy"
                : "Hola {nombre},\n\nGracias por compartir tu proyecto. Descarga el PDF de tu proyecto: {dossier}\n\nNuestro equipo revisará tu solicitud y te contactará para conversar sobre los siguientes pasos. Puedes responder a este correo si tienes preguntas.\n\nChanak International Academy",
        ];
        if ($spainSite) {
            $bookingLine = $bookingUrl === '' ? '' : ($isEnglishPack
                ? "\n\nBook an introductory Google Meet call: " . $bookingUrl
                : "\n\nReserva una primera cita por Google Meet: " . $bookingUrl);
            if (!$partnerApplication) {
                $bookingLine = ($isEnglishPack
                    ? "\n\nTo request your Spain dossier, complete the project form: " . $CONFIG['site_url'] . "/open-a-microschool/en/?ruta=espana#partner-form"
                    : "\n\nPara solicitar el dossier de España, completa el formulario del proyecto: " . $CONFIG['site_url'] . "/open-a-microschool/?lang=es&ruta=espana#partner-form");
            }
            $reply = [
                'subject' => $isEnglishPack ? 'Your project in Spain · Chanak International Academy' : 'Tu proyecto en España · Chanak International Academy',
                'body' => ($isEnglishPack
                    ? "Hello {nombre},\n\nThank you for telling us about your project. " . ($attachment !== null
                        ? "Chanak’s Spain dossier is attached. It explains the learning model, authorization, premises, staffing and fees."
                        : "Our partnerships team will review your request.") . $bookingLine . "\n\nChanak International Academy"
                    : "Hola {nombre},\n\nGracias por contarnos tu proyecto. " . ($attachment !== null
                        ? "Adjuntamos el dossier de España con el modelo educativo, el proceso de autorización, los requisitos del local y del equipo, y las cuotas de Chanak."
                        : "El equipo de alianzas revisará tu solicitud.") . $bookingLine . "\n\nChanak International Academy"),
            ];
        }
    } elseif ($commercialRegion === '' && $pack && !in_array($route, ['offcampus', 'dual'], true)) {
        $en = $isEn;
        $subject = $en ? 'Your program dossier' : 'Tu dossier del programa';
        $reply = [
            'subject' => $subject . ' | Chanak - ' . $routeCfg['label'],
            'body'    => ($en ? "Hello {nombre},\n\nThank you for contacting Chanak.\nYour program dossier, including applicable fees and next steps: {dossier}\n\nOur team will review your inquiry and contact you. Requesting information does not enroll a student or authorize a payment.\n\nReply to this email to contact your program team.\nChanak International Academy" : "Hola {nombre},\n\nGracias por contactar con Chanak.\nTu dossier del programa, con las tarifas aplicables y los próximos pasos: {dossier}\n\nNuestro equipo revisará tu consulta y te contactará. Pedir información no matricula al estudiante ni autoriza un pago.\n\nResponde a este correo para contactar con el equipo de tu programa.\nChanak International Academy"),
        ];
    }
}

$replySubject = strtr($reply['subject'], [
    '{folio}'            => $folio !== '' ? $folio : 'PENDING',
    '{nombre}'           => $name !== '' ? $name : ($isEn ? 'Family' : 'familia'),
]);

$matProg     = strtolower(first_value($data, ['programa', 'necesidad']));
/* hub_id viaja siempre en el formulario: solo cuenta si la ruta es ESA. */
$matHub      = ($matProg === 'esa' && $hub !== 'NONE') ? $hub : '';
$matHubLabel = chanak_hub_label($matHub, $isEn);
$matFlow     = chanak_matricula_flow($matProg, $matHub);
$matPasos    = chanak_matricula_steps($matFlow, $isEn);
$matServicio = first_value($data, ['service_name']) !== '' ? first_value($data, ['service_name']) : ($service !== '' ? $service : $label);

$planParam = strtolower(first_value($data, ['plan', 'modalidad', 'plan_interes']));
$planName = (strpos($planParam, 'full') !== false || strpos($planParam, 'complet') !== false)
    ? ($isEn ? 'Full Enrollment · Guided Virtual School' : 'Full Enrollment · Matrícula escolar completa')
    : ((strpos($planParam, 'guided') !== false || strpos($planParam, 'guiado') !== false)
        ? ($isEn ? 'Guided Homeschool' : 'Homeschool Guiado')
        : ($isEn ? 'Not selected; Admissions will confirm' : 'Pendiente de confirmar con Admisiones'));
$ambassadorReceiptText = '';
if ($ambassadorReceipt) {
    $receiptDetails = $ambassadorReceipt['reference'] . ' · ' . $ambassadorReceipt['signed_at_utc'] . "\n";
    $receiptDetails .= ($isEn ? 'Signed by: ' : 'Firma: ') . $ambassadorReceipt['signature'] . "\n";
    $receiptDetails .= ($isEn ? 'Agreement version: ' : 'Versión del acuerdo: ') . $ambassadorReceipt['version'] . "\n";
    $receiptDetails .= $ambassadorReceipt['agreement_url'] . "\n\n";
    $ambassadorReceiptText = ($isEn ? 'We recorded your signature and code request. Chanak’s review is pending. Reference: ' : 'Registramos tu firma y tu solicitud de código. La revisión de Chanak queda pendiente. Referencia: ') . $receiptDetails;
}
$replyBody = strtr($reply['body'], [
    '{ambassador_receipt}' => $ambassadorReceiptText,
    '{plan}'             => $planName,
    '{nombre}'           => $name !== '' ? $name : ($isEn ? 'Family' : 'familia'),
    '{estudiante}'       => $studentName !== '' ? $studentName : ($isEn ? 'your student' : 'tu hijo/a'),
    '{folio}'            => $folio !== '' ? $folio : 'PENDING',
    '{hub}'              => ($matHub !== '') ? ($matHubLabel !== '' ? $matHubLabel : $matHub) : ($isEn ? 'Direct Enrollment (No state hub)' : 'Matrícula Directa (Sin hub estatal)'),
    '{linea_hub}'        => ($matHubLabel !== '') ? (($isEn ? '· State program: ' : '· Programa estatal: ') . $matHubLabel . "\n") : '',
    '{pasos}'            => $matPasos,
    '{servicio}'         => $matServicio,
    '{landing}'          => $landing,
    '{dossier}'          => $dossier,
    '{ambassador_kit}'   => 'https://drive.google.com/drive/folders/1Ijq3oEiscEhb-kyrvER2D5Kn91R3bRHt',
    '{dossier_offcampus}' => $dossierLinks['offcampus'],
    '{dossier_dual}'     => $dossierLinks['dual'],
    '{site}'             => $CONFIG['site_url'],
    '{whatsapp}'         => $CONFIG['whatsapp_link'],
    '{whatsapp_display}' => $CONFIG['whatsapp_display'],
]);
$sentAuto = send_email(
    [$email],
    $replySubject,
    $replyBody,
    $CONFIG['from_email'],
    $CONFIG['from_name'],
    $routeCfg['to'][0],
    $attachment
);
if (!$sentAuto) {
    log_mail_error('FALLO autorespuesta [' . $label . '] lead=' . $email);
}

/* El lead ya está guardado: la respuesta al usuario es de éxito aunque
   el correo haya fallado (el fallo queda registrado para revisión). */
respond_json(200, [
    'ok'      => true,
    'success' => true,
    'message' => 'Solicitud recibida.',
    'folio'   => $folio,
    'hub'     => $hub,
    'service' => $service,
    'student' => $studentName,
    'dossier' => $dossier,
    'dossiers' => $privateSpain ? [] : ($commercialRegion === '' && $pack ? ['program' => $pack['dossier']] : ($route === 'general' ? $dossierLinks : array_filter([$route => $dossier]))),
    'booking_url' => $bookingUrl,
    'dossier_delivery' => $privateSpain && $partnerApplication ? ($sentAuto && $attachment !== null ? 'emailed' : 'manual_follow_up') : '',
    'email_status' => ['internal_accepted' => $sentInterno, 'family_accepted' => $sentAuto],
    'language' => $pack['language'] ?? $lang,
]);

