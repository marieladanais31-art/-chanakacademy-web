#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Landing para fundadores de Microschools en EE. UU. (EN prioritario + ES para comunidades hispanas de EE. UU.).
Genera /microschools/usa/index.html y /microschools/usa/es/index.html reutilizando cabecera/pie de las páginas de Microschools.
Hechos: solo los de la guía pública de EE. UU. (assets/dossiers/chanak-microschools-united-states.pdf) y de /open-a-microschool/.
Uso: python3 tools/build_usa_founders.py"""
import re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
E = lambda t: html.escape(t, quote=False)

SRC = {'en': ROOT / 'microschools/en/index.html', 'es': ROOT / 'microschools/index.html'}
URL = {'en': 'https://www.chanakacademy.org/microschools/usa/', 'es': 'https://www.chanakacademy.org/microschools/usa/es/'}
OUT = {'en': ROOT / 'microschools/usa/index.html', 'es': ROOT / 'microschools/usa/es/index.html'}
GUIDE = {'en': '/assets/dossiers/chanak-microschools-united-states.pdf', 'es': '/assets/dossiers/chanak-microschools-united-states-es.pdf'}

T = {
'en': dict(
 lang='en', title='Start a Christian Microschool in Your Community · Chanak USA',
 desc='Bring families together for small-group learning. Your local team leads the classroom; Chanak provides curriculum, mentor training and academic support. U.S. founder’s guide and partnership application.',
 badge='UNITED STATES · FOR CHURCHES, EDUCATORS AND FAMILY GROUPS',
 h1='Start a Christian Microschool<br><em>in Your Community</em>',
 lead='Bring families together for small-group learning. Your local team leads the classroom. Chanak provides curriculum, mentor training and academic support.',
 cta1='Explore a U.S. Microschool Partnership', cta2='Download the Founder’s Guide',
 caption='<strong>Small-group learning</strong> · Your team in the room, Chanak behind the curriculum.',
 nav=[('#founders','Who starts one'),('#roles','Who does what'),('#learning','How learning works'),('#budget','Budget'),('#site','Your site'),('#process','Process'),('#ninety','First 90 days'),('#requirements','Requirements'),('#apply','Apply')],
 nav_aria='On this page',
 s_founders=('WHO STARTS ONE','Three kinds of founders, one model','Every Chanak Microschool begins with a community that already exists. Most founders are one of these three.',
   [('⛪','A church or ministry','You already gather families and have a space. You want a Christian, accredited-curriculum school day for them without building a school from scratch.','First step: confirm the space, who leads the classroom, and how many families are committed.'),
    ('🎓','An educator','You are a teacher or school leader ready to guide a small group. You need curriculum, platform, records and training so you can focus on the children.','First step: define grades, group size and the state classification that applies to you.'),
    ('👨‍👩‍👧‍👦','A group of families','You are parents who want to learn together. You need an operator entity, a site and a qualified lead adult before opening.','First step: name the legal entity and the person who will run day-to-day operations.')]),
 s_two=('TWO WAYS TO START','A conversation first, an application when you are ready',
   [('Individual consultation','A first conversation to share your idea, your community and your questions. Use it when you are still deciding whether a Microschool fits. No application needed.','Book from the form below, or request the Founder’s Guide.'),
    ('Partnership application','The formal review of your organization, site, team and budget that leads to a written agreement. Use it when you have a community, a place and a target date.','Complete the application form below.')]),
 s_roles=('WHO DOES WHAT','Your team runs the classroom. Chanak supports the academics.',
   ['Your organization','Chanak'],
   [('Staff, supervision, attendance and daily family communication','Chanak Flex curriculum, with supervised digital assessments'),
    ('The building and its permits, safety, insurance and capacity','SIS: individual plans, progress, assessment outcomes and records'),
    ('State and local requirements that apply to the site','Training pathway for coordinators and mentors (180 hours), with practical evidence'),
    ('Setting and collecting tuition from families','Academic follow-up agreed for your site; records issued according to the enrollment arrangement'),
    ('Recruiting the committed families','Substantive Change filing with MSA-CESS when a site seeks to join as a Component School')]),
 s_learning=('HOW LEARNING WORKS','Chanak Flex on screen and on paper, 60/20/20, mastery first',
   'Students use Chanak Flex, our curriculum organized in units with practice and supervised digital assessments. A unit counts as mastered at 80% or higher on the unit exam. Content is guided by Florida B.E.S.T. and resources published through CPALMS. Teachers can print units or whole courses on paper for students who work better away from a screen; the official unit assessment stays supervised on screen.',
   [('60%','Core U.S. curriculum'),('20%','Local extension'),('20%','Life Skills, character and leadership')],
   'Mixed-age groups work well: each student moves through their own plan while sharing project time, workshops and daily routine. A typical week mixes independent work at their own pace, guided small groups and project time.'),
 s_team=('YOUR TEAM','The coordinator, the mentor and the assistant',
   [('Coordinator','Organizes staff and academic follow-through. May oversee more than one site under the agreed structure.'),('Mentor','Supports daily goals, supervises assessments and tracks progress.'),('Assistant','Helps with routines and materials, under the mentor.')],
   'All staff who have access to students complete the background checks required where you operate. Coordinators and mentors complete the Chanak training pathway.'),
 s_budget=('BUDGET','Starting budget and monthly budget',
   'You budget your local costs: staffing, premises, permits, supplies and any facility changes. Chanak’s institutional fees are shared in the proposal, not published online. The agreement sets the amounts billed to families and the billing months.',
   [('What you budget','Staffing, premises, permits, insurance, supplies and any facility changes.'),
    ('What Chanak quotes','Chanak’s institutional fees (site onboarding, academic services and, for a Component School, annual oversight) are not published online. They are shared in writing in the partnership proposal, after the feasibility review.'),
    ('External review','MSA-CESS review, visits and travel, if applicable, are quoted separately.')],
   'Build your own scenarios with the editable budget calculator.', 'Open the budget calculator →', '/en/microschools/budget/'),
 s_site=('YOUR SITE','Preparing the building',
   'Before applying, gather what you can; you do not need all of it to start the conversation.',
   ['State and municipality, and the exact address','Grades, hours and expected group size','Floor plan and how the space will be used','Staffing outline: who leads, who assists','Safety and operating policies','Whether state or local rules require registration, approval or another classification, and whether childcare rules apply to the ages and hours you serve']),
 s_process=('REVIEW PROCESS','From inquiry to opening',
   [('1','Submit an inquiry','Organization, contact, state and city, grades and group size, opening target and site status.'),
    ('2','Review feasibility','Address, floor plan, space use, staffing model, estimated enrollment, preliminary budget and applicable requirements.'),
    ('3','Agree on scope','Program responsibilities, school of record, training, student fees, who invoices families and when each part is paid.'),
    ('4','Prepare the site','Safety and operating policies, staffing records, permissions and training evidence. For Component School review, Chanak coordinates the Substantive Change with MSA-CESS.'),
    ('5','Open and monitor','Agreement, payment milestones and readiness review before system activation; then review attendance, progress and family communication during the first term.')]),
 s_ninety=('FIRST 90 DAYS','A sample sequence after you sign',
   'Illustrative: timing depends on your state, your site and the review required. Chanak does not guarantee dates.',
   [('Days 1–30','Confirm the operating model and enrollment arrangement; gather site and staffing documents; start the coordinator and mentor training.'),
    ('Days 31–60','Complete training evidence and safety policies; set the sample week, attendance and family communication; finish readiness review.'),
    ('Days 61–90','Activate the system for the site, enroll the committed families and run the first weeks with monitoring.')]),
 s_req=('REQUIREMENTS','Program requirements are one thing. State requirements are another.',
   ('Chanak program requirements',['Committed community of families — from 5 in the United States','A legally constituted operator entity that signs the agreement directly with Chanak','A coordinator and mentors who complete Chanak’s training and background checks','A site you control, with a sample week and records plan','A written agreement before activation']),
   ('State and local requirements (checked independently)',['Private-school classification, registration or approval where required','Building use, fire and safety rules','Childcare rules for the ages and hours served','Insurance and staff screening required by your state','Any funding program rules, such as ESA, which have their own eligibility']),
   'Chanak guides and accompanies you but does not replace local legal advice. Site authorization, accreditation, ESA funding and admission each require independent verification. A Chanak Microschool is not automatically accredited as a separate site, and Chanak does not promise funding, enrollment numbers or profit.'),
 s_faq=('QUESTIONS','Frequently asked questions',
   [('How many families do I need?','From 5 committed families in the United States. The minimum for Spain is different and is handled on its own page.'),
    ('Is my site accredited automatically?','No. Chanak International Academy holds institutional accreditation from MSA-CESS (FL175). Adding a site requires a specific MSA process and decision, and you handle state and local authorizations.'),
    ('Do families receive official records?','Chanak issues records and, when applicable, diplomas to students enrolled in the program that applies and who meet requirements. The agreement explains where students enroll and who keeps each record.'),
    ('Can families use ESA or state funds?','It depends on the state program and the enrollment arrangement. This must be verified separately; Chanak does not promise funding.'),
    ('Who sets tuition?','Your organization sets and collects tuition. Families receive the price and what it includes in writing before they enroll.')]),
 s_church=('FOR YOUR LEADERSHIP TEAM','One page you can take to your church or board',
   ['What it is: a small, in-person Christian school day led by our own team, using an accredited-school curriculum and platform from Chanak.','What we provide: staff, site and family relationships. Chanak provides curriculum, SIS, training and academic follow-up.','What it takes: a committed group of families (from 5), a qualified team, a safe site and a written agreement.','What it is not: an automatic accreditation, a funding promise or a replacement for state and local approvals.','Next step: request the Founder’s Guide and a first conversation.']),
 s_territory=('OTHER TERRITORIES','Spain and other countries','Looking for Spain or another country? Requirements, authorization and minimums differ, and they are explained separately.',[('Spain','/open-a-microschool/en/#sede-espana'),('Other countries','/microschools/en/#por-pais'),('Microschools overview','/microschools/en/')]),
 s_form=('APPLICATION','Request a U.S. partnership conversation','Share the basics of your project. We will review it and tell you which documents to prepare. Please do not include personal information about children.',
   dict(profile='Founder profile *', profile_ph='Select your profile…', profiles=['Church or ministry','Educator or school leader','Group of families','Other'],
        name='Full name *',role='Role or title *',org='Organization or group name *',email='Email *',phone='Phone / WhatsApp *',state='State *',city='City *',families='Estimated number of committed families *',grades='Grades you plan to serve *',site='Site available *',site_ph='Select site status…',sites=['I have a site','I am looking for a site','Not sure yet'],date='Target opening date *',msg='Anything else we should know? (no personal information about children)',
        consent='I have read and agree to the <a href="/privacidad/" target="_blank" rel="noopener">privacy policy</a>. The information will be used only to evaluate this partnership.',
        submit='Request the Founder’s Guide and a conversation →',sending='Sending…',err='We could not confirm submission. Your information is still on this page. Contact administration@chanakacademy.org if the problem continues.',
        ok_h='Project received',ok_p='Our partnerships team will review it and contact you to arrange a first conversation.',ok_dl='Download the Founder’s Guide (PDF)')),
 footer_note='Chanak International Academy · FLDOE #134620 · MSA-CESS FL175 · Chanak TrainUp Education, Inc.',
 home='/en/', alt_lang=('Español', '/microschools/usa/es/'), top='Christian American K–12 School · FLDOE #134620 · Dallas Baptist University Global Community',
),
'es': dict(
 lang='es', title='Abre una Microschool cristiana en tu comunidad · Chanak EE. UU.',
 desc='Reúne a las familias para aprender en grupos pequeños. Tu equipo local dirige el aula; Chanak aporta currículo, formación de mentores y apoyo académico. Guía del fundador para EE. UU. y solicitud de alianza.',
 badge='ESTADOS UNIDOS · PARA IGLESIAS, EDUCADORES Y GRUPOS DE FAMILIAS',
 h1='Abre una Microschool cristiana<br><em>en tu comunidad</em>',
 lead='Reúne a las familias para aprender en grupos pequeños. Tu equipo local dirige el aula. Chanak aporta el currículo, la formación de mentores y el apoyo académico.',
 cta1='Explorar una alianza Microschool en EE. UU.', cta2='Descargar la guía del fundador',
 caption='<strong>Aprendizaje en grupo pequeño</strong> · Tu equipo en el aula, Chanak detrás del currículo.',
 nav=[('#founders','Quién la abre'),('#roles','Quién hace qué'),('#learning','Cómo se aprende'),('#budget','Presupuesto'),('#site','Tu local'),('#process','Proceso'),('#ninety','Primeros 90 días'),('#requirements','Requisitos'),('#apply','Solicitar')],
 nav_aria='En esta página',
 s_founders=('QUIÉN LA ABRE','Tres perfiles de fundador, un mismo modelo','Toda Microschool Chanak nace de una comunidad que ya existe. La mayoría de los fundadores son uno de estos tres.',
   [('⛪','Iglesia o ministerio','Ya reúnes a familias y tienes un espacio. Quieres ofrecerles una jornada escolar cristiana con currículo de una escuela acreditada, sin construir una escuela desde cero.','Primer paso: confirmar el espacio, quién dirige el aula y cuántas familias están comprometidas.'),
    ('🎓','Educador','Eres docente o director y estás listo para guiar a un grupo pequeño. Necesitas currículo, plataforma, registros y formación para centrarte en los niños.','Primer paso: definir grados, tamaño del grupo y la clasificación estatal que te corresponde.'),
    ('👨‍👩‍👧‍👦','Grupo de familias','Sois padres que queréis aprender juntos. Necesitáis una entidad operadora, un local y un adulto responsable cualificado antes de abrir.','Primer paso: nombrar la entidad legal y a la persona que dirigirá la operación diaria.')]),
 s_two=('DOS FORMAS DE EMPEZAR','Primero una conversación, la solicitud cuando estés listo',
   [('Consulta individual','Una primera conversación para contarnos tu idea, tu comunidad y tus preguntas. Úsala si aún estás decidiendo si una Microschool encaja. No requiere solicitud.','Pídela desde el formulario o solicita la guía del fundador.'),
    ('Solicitud de alianza','La revisión formal de tu organización, local, equipo y presupuesto que lleva a un convenio por escrito. Úsala cuando ya tienes comunidad, lugar y fecha prevista.','Completa el formulario de solicitud.')]),
 s_roles=('QUIÉN HACE QUÉ','Tu equipo dirige el aula. Chanak apoya lo académico.',
   ['Tu organización','Chanak'],
   [('Personal, supervisión, asistencia y comunicación diaria con las familias','Currículo Chanak Flex, con evaluaciones digitales supervisadas'),
    ('El edificio y sus permisos, seguridad, seguros y aforo','SIS: planes individuales, avance, resultados de evaluación y registros'),
    ('Los requisitos estatales y locales que apliquen al local','Ruta de formación para coordinadores y mentores (180 horas), con evidencias prácticas'),
    ('Fijar y cobrar la cuota a las familias','Seguimiento académico acordado para tu sede; registros emitidos según el modo de matrícula'),
    ('Reunir a las familias comprometidas','Presentación del cambio sustantivo ante MSA-CESS cuando una sede quiere incorporarse como Component School')]),
 s_learning=('CÓMO SE APRENDE','Chanak Flex en pantalla y en papel, 60/20/20, dominio primero',
   'Los estudiantes usan Chanak Flex, nuestro currículo organizado en unidades con práctica y evaluaciones digitales supervisadas. Una unidad se considera dominada con 80 % o más en el examen de la unidad. El contenido se guía por los estándares B.E.S.T. de Florida y los recursos publicados en CPALMS. Los docentes pueden imprimir unidades o cursos completos para los estudiantes que trabajan mejor fuera de la pantalla; la evaluación oficial de la unidad sigue siendo supervisada en pantalla.',
   [('60 %','Currículo base de EE. UU.'),('20 %','Extensión local'),('20 %','Life Skills, carácter y liderazgo')],
   'Los grupos multiedad funcionan bien: cada estudiante avanza con su propio plan y comparte proyectos, talleres y rutina diaria. Una semana típica combina trabajo independiente a su ritmo, grupos guiados pequeños y tiempo de proyectos.'),
 s_team=('TU EQUIPO','Coordinador, mentor y asistente',
   [('Coordinador','Organiza al personal y el seguimiento académico. Puede supervisar más de una sede según la estructura acordada.'),('Mentor','Apoya las metas diarias, supervisa las evaluaciones y sigue el avance.'),('Asistente','Ayuda con rutinas y materiales, bajo la guía del mentor.')],
   'Todo el personal con acceso a los estudiantes completa las verificaciones de antecedentes que exige el lugar donde operas. Coordinadores y mentores completan la ruta de formación de Chanak.'),
 s_budget=('PRESUPUESTO','Presupuesto inicial y mensual',
   'Tú presupuestas tus costes locales: personal, local, permisos, suministros y posibles adecuaciones. Las cuotas institucionales de Chanak se entregan en la propuesta, no se publican en línea. El convenio fija los importes que se facturan a las familias y los meses de facturación.',
   [('Lo que presupuestas tú','Personal, local, permisos, seguros, suministros y posibles adecuaciones.'),
    ('Lo que cotiza Chanak','Las cuotas institucionales de Chanak (alta de la sede, servicios académicos y, en una Component School, supervisión anual) no se publican en línea. Se entregan por escrito en la propuesta de alianza, después de la revisión de viabilidad.'),
    ('Revisión externa','La revisión de MSA-CESS, visitas y viajes, si corresponden, se cotizan aparte.')],
   'Crea tus propios escenarios con la calculadora de presupuesto editable.', 'Abrir la calculadora de presupuesto →', '/microschools/presupuesto/'),
 s_site=('TU LOCAL','Preparar el edificio',
   'Antes de solicitar, reúne lo que puedas; no necesitas tenerlo todo para empezar la conversación.',
   ['Estado y municipio, y la dirección exacta','Grados, horario y tamaño previsto del grupo','Plano y uso previsto del espacio','Esquema del personal: quién dirige, quién asiste','Políticas de seguridad y funcionamiento','Si las normas estatales o locales exigen registro, aprobación u otra clasificación, y si aplican reglas de guardería para las edades y horas que atiendes']),
 s_process=('PROCESO DE REVISIÓN','De la consulta a la apertura',
   [('1','Enviar la consulta','Organización, contacto, estado y ciudad, grados y tamaño del grupo, fecha objetivo y situación del local.'),
    ('2','Revisar la viabilidad','Dirección, plano, uso del espacio, modelo de personal, matrícula estimada, presupuesto preliminar y requisitos aplicables.'),
    ('3','Acordar el alcance','Responsabilidades del programa, escuela de registro, formación, cuotas a estudiantes, quién factura a las familias y cuándo se paga cada parte.'),
    ('4','Preparar la sede','Políticas de seguridad y funcionamiento, registros de personal, permisos y evidencias de formación. Para la revisión como Component School, Chanak coordina el cambio sustantivo con MSA-CESS.'),
    ('5','Abrir y monitorear','Convenio, hitos de pago y revisión de preparación antes de activar el sistema; después, seguimiento de asistencia, avance y comunicación con las familias durante el primer periodo.')]),
 s_ninety=('PRIMEROS 90 DÍAS','Una secuencia de ejemplo tras la firma',
   'Orientativa: los plazos dependen de tu estado, tu local y la revisión que corresponda. Chanak no garantiza fechas.',
   [('Días 1–30','Confirmar el modelo operativo y el modo de matrícula; reunir documentos del local y del personal; iniciar la formación de coordinador y mentores.'),
    ('Días 31–60','Completar evidencias de formación y políticas de seguridad; definir la semana modelo, asistencia y comunicación con familias; cerrar la revisión de preparación.'),
    ('Días 61–90','Activar el sistema para la sede, matricular a las familias comprometidas y comenzar las primeras semanas con seguimiento.')]),
 s_req=('REQUISITOS','Una cosa son los requisitos del programa. Otra, los del estado.',
   ('Requisitos del programa Chanak',['Comunidad de familias comprometida — desde 5 en Estados Unidos','Una entidad operadora legalmente constituida que firma el convenio directamente con Chanak','Coordinador y mentores que completan la formación de Chanak y las verificaciones de antecedentes','Un local bajo tu control, con semana modelo y plan de registros','Convenio por escrito antes de la activación']),
   ('Requisitos estatales y locales (se comprueban por separado)',['Clasificación, registro o aprobación como escuela privada, donde se exija','Uso del edificio, incendios y seguridad','Reglas de guardería según edades y horas atendidas','Seguros y verificación del personal que exija tu estado','Reglas de cualquier programa de fondos, como ESA, con su propia elegibilidad']),
   'Chanak orienta y acompaña, pero no sustituye el asesoramiento legal local. La autorización del local, la acreditación, los fondos ESA y la admisión requieren comprobaciones independientes. Una Microschool Chanak no queda acreditada automáticamente como sede aparte, y Chanak no promete financiación, número de alumnos ni rentabilidad.'),
 s_faq=('PREGUNTAS','Preguntas frecuentes',
   [('¿Cuántas familias necesito?','Desde 5 familias comprometidas en Estados Unidos. El mínimo de España es distinto y se explica en su propia página.'),
    ('¿Mi sede queda acreditada automáticamente?','No. Chanak International Academy tiene acreditación institucional de MSA-CESS (FL175). Incorporar una sede requiere un trámite y una decisión específicos de MSA, y tú gestionas las autorizaciones estatales y locales.'),
    ('¿Las familias reciben registros oficiales?','Chanak emite registros y, cuando corresponde, diplomas a estudiantes matriculados en el programa aplicable que cumplan los requisitos. El convenio explica dónde se matriculan y quién conserva cada registro.'),
    ('¿Pueden usar las familias fondos ESA o estatales?','Depende del programa del estado y del modo de matrícula. Debe comprobarse aparte; Chanak no promete financiación.'),
    ('¿Quién fija la cuota?','Tu organización fija y cobra la cuota. Las familias reciben por escrito el precio y lo que incluye antes de matricularse.')]),
 s_church=('PARA TU EQUIPO DIRECTIVO','Una página para llevar a tu iglesia o junta',
   ['Qué es: una jornada escolar cristiana, presencial y en grupo pequeño, dirigida por nuestro propio equipo, con el currículo y la plataforma de una escuela acreditada (Chanak).','Qué ponemos nosotros: personal, local y relación con las familias. Chanak aporta currículo, SIS, formación y seguimiento académico.','Qué hace falta: un grupo de familias comprometidas (desde 5), un equipo cualificado, un local seguro y un convenio por escrito.','Qué no es: una acreditación automática, una promesa de financiación ni un sustituto de las aprobaciones estatales y locales.','Siguiente paso: pedir la guía del fundador y una primera conversación.']),
 s_territory=('OTROS TERRITORIOS','España y otros países','¿Buscas España u otro país? Los requisitos, la autorización y los mínimos son distintos y se explican aparte.',[('España','/open-a-microschool/?lang=es#sede-espana'),('Otros países','/microschools/?lang=es#por-pais'),('Resumen de Microschools','/microschools/?lang=es')]),
 s_form=('SOLICITUD','Solicita una conversación de alianza en EE. UU.','Cuéntanos lo básico de tu proyecto. Lo revisaremos y te diremos qué documentos preparar. No incluyas datos personales de menores.',
   dict(profile='Perfil del fundador *', profile_ph='Selecciona tu perfil…', profiles=['Iglesia o ministerio','Educador o director de escuela','Grupo de familias','Otro'],
        name='Nombre completo *',role='Cargo *',org='Nombre de la organización o grupo *',email='Correo electrónico *',phone='Teléfono / WhatsApp *',state='Estado *',city='Ciudad *',families='Número estimado de familias comprometidas *',grades='Grados que piensas atender *',site='Local disponible *',site_ph='Selecciona una opción…',sites=['Tengo local','Estoy buscando local','Aún no lo sé'],date='Fecha prevista de apertura *',msg='¿Algo más que debamos saber? (sin datos personales de menores)',
        consent='He leído y acepto la <a href="/privacidad/" target="_blank" rel="noopener">política de privacidad</a>. La información se usará solo para evaluar esta alianza.',
        submit='Solicitar la guía del fundador y una conversación →',sending='Enviando…',err='No pudimos confirmar el envío. Tus datos siguen en esta página. Escribe a administration@chanakacademy.org si el problema continúa.',
        ok_h='Proyecto recibido',ok_p='Nuestro equipo de alianzas lo revisará y te contactará para concertar una primera conversación.',ok_dl='Descargar la guía del fundador (PDF)')),
 footer_note='Chanak International Academy · FLDOE #134620 · MSA-CESS FL175 · Chanak TrainUp Education, Inc.',
 home='/', alt_lang=('English', '/microschools/usa/'), top='Colegio cristiano estadounidense K–12 · FLDOE #134620 · Dallas Baptist University Global Community',
),
}

CSS = '''
<style>
.us-nav{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid #e2e8f0}.us-nav .wrap{display:flex;gap:18px;overflow-x:auto;padding:12px 0;font-size:.9rem;white-space:nowrap}.us-nav a{color:#0c2d48;font-weight:600;text-decoration:none}.us-nav a:hover{text-decoration:underline}
.us-3{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px}
.us-card{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:24px}.us-card .ic{font-size:1.8rem}.us-card h3{margin:.4rem 0;font-family:'Playfair Display',serif;color:#0c2d48}.us-card p{color:#475569;line-height:1.6}.us-card .first{font-weight:700;color:#168b98;margin-top:.6rem}
.us-split{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;border:1px solid #e2e8f0}.us-split th{background:#0c2d48;color:#fff;text-align:left;padding:14px 18px}.us-split td{padding:14px 18px;border-top:1px solid #e2e8f0;vertical-align:top;width:50%;line-height:1.55}
.us-stats{display:flex;gap:18px;flex-wrap:wrap;margin:20px 0}.us-stats div{flex:1;min-width:140px;background:#eef5f8;border-radius:14px;padding:18px;text-align:center}.us-stats b{display:block;font-size:2rem;color:#0f4c81;font-family:'Playfair Display',serif}
.us-steps{counter-reset:s;display:grid;gap:14px}.us-steps li{list-style:none;background:#fff;border:1px solid #e2e8f0;border-left:5px solid #168b98;border-radius:12px;padding:16px 20px}.us-steps b{color:#0c2d48}
.us-two{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px}.us-two .us-card{border-top:4px solid #c38b23}
.us-fees dt{font-weight:700;color:#0c2d48;margin-top:14px}.us-fees dd{margin:.2rem 0 0;color:#475569;line-height:1.6}
.us-list{padding-left:1.2rem;line-height:1.8;color:#334155}
.us-church{background:#fff8ec;border:2px solid #c38b23;border-radius:16px;padding:26px}.us-church li{margin:.5rem 0;line-height:1.6}
.us-faq details{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:14px 18px;margin:10px 0}.us-faq summary{font-weight:700;cursor:pointer;color:#0c2d48}.us-faq p{color:#475569;line-height:1.6}
.us-terr{display:flex;gap:12px;flex-wrap:wrap;margin-top:12px}
.form-check input[type="checkbox"]{flex-shrink:0}
.cx-ok a[data-cx-project-dossier]{display:inline-block;margin-top:8px;font-weight:700}
@media print{.us-nav,form,.hero-ctas{display:none}}
</style>
'''

def build(lang):
    t = T[lang]
    src = SRC[lang].read_text(encoding='utf-8')
    head_end = src.index('</head>')
    head = src[:head_end]
    # head personalizado
    head = re.sub(r'<title>.*?</title>', f'<title>{E(t["title"])}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(t["desc"])}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(t["title"])}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(t["desc"])}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL[lang]}">', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL[lang]}">', head)
    head = re.sub(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?)+', f'  <link rel="alternate" hreflang="en" href="{URL["en"]}">\n  <link rel="alternate" hreflang="es" href="{URL["es"]}">\n  <link rel="alternate" hreflang="x-default" href="{URL["en"]}">\n', head)
    head = re.sub(r'<!-- cx:ld -->.*?<!-- /cx:ld -->', '', head, flags=re.S)
    head = re.sub(r'\s*<script>\s*\(function\(\)\{\s*var l = localStorage\.getItem\(\'chanak_lang\'\);.*?</script>', '', head, flags=re.S)
    head = re.sub(r'<meta name="robots"[^>]*>', '', head)
    head = re.sub(r'(?:\.\./)+assets/js/', '/assets/js/', head)
    head += f'<meta name="robots" content="index,follow">\n{CSS}'
    # cabecera de la página original, hasta el subnav
    b0 = src.index('<body'); sub = src.index('<nav class="cx-subnav"'); sub_end = src.index('</nav>', sub) + 6
    header = src[b0:sub]
    header_tail = src[sub_end:src.index('<!-- Top Alert Banner')] if '<!-- Top Alert Banner' in src else src[sub_end:src.index('<main>')]
    cur = ' aria-current="true"'
    langs = ('<span class="cx-langs" aria-label="Language"><a href="/microschools/usa/es/" hreflang="es" lang="es"' + (cur if lang == 'es' else '') + '>ES</a><a href="/microschools/usa/" hreflang="en" lang="en"' + (cur if lang == 'en' else '') + '>EN</a></span>')
    header = re.sub(r'<span class="cx-langs".*?</span>', lambda m: langs, header, flags=re.S)
    header = header.replace('<span>Christian American K–12 School · FLDOE #134620 · Dallas Baptist University Global Community</span>', f'<span>{t["top"]}</span>')
    nav = '<nav class="us-nav" aria-label="%s"><div class="wrap">%s</div></nav>' % (t['nav_aria'], ''.join(f'<a href="{h}">{E(l)}</a>' for h, l in t['nav']))
    tail = src[src.index('</main>'):]  # pie + scripts del original
    tail = re.sub(r'(?:\.\./)+assets/js/', '/assets/js/', tail)

    sec = lambda cls, i, inner: f'<section class="content-sec {cls}" id="{i}"><div class="wrap">{inner}</div></section>'
    hdr = lambda b, h, lead='': f'<div class="sec-header"><span class="sec-badge">{E(b)}</span><h2 class="sec-title">{E(h)}</h2>{f"<p class=sec-lead>{E(lead)}</p>" if lead else ""}</div>'

    hero = f'''<section class="hero-sec"><div class="wrap hero-grid"><div><span class="hero-badge">{E(t["badge"])}</span>
<h1 class="hero-title">{t["h1"]}</h1><p class="hero-lead">{E(t["lead"])}</p>
<div class="hero-ctas"><a href="#apply" class="btn btn-gold">{E(t["cta1"])}</a><a href="{GUIDE[lang]}" class="btn btn-outline-white" download>{E(t["cta2"])}</a></div></div>
<div class="hero-image-wrap"><img src="/assets/img/gen/microschool-espacio.webp" alt="{'A bright, welcoming small-group classroom' if lang=='en' else 'Estudiantes en un grupo pequeño presencial con su docente'}" width="640" height="400"><div class="hero-image-caption">{t["caption"]}</div></div></div></section>'''

    h, d, cards = t['s_founders'][0], t['s_founders'][1], t['s_founders'][3]
    founders = sec('bg-white', 'founders', hdr(t['s_founders'][0], t['s_founders'][1], t['s_founders'][2]) + '<div class="us-3">' + ''.join(f'<div class="us-card"><div class="ic">{i}</div><h3>{E(a)}</h3><p>{E(b)}</p><p class="first">{E(c)}</p></div>' for i, a, b, c in cards) + '</div>'
        + f'<div style="height:34px"></div>' + hdr(t['s_two'][0], t['s_two'][1]) + '<div class="us-two">' + ''.join(f'<div class="us-card"><h3>{E(a)}</h3><p>{E(b)}</p><p class="first">{E(c)}</p></div>' for a, b, c in t['s_two'][2]) + '</div>')

    r = t['s_roles']
    roles = sec('bg-slate', 'roles', hdr(r[0], r[1]) + f'<table class="us-split"><thead><tr><th>{E(r[2][0])}</th><th>{E(r[2][1])}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in r[3]) + '</tbody></table>')

    l = t['s_learning']
    learning = sec('bg-white', 'learning', hdr(l[0], l[1]) + f'<p class="sec-lead" style="max-width:none">{E(l[2])}</p><div class="us-stats">' + ''.join(f'<div><b>{E(a)}</b>{E(b)}</div>' for a, b in l[3]) + f'</div><p class="sec-lead" style="max-width:none">{E(l[4])}</p>'
        + '<div style="height:26px"></div>' + hdr(t['s_team'][0], t['s_team'][1]) + '<div class="us-3">' + ''.join(f'<div class="us-card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in t['s_team'][2]) + f'</div><p class="sec-lead" style="max-width:none;margin-top:16px">{E(t["s_team"][3])}</p>')

    b = t['s_budget']
    budget = sec('bg-slate', 'budget', hdr(b[0], b[1], b[2]) + '<dl class="us-fees">' + ''.join(f'<dt>{E(a)}</dt><dd>{E(c)}</dd>' for a, c in b[3]) + f'</dl><p style="margin-top:20px">{E(b[4])} <a class="btn btn-teal" href="{b[6]}">{E(b[5])}</a></p>')

    s = t['s_site']
    site = sec('bg-white', 'site', hdr(s[0], s[1], s[2]) + '<ul class="us-list">' + ''.join(f'<li>{E(x)}</li>' for x in s[3]) + '</ul>')

    p = t['s_process']
    process = sec('bg-slate', 'process', hdr(p[0], p[1]) + '<ol class="us-steps" style="padding:0">' + ''.join(f'<li><b>{n} · {E(a)}.</b> {E(c)}</li>' for n, a, c in p[2]) + '</ol>')

    n = t['s_ninety']
    ninety = sec('bg-white', 'ninety', hdr(n[0], n[1], n[2]) + '<ol class="us-steps" style="padding:0">' + ''.join(f'<li><b>{E(a)}.</b> {E(c)}</li>' for a, c in n[3]) + '</ol>')

    q = t['s_req']
    req = sec('bg-slate', 'requirements', hdr(q[0], q[1]) + '<div class="us-two">' + ''.join(f'<div class="us-card"><h3>{E(blk[0])}</h3><ul class="us-list">' + ''.join(f'<li>{E(x)}</li>' for x in blk[1]) + '</ul></div>' for blk in (q[2], q[3])) + f'</div><div class="notice-box" style="margin-top:22px">{E(q[4])}</div>')

    f = t['s_faq']; c = t['s_church']
    faq = sec('bg-white', 'faq', hdr(f[0], f[1]) + '<div class="us-faq">' + ''.join(f'<details><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in f[2]) + '</div><div style="height:26px"></div>' + f'<div class="us-church"><span class="sec-badge">{E(c[0])}</span><h3 style="font-family:Playfair Display,serif;color:#0c2d48;margin:.4rem 0">{E(c[1])}</h3><ul>' + ''.join(f'<li>{E(x)}</li>' for x in c[2]) + '</ul></div>')

    fm = t['s_form']; fo = fm[3]
    opts = lambda arr: ''.join(f'<option value="{E(x)}">{E(x)}</option>' for x in arr)
    inp = lambda i, name, lab, typ='text', extra='': f'<div class="form-group"><label for="{i}">{E(lab)}</label><input type="{typ}" id="{i}" name="{name}" class="form-control" required {extra}></div>'
    form = f'''<section class="content-sec bg-slate" id="apply"><div class="wrap">{hdr(fm[0], fm[1], fm[2])}<div class="form-container">
<form data-cx-form data-lang="{lang}" data-sending="{E(fo['sending'])}" data-err="{E(fo['err'])}" method="POST" action="/enviar-formulario.php">
<input type="hidden" name="producto" value="microschool"><input type="hidden" name="origen" value="microschool_usa_founder_{lang}"><input type="hidden" name="language" value="{lang}"><input type="hidden" name="pais" value="US"><input type="hidden" name="ruta_proyecto" value="estados_unidos">
<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
<div class="form-group"><label for="u-perfil">{E(fo['profile'])}</label><select id="u-perfil" name="perfil_fundador" class="form-control" required><option value="">{E(fo['profile_ph'])}</option>{opts(fo['profiles'])}</select></div>
<div class="form-row">{inp('u-nombre','nombre',fo['name'],extra='autocomplete="name"')}{inp('u-cargo','cargo',fo['role'],extra='autocomplete="organization-title"')}</div>
<div class="form-row">{inp('u-org','organizacion',fo['org'],extra='autocomplete="organization"')}{inp('u-email','email',fo['email'],'email','autocomplete="email"')}</div>
<div class="form-row">{inp('u-tel','telefono',fo['phone'],'tel','autocomplete="tel"')}{inp('u-estado','region_proyecto',fo['state'],extra='autocomplete="address-level1"')}</div>
<div class="form-row">{inp('u-ciudad','ciudad',fo['city'],extra='autocomplete="address-level2"')}{inp('u-familias','num_familias',fo['families'],'text','placeholder="5–10"')}</div>
<div class="form-row">{inp('u-grados','grados',fo['grades'],'text','placeholder="K–5"')}<div class="form-group"><label for="u-local">{E(fo['site'])}</label><select id="u-local" name="espacio_fisico" class="form-control" required><option value="">{E(fo['site_ph'])}</option>{opts(fo['sites'])}</select></div></div>
{inp('u-fecha','fecha_prevista',fo['date'],'text','placeholder="2027-08"')}
<div class="form-group"><label for="u-msg">{E(fo['msg'])}</label><textarea id="u-msg" name="mensaje" rows="3" class="form-control"></textarea></div>
<div class="form-check"><input type="checkbox" id="u-priv" name="privacidad" required><label for="u-priv">{fo['consent']}</label></div>
<div style="margin-top:26px;text-align:center"><button type="submit" class="btn btn-teal" style="width:100%;padding:14px 28px;font-size:1.05rem">{E(fo['submit'])}</button></div><p class="cx-err" role="alert" hidden></p></form>
<template class="cx-ok-t"><h3>{E(fo['ok_h'])}</h3><p>{E(fo['ok_p'])}</p><p><a data-cx-project-dossier hidden download>{E(fo['ok_dl'])}</a></p><p data-cx-email-help hidden>administration@chanakacademy.org</p></template></div></div></section>'''

    tr = t['s_territory']
    terr = sec('bg-white', 'territories', hdr(tr[0], tr[1], tr[2]) + '<div class="us-terr">' + ''.join(f'<a class="btn btn-outline-navy" href="{u}">{E(x)}</a>' for x, u in tr[3]) + f'</div><p style="margin-top:18px"><a href="{t["alt_lang"][1]}">{t["alt_lang"][0]}</a></p>')

    page = head + '</head>\n' + header + header_tail + nav + '<main>' + hero + founders + roles + learning + budget + site + process + ninety + req + faq + form + terr + tail
    page = page.replace('<script defer src="/assets/js/microschools.js', '<script defer src="/assets/js/microschools.js')
    if 'cx-forms.js' not in page:
        page = page.replace('</body>', '<script defer src="/assets/js/cx-forms.js"></script></body>')
    out = OUT[lang]; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8'); print('·', out.relative_to(ROOT), len(page))

if __name__ == '__main__':
    for l in ('en', 'es'): build(l)
