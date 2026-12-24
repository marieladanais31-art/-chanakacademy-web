# -*- coding: utf-8 -*-
"""Dosieres Chanak 2027: Guía del fundador Microschool USA, Off-Campus y Dual Diploma (ES/EN; A4 y US Letter; pantalla e impresión).
Hechos: solo los publicados en la web (tarifas, off-campus, dual-diploma, acreditación) y en la guía pública de EE. UU. Sin precios por país inventados.
Uso: python3 tools/build_dossiers_2027.py [us|off|dual|all]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Spacer, KeepTogether, CondPageBreak
import dossier_kit as K
from dossier_kit import Kit, NAVY, BLUE, TEAL, GOLD, CORAL
from dossier_flowables import DayTimeline, ScreenPaper, TwoTracks, BudgetSheet

OUT = K.ROOT / 'assets/dossiers'
SITE = 'https://www.chanakacademy.org'
DOMS = {
 'es': [('Fe y Fundamento', 'Identidad en Cristo, cosmovisión bíblica'), ('Excelencia Personal', 'Hábitos, disciplina, trabajo bien hecho'), ('Relaciones y Comunidad', 'Comunicación, servicio, convivencia'), ('Pilar de la Familia', 'Honra, hogar, vocación familiar'), ('Mayordomía y Tecnología', 'Finanzas, tiempo, uso sabio de la tecnología'), ('Influencia en los Ámbitos', 'Familia, educación, economía, gobierno, medios, artes, ciencia'), ('Misión y Legado', 'Propósito, vocación y proyecto de vida')],
 'en': [('Faith & Foundation', 'Identity in Christ, biblical worldview'), ('Personal Excellence', 'Habits, discipline, work done well'), ('Relationships & Community', 'Communication, service, living together'), ('Family Pillar', 'Honor, home, family calling'), ('Stewardship & Technology', 'Finances, time, wise use of technology'), ('Influence in the Spheres', 'Family, education, economy, government, media, arts, science'), ('Mission & Legacy', 'Purpose, calling and life plan')]}
DCOL = ['#0EA5E9', '#F59E0B', '#EC4899', '#10B981', '#8B5CF6', '#06B6D4', '#F97316']

def domains(k, lang, short=False):
    from reportlab.platypus import Table, TableStyle
    cells = [k.P(('<font color="%s"><b>&bull;</b></font> <b>%s</b>' % (c, a)) if short else ('<font color="%s"><b>&bull;</b></font> <b>%s</b><br/><font size="9" color="#5b6b79">%s</font>' % (c, a, b)), 'card') for (a, b), c in zip(DOMS[lang], DCOL)] + ['']
    rows = [cells[i:i + 4] for i in range(0, 8, 4)]
    t = Table(rows, colWidths=[k.W / 4] * 4); t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 7), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 6)]))
    return t

def trust(k, lang):
    es = ('<b>Credenciales y transparencia.</b> Chanak International Academy está acreditada K–12 por las Commissions on Elementary and Secondary Schools de Middle States (MSA-CESS), periodo 6-nov-2026 a 1-ene-2034; está registrada como escuela privada en Florida (FLDOE #134620) y la opera Chanak TrainUp Education, Inc., entidad 501(c)(3). Es miembro de Dallas Baptist University Global Community (membresía institucional: no garantiza admisión, becas ni créditos universitarios). La acreditación no sustituye autorizaciones locales ni garantiza convalidaciones, homologaciones o admisión en ningún sistema educativo; la aceptación de créditos depende de cada institución receptora.')
    en = ('<b>Credentials and transparency.</b> Chanak International Academy is accredited K–12 by the Commissions on Elementary and Secondary Schools of Middle States (MSA-CESS), term 6 Nov 2026 to 1 Jan 2034; it is registered as a private school in Florida (FLDOE #134620) and operated by Chanak TrainUp Education, Inc., a 501(c)(3) nonprofit. It is a member of Dallas Baptist University Global Community (institutional membership: it does not guarantee admission, scholarships or college credit). Accreditation does not replace local authorizations nor guarantee recognition, equivalency or admission in any education system; credit acceptance depends on each receiving institution.')
    return k.callout(es if lang == 'es' else en, TEAL)

def qrrow(k, items):
    """Fila de QR con etiqueta: items = [(url, label)]"""
    from reportlab.platypus import Table, TableStyle
    cells = [[k.QR(u, 27 * mm, l) for u, l in items]]
    t = Table(cells, colWidths=[k.W / len(items)] * len(items)); t.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER'), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    return t

# ════════════════════════════ MICROSCHOOL USA ════════════════════════════
def us_guide(lang, size, pm):
    es = lang == 'es'; T = (lambda a, b: a if es else b)
    k = Kit(size, pm, lang, T('Guía del fundador · Microschools en EE. UU.', 'Founder’s Guide · U.S. Microschools'))
    page = '/microschools/usa/es/' if es else '/microschools/usa/'
    s = k.cover('microschool-classroom.webp',
        T('Abre una Microschool cristiana en tu comunidad', 'Start a Christian Microschool in Your Community'),
        T('Reúne a las familias para aprender en grupos pequeños. Tu equipo local dirige el aula. Chanak aporta currículo, formación de mentores y apoyo académico.', 'Bring families together for small-group learning. Your local team leads the classroom. Chanak provides curriculum, mentor training and academic support.'),
        T('Guía del fundador · Estados Unidos', 'Founder’s Guide · United States'), focus=(0.45, 0.4), badges=('MSA-CESS', 'FLDOE #134620'))
    # 1 bienvenida
    s += k.opener(T('Para empezar', 'Welcome'), T('Una escuela pequeña, cristiana y cercana, construida con tu comunidad', 'A small, Christian, close-knit school built with your community'),
        T('Esta guía es para iglesias, educadores y grupos de familias de Estados Unidos que quieren abrir un grupo presencial pequeño con currículo estadounidense. Te explica quién hace qué, cómo se aprende, cuánto presupuestar y cómo es el camino hasta la apertura.', 'This guide is for churches, educators and family groups in the United States who want to open a small in-person group with an American curriculum. It explains who does what, how students learn, what to budget and what the path to opening looks like.'))
    s += [k.stats([('5+', T('familias comprometidas para empezar', 'committed families to start')), ('60/20/20', T('currículo · extensión local · carácter', 'curriculum · local extension · character')), ('80 %', T('para dominar una unidad', 'to master a unit')), ('180 h', T('formación de coordinadores y mentores', 'coordinator and mentor training'))]), k.sp(6)]
    s += [k.P(T('TRES PERFILES DE FUNDADOR', 'THREE FOUNDER PROFILES'), 'eyebrow'),
          k.grid([(T('Iglesia o ministerio', 'Church or ministry'), T('Ya reúnes familias y tienes un espacio. Quieres ofrecerles una jornada escolar cristiana sin construir una escuela desde cero.', 'You already gather families and have a space. You want to offer them a Christian school day without building a school from scratch.'), BLUE),
                  (T('Educador', 'Educator'), T('Eres docente o director y estás listo para guiar a un grupo pequeño. Necesitas currículo, plataforma, registros y formación.', 'You are a teacher or school leader ready to guide a small group. You need curriculum, platform, records and training.'), TEAL),
                  (T('Grupo de familias', 'Group of families'), T('Sois padres que queréis aprender juntos. Necesitáis una entidad operadora, un local y un adulto responsable cualificado.', 'You are parents who want to learn together. You need an operator entity, a site and a qualified lead adult.'), GOLD)], cols=3),
          k.callout(T('<b>Dos formas de empezar.</b> Una <b>consulta individual</b> es una primera conversación, sin solicitud, para contarnos tu idea. La <b>solicitud de alianza</b> es la revisión formal de tu organización, local, equipo y presupuesto que lleva a un convenio por escrito.', '<b>Two ways to start.</b> An <b>individual consultation</b> is a first conversation, with no application, to share your idea. The <b>partnership application</b> is the formal review of your organization, site, team and budget that leads to a written agreement.')),
          PageBreak()]
    # 2 un día
    s += k.opener(T('Un día en una Microschool', 'A day in a microschool'), T('Estructura clara, atención cercana, convivencia sana', 'Clear structure, close attention, healthy community'),
        T('Cada sede fija su horario. Este es un día de ejemplo, ilustrativo, que combina trabajo independiente, grupos guiados y proyectos.', 'Each site sets its own schedule. This is an illustrative sample day that combines independent work, guided groups and projects.'))
    s += [DayTimeline(k, [(T('Mañana', 'Morning'), T('Llegada y devocional', 'Arrival and devotional'), T('Bienvenida, oración y objetivos del día.', 'Welcome, prayer and goals for the day.')),
                          ('9:00', T('Trabajo independiente en Flex', 'Independent work in Flex'), T('Cada estudiante avanza en su plan, a su ritmo.', 'Each student moves through their own plan at their own pace.')),
                          ('11:00', T('Grupos guiados', 'Guided small groups'), T('El mentor trabaja con grupos pequeños por necesidad.', 'The mentor works with small groups by need.')),
                          (T('Mediodía', 'Midday'), T('Comida y descanso', 'Lunch and break'), T('Convivencia, juego libre y amistad.', 'Community, free play and friendship.')),
                          ('1:00', T('Proyectos y talleres', 'Projects and workshops'), T('Extensión local y Life Skills, en grupo.', 'Local extension and Life Skills, together.')),
                          (T('Cierre', 'Wrap-up'), T('Repaso y familias', 'Review and families'), T('Avances del día y comunicación con las familias.', 'Day progress and communication with families.'))], 56 * mm), k.sp(4),
          k.PhotoBand(k, 'microschool-classroom.webp', 42 * mm, T('Foto ilustrativa. Verificar permisos de imagen antes de imprimir.', 'Illustrative photo. Verify image permissions before printing.'), (0.5, 0.45)), k.sp(5),
          k.quote(T('Cada estudiante es conocido por su nombre, su ritmo y sus fortalezas.', 'Every learner is known by name, pace and strengths.'))]
    s += [k.sp(2), k.P(T('EJEMPLO DE GRUPO MULTIEDAD (FICTICIO)', 'EXAMPLE MULTI-AGE GROUP (FICTIONAL)'), 'eyebrow'),
          k.table([T('Estudiante', 'Student'), T('Grado', 'Grade'), T('Plan en Chanak Flex', 'Plan in Chanak Flex'), T('Foco de esta semana', 'This week’s focus')], [
              ['A', '1', T('Lectura inicial · Matemáticas 1', 'Early reading · Math 1'), T('Fonética y conteo', 'Phonics and counting')],
              ['B', '3', T('ELA 3 · Matemáticas 3', 'ELA 3 · Math 3'), T('Fracciones: unidad 4', 'Fractions: unit 4')],
              ['C', '5', T('ELA 5 · Matemáticas 4 (nivelación)', 'ELA 5 · Math 4 (leveling)'), T('Repaso con re-enseñanza', 'Review with re-teach')],
              ['D', '7', T('ELA 7 · Matemáticas 7', 'ELA 7 · Math 7'), T('Examen de unidad supervisado', 'Supervised unit exam')]], [0.14, 0.12, 0.40, 0.34]),
          PageBreak()]
    # 3 roles
    s += k.opener(T('Quién hace qué', 'Who does what'), T('Tu equipo dirige el aula. Chanak apoya lo académico.', 'Your team runs the classroom. Chanak supports the academics.'))
    s += [k.table([T('Tu organización', 'Your organization'), 'Chanak'], [
            [T('Personal, supervisión, asistencia y comunicación diaria con las familias', 'Staff, supervision, attendance and daily family communication'), T('Currículo Chanak Flex con evaluaciones digitales supervisadas', 'Chanak Flex curriculum with supervised digital assessments')],
            [T('El edificio, sus permisos, seguridad, seguros y aforo', 'The building, its permits, safety, insurance and capacity'), T('SIS: planes individuales, avance, resultados y registros', 'SIS: individual plans, progress, results and records')],
            [T('Requisitos estatales y locales del local', 'State and local requirements for the site'), T('Ruta de formación de 180 horas para coordinadores y mentores', '180-hour training pathway for coordinators and mentors')],
            [T('Fijar y cobrar la cuota a las familias', 'Setting and collecting tuition from families'), T('Seguimiento académico acordado; registros según el modo de matrícula', 'Agreed academic follow-up; records according to the enrollment arrangement')],
            [T('Reunir a las familias comprometidas', 'Recruiting the committed families'), T('Cambio sustantivo ante MSA-CESS si la sede quiere ser Component School', 'Substantive Change with MSA-CESS if the site seeks to be a Component School')]], [0.5, 0.5]), k.sp(5)]
    s += [k.P(T('DOS MODELOS', 'TWO MODELS'), 'eyebrow'),
          k.grid([(T('Microschool operada localmente', 'Locally operated microschool'), T('Tú operas el programa presencial. Definís matrícula, servicios, registros, avisos a padres y uso del local; Chanak presta los servicios académicos acordados.', 'You run the in-person program. You define enrollment, services, records, parental notices and site use; Chanak provides the agreed academic services.'), TEAL),
                  ('Component School', T('Una sede que busca incorporarse al sistema institucional de Chanak. Chanak presenta un cambio sustantivo ante MSA-CESS, que decide la revisión y la evaluación de la sede. Tú atiendes los requisitos estatales y locales.', 'A location seeking to join Chanak’s institutional system. Chanak files a Substantive Change with MSA-CESS, which determines review and site evaluation. You address applicable state and local requirements.'), GOLD)]), k.sp(3)]
    s += [k.P(T('TU EQUIPO', 'YOUR TEAM'), 'eyebrow'),
          k.grid([(T('Coordinador', 'Coordinator'), T('Organiza al personal y el seguimiento académico; puede supervisar varias sedes.', 'Organizes staff and academic follow-through; may oversee multiple sites.'), BLUE),
                  ('Mentor', T('Apoya las metas diarias, supervisa las evaluaciones y sigue el avance.', 'Supports daily goals, supervises assessments and tracks progress.'), TEAL),
                  (T('Asistente', 'Assistant'), T('Ayuda con rutinas y materiales, bajo el mentor.', 'Helps with routines and materials, under the mentor.'), GOLD)], cols=3), PageBreak()]
    # 4 aprender
    s += k.opener(T('Cómo se aprende', 'How learning works'), T('Chanak Flex: la misma unidad, en pantalla o en papel', 'Chanak Flex: the same unit, on screen or on paper'),
        T('Las unidades tienen lección, práctica y evaluación. Una unidad se domina con 80 % o más en el examen. El contenido se guía por los estándares B.E.S.T. de Florida y los recursos de CPALMS.', 'Units have a lesson, practice and an assessment. A unit is mastered at 80% or higher on the unit exam. Content is guided by Florida B.E.S.T. standards and CPALMS resources.'))
    lab = dict(unit=T('Unidad 4 · Fracciones', 'Unit 4 · Fractions'), lesson=T('Fracciones equivalentes', 'Equivalent fractions'), q=T('¿Qué fracción es equivalente a 1/2?', 'Which fraction is equivalent to 1/2?'), opts=['1/3', '2/4', '3/5', '4/9'],
               mastery=T('Dominio 80 %', 'Mastery 80%'), screen=T('EN PANTALLA', 'ON SCREEN'), paper=T('EN PAPEL (A4 o Carta)', 'ON PAPER (A4 or Letter)'), paper_note=T('La clave de respuestas se descarga aparte.', 'The answer key downloads separately.'))
    s += [ScreenPaper(k, lab, 74 * mm), k.sp(1),
          k.grid([(T('Imprime unidades o cursos completos', 'Print units or full courses'), T('Para quien trabaja mejor sin pantalla. La clave de respuestas se descarga aparte para que el estudiante se autocorrija.', 'For students who work better away from a screen. The answer key downloads separately so students can self-check.'), TEAL),
                  (T('Evaluación oficial supervisada', 'Official supervised assessment'), T('El examen de la unidad se hace en pantalla, supervisado por un adulto. Si no se llega al 80 %, se re-enseñan los objetivos débiles.', 'The unit exam is taken on screen, supervised by an adult. Under 80%, weak objectives are re-taught.'), BLUE)]), k.sp(2),
          k.P(T('EL MODELO 60/20/20', 'THE 60/20/20 MODEL'), 'eyebrow'),
          k.stats([('60 %', T('Core USA', 'Core USA')), ('20 %', T('Extensión Local', 'Local Extension')), ('20 %', T('Life Skills, Character & Leadership', 'Life Skills, Character & Leadership'))]), k.sp(3),
          k.sp(2), domains(k, lang, True), PageBreak()]
    # 5 presupuesto
    s += k.opener(T('Presupuesto', 'Budget'), T('Presupuesto inicial y mensual, con escenarios', 'Starting and monthly budget, with scenarios'),
        T('Tú presupuestas tus costes locales. Chanak cobra las cuotas institucionales siguientes; el convenio fija los importes que se facturan a las familias y los meses de facturación.', 'You budget your local costs. Chanak charges the institutional fees below; the agreement sets the amounts billed to families and the billing months.'))
    s += [k.table([T('Concepto', 'Item'), T('Cuota institucional de Chanak', 'Chanak institutional fee')], [
            [T('Alta única de la sede', 'One-time site onboarding'), T('US$2,500: US$1,250 al inicio del convenio y US$1,250 al arranque escolar, antes de activar la sede.', 'US$2,500: US$1,250 at the start of the agreement and US$1,250 at school startup, before site activation.')],
            [T('Servicios académicos', 'Academic services'), T('US$40 por estudiante activo al mes. Los meses de facturación y los servicios incluidos se detallan en el convenio.', 'US$40 per active student per month. Billing months and included services are specified in the agreement.')],
            [T('Supervisión anual (Component School)', 'Annual oversight (Component School)'), T('Hasta 100 estudiantes US$850 · 101–249 US$975 · 250–499 US$1,225 · 500–749 US$1,525 · 750–1,000 US$1,925 · más de 1,000 US$2,075.', 'Up to 100 students US$850 · 101–249 US$975 · 250–499 US$1,225 · 500–749 US$1,525 · 750–1,000 US$1,925 · more than 1,000 US$2,075.')],
            [T('Revisión externa', 'External review'), T('La revisión de MSA-CESS, visitas y viajes, si corresponden, se cotizan aparte.', 'MSA-CESS review, visits and travel, if applicable, are quoted separately.')]], [0.3, 0.7]), k.sp(5)]
    L = dict(id=lang, local_title=T('Tu presupuesto local (editable: escribe en los campos)', 'Your local budget (editable: type in the fields)'),
             local_rows=[T('Personal (mensual)', 'Staff (monthly)'), T('Alquiler o uso del local (mensual)', 'Rent or site use (monthly)'), T('Seguros y permisos (anual)', 'Insurance and permits (annual)'), T('Mobiliario y materiales (inicial)', 'Furniture and supplies (initial)'), T('Tecnología y conexión (inicial)', 'Technology and internet (initial)'), T('Verificación de antecedentes', 'Background checks'), T('Imprevistos', 'Contingency')],
             chanak_title=T('Escenarios con las cuotas de Chanak', 'Scenarios with Chanak’s fees'), scen_head=[T('Estudiantes activos', 'Active students'), T('Servicios / mes', 'Services / month'), T('Alta única', 'One-time')],
             scen=[['5', 'US$200', 'US$2,500'], ['10', 'US$400', 'US$2,500'], ['15', 'US$600', 'US$2,500'], ['20', 'US$800', 'US$2,500']],
             scen_note=T('Solo cuotas confirmadas de Chanak. Excluye supervisión anual de Component School, revisión externa y todos tus costes locales.', 'Confirmed Chanak fees only. Excludes Component School annual oversight, external review and all your local costs.'))
    s += [BudgetSheet(k, L, 82 * mm), k.sp(1),
          k.P(T('Calculadora con escenarios por etapa y plantilla en Excel: chanakacademy.org/microschools/presupuesto/ (código QR en la última página).', 'Calculator with scenarios by stage and an Excel template: chanakacademy.org/en/microschools/budget/ (QR code on the last page).'), 'small'), PageBreak()]
    # 6 local y requisitos
    s += k.opener(T('Tu local y los requisitos', 'Your site and requirements'), T('Una cosa son los requisitos del programa. Otra, los del estado.', 'Program requirements are one thing. State requirements are another.'))
    s += [k.grid([(T('Requisitos del programa Chanak', 'Chanak program requirements'), T('• Familias comprometidas: desde 5 en EE. UU.<br/>• Entidad operadora legalmente constituida que firma el convenio con Chanak<br/>• Coordinador y mentores con formación de Chanak y verificación de antecedentes<br/>• Un local bajo tu control, semana modelo y plan de registros<br/>• Convenio por escrito antes de la activación', '• Committed families: from 5 in the U.S.<br/>• Legally constituted operator entity that signs the agreement with Chanak<br/>• Coordinator and mentors with Chanak training and background checks<br/>• A site you control, a sample week and a records plan<br/>• A written agreement before activation'), TEAL),
                  (T('Requisitos estatales y locales', 'State and local requirements'), T('• Clasificación, registro o aprobación como escuela privada, si se exige<br/>• Uso del edificio, incendios y seguridad<br/>• Reglas de guardería según edades y horas atendidas<br/>• Seguros y verificación del personal que exija tu estado<br/>• Reglas de fondos como ESA, con su propia elegibilidad', '• Private-school classification, registration or approval, where required<br/>• Building use, fire and safety rules<br/>• Childcare rules for the ages and hours served<br/>• Insurance and staff screening required by your state<br/>• Funding program rules, such as ESA, with their own eligibility'), GOLD)]), k.sp(1),
          k.callout(T('Chanak orienta y acompaña, pero no sustituye el asesoramiento legal local. La autorización del local, la acreditación, los fondos ESA y la admisión requieren comprobaciones independientes. Una Microschool no queda acreditada automáticamente como sede aparte. Chanak no promete financiación, número de alumnos ni rentabilidad.', 'Chanak guides and accompanies you, but does not replace local legal advice. Site authorization, accreditation, ESA funding and admission each require independent verification. A microschool is not automatically accredited as a separate site. Chanak does not promise funding, enrollment numbers or profit.'), CORAL), k.sp(3),
          k.P(T('PREPARA TU LOCAL', 'PREPARE YOUR SITE'), 'eyebrow'),
          k.table([T('Reúne lo que puedas', 'Gather what you can'), T('Para qué sirve', 'What it is for')], [
              [T('Estado, municipio y dirección exacta', 'State, municipality and exact address'), T('Saber qué normas aplican', 'To know which rules apply')],
              [T('Grados, horario y tamaño del grupo', 'Grades, hours and group size'), T('Definir ratio, espacio y personal', 'To define ratio, space and staffing')],
              [T('Plano y uso previsto del espacio', 'Floor plan and intended use'), T('Revisión de viabilidad', 'Feasibility review')],
              [T('Esquema del personal y políticas de seguridad', 'Staffing outline and safety policies'), T('Preparar la sede y la formación', 'To prepare the site and training')],
              [T('Clasificación estatal y reglas de guardería', 'State classification and childcare rules'), T('Evitar sorpresas al abrir', 'To avoid surprises at opening')]], [0.55, 0.45]), PageBreak()]
    # 7 proceso y 90 días
    s += k.opener(T('El camino', 'The path'), T('De la consulta a la apertura, y los primeros 90 días', 'From inquiry to opening, and the first 90 days'))
    s += [k.steps([(T('Enviar la consulta', 'Submit an inquiry'), T('Organización, contacto, estado y ciudad, grados y tamaño del grupo, fecha objetivo y situación del local.', 'Organization, contact, state and city, grades and group size, opening target and site status.')),
                   (T('Revisar la viabilidad', 'Review feasibility'), T('Dirección, plano, uso del espacio, personal, matrícula estimada, presupuesto preliminar y requisitos aplicables.', 'Address, floor plan, space use, staffing, estimated enrollment, preliminary budget and applicable requirements.')),
                   (T('Acordar el alcance', 'Agree on scope'), T('Responsabilidades, escuela de registro, formación, cuotas a estudiantes, quién factura a las familias y cuándo se paga cada parte.', 'Responsibilities, school of record, training, student fees, who invoices families and when each part is paid.')),
                   (T('Preparar la sede', 'Prepare the site'), T('Políticas, registros del personal, permisos y evidencias de formación. Si es Component School, Chanak coordina el cambio sustantivo con MSA-CESS.', 'Policies, staffing records, permissions and training evidence. For Component School, Chanak coordinates the Substantive Change with MSA-CESS.')),
                   (T('Abrir y monitorear', 'Open and monitor'), T('Convenio, hitos de pago y revisión de preparación antes de activar el sistema; después, seguimiento durante el primer periodo.', 'Agreement, payment milestones and readiness review before system activation; then monitoring during the first term.'))]), k.sp(3),
          k.P(T('PRIMEROS 90 DÍAS (SECUENCIA DE EJEMPLO)', 'FIRST 90 DAYS (SAMPLE SEQUENCE)'), 'eyebrow'),
          DayTimeline(k, [(T('Días 1–30', 'Days 1–30'), T('Confirmar el modelo', 'Confirm the model'), T('Modo de matrícula, documentos del local y del personal; arranca la formación.', 'Enrollment arrangement, site and staff documents; training begins.')),
                          (T('Días 31–60', 'Days 31–60'), T('Preparar la sede', 'Prepare the site'), T('Evidencias de formación, políticas de seguridad, semana modelo y revisión de preparación.', 'Training evidence, safety policies, sample week and readiness review.')),
                          (T('Días 61–90', 'Days 61–90'), T('Abrir con seguimiento', 'Open with monitoring'), T('Activar el sistema, matricular a las familias y vigilar las primeras semanas.', 'Activate the system, enroll families and monitor the first weeks.'))], 52 * mm),
          k.P(T('Orientativo: los plazos dependen de tu estado, tu local y la revisión que corresponda. Chanak no garantiza fechas.', 'Illustrative: timing depends on your state, your site and the review required. Chanak does not guarantee dates.'), 'small'), PageBreak()]
    # 8 FAQ
    s += k.opener(T('Preguntas frecuentes', 'Frequently asked questions'), T('Lo que suelen preguntar los fundadores', 'What founders usually ask'))
    s += [k.table([T('Pregunta', 'Question'), T('Respuesta', 'Answer')], [
            [T('¿Cuántas familias necesito?', 'How many families do I need?'), T('Desde 5 familias comprometidas en Estados Unidos.', 'From 5 committed families in the United States.')],
            [T('¿Mi sede queda acreditada automáticamente?', 'Is my site accredited automatically?'), T('No. Chanak International Academy tiene acreditación institucional de MSA-CESS (FL175). Incorporar una sede requiere un trámite y una decisión específicos de MSA.', 'No. Chanak International Academy holds institutional MSA-CESS accreditation (FL175). Adding a site requires a specific MSA process and decision.')],
            [T('¿Qué registros reciben las familias?', 'What records do families receive?'), T('Chanak emite registros y, cuando corresponde, diplomas a estudiantes matriculados en el programa aplicable que cumplan los requisitos. El convenio explica dónde se matriculan y quién conserva cada registro.', 'Chanak issues records and, when applicable, diplomas to students enrolled in the applicable program who meet requirements. The agreement explains where students enroll and who keeps each record.')],
            [T('¿Pueden usar ESA o fondos estatales?', 'Can families use ESA or state funds?'), T('Depende del programa del estado y del modo de matrícula. Se comprueba aparte; Chanak no promete financiación.', 'It depends on the state program and the enrollment arrangement. It is verified separately; Chanak does not promise funding.')],
            [T('¿Quién fija la cuota?', 'Who sets tuition?'), T('Tu organización. Las familias reciben por escrito el precio y lo que incluye antes de matricularse.', 'Your organization. Families receive the price and what it includes in writing before enrolling.')],
            [T('¿Y si mi grupo es de otro país?', 'What if my group is in another country?'), T('Los requisitos y mínimos cambian. España y otros países se explican en páginas aparte.', 'Requirements and minimums change. Spain and other countries are explained on separate pages.')]], [0.32, 0.68]), k.sp(8), trust(k, lang), PageBreak()]
    # 9 hoja para la iglesia
    s += k.opener(T('Para tu equipo directivo', 'For your leadership team'), T('Una página para llevar a tu iglesia o junta', 'One page to take to your church or board'))
    s += [k.callout(T('<b>Qué es.</b> Una jornada escolar cristiana, presencial y en grupo pequeño, dirigida por nuestro propio equipo, con el currículo y la plataforma de una escuela acreditada (Chanak).<br/><br/><b>Qué ponemos nosotros.</b> Personal, local y relación con las familias. Chanak aporta currículo, SIS, formación y seguimiento académico.<br/><br/><b>Qué hace falta.</b> Un grupo de familias comprometidas (desde 5), un equipo cualificado, un local seguro y un convenio por escrito.<br/><br/><b>Cuánto cuesta (cuotas de Chanak).</b> Alta única US$2,500; US$40 por estudiante activo al mes. Los costes locales los presupuestas tú.<br/><br/><b>Qué no es.</b> Una acreditación automática, una promesa de financiación ni un sustituto de las aprobaciones estatales y locales.<br/><br/><b>Siguiente paso.</b> Solicitar una primera conversación en chanakacademy.org' + page + '.',
                       '<b>What it is.</b> A small, in-person Christian school day led by our own team, using an accredited school’s curriculum and platform (Chanak).<br/><br/><b>What we provide.</b> Staff, site and relationships with families. Chanak provides curriculum, SIS, training and academic follow-up.<br/><br/><b>What it takes.</b> A committed group of families (from 5), a qualified team, a safe site and a written agreement.<br/><br/><b>What it costs (Chanak fees).</b> One-time US$2,500; US$40 per active student per month. You budget local costs.<br/><br/><b>What it is not.</b> Automatic accreditation, a funding promise or a replacement for state and local approvals.<br/><br/><b>Next step.</b> Request a first conversation at chanakacademy.org' + page + '.'), GOLD),
          k.sp(3), k.P(T('OTROS TERRITORIOS', 'OTHER TERRITORIES'), 'eyebrow'),
          k.P(T('¿Buscas España u otro país? Los requisitos, la autorización y los mínimos son distintos y se explican aparte en chanakacademy.org/microschools/.', 'Looking for Spain or another country? Requirements, authorization and minimums differ and are explained separately at chanakacademy.org/microschools/en/.')), k.sp(4)]
    s += [k.cta(T('Solicita una conversación de alianza · chanakacademy.org' + page, 'Request a partnership conversation · chanakacademy.org' + page)), k.sp(5),
          qrrow(k, [(SITE + page + '#apply', T('Solicitar', 'Apply')), (SITE + T('/microschools/presupuesto/', '/en/microschools/budget/'), T('Calculadora', 'Calculator')), (SITE + page, T('Página del fundador', 'Founder page'))]), k.sp(3),
          k.P('administration@chanakacademy.org', 'small')]
    return k, s

# ════════════════════════════ OFF-CAMPUS ════════════════════════════
def off_campus(lang, pm):
    es = lang == 'es'; T = (lambda a, b: a if es else b)
    k = Kit('A4', pm, lang, 'Off-Campus K–12')
    s = k.cover('hero-offcampus.webp', T('Una escuela americana cristiana, desde casa', 'An American Christian school, from home'),
        T('Chanak Flex en pantalla o en papel, un plan individual, un mentor que te conoce y un expediente oficial emitido por Chanak.', 'Chanak Flex on screen or on paper, an individual plan, a mentor who knows you and an official record issued by Chanak.'),
        T('Dosier Off-Campus · K–12', 'Off-Campus Dossier · K–12'), focus=(0.5, 0.4), badges=('MSA-CESS', 'FLDOE #134620'))
    s += k.opener(T('Por qué Chanak', 'Why Chanak'), T('No compras solo libros: matriculas a tu hijo en una escuela', 'You are not just buying books: you enroll your child in a school'),
        T('Plan individual, mentor, plataforma y expediente, conectados y supervisados. Sabes qué estudia tu hijo, cómo avanza y qué documento oficial recibirá.', 'An individual plan, a mentor, a platform and a record, connected and supervised. You know what your child studies, how they progress and which official record they will receive.'))
    s += [k.stats([('K–12', T('Kindergarten a 12.º', 'Kindergarten to 12th')), ('80 %', T('dominio para avanzar', 'mastery to advance')), ('60/20/20', T('Core · Local · Carácter', 'Core · Local · Character')), ('PEI', T('plan individual', 'individual plan'))]), k.sp(5),
          k.grid([(T('Plan individual (PEI)', 'Individual plan (PEI)'), T('Diagnóstico académico y Plan Educativo Individualizado: nivel real, metas, ritmo y vía curricular.', 'Academic diagnostic and Individualized Education Plan: real level, goals, pace and curriculum path.'), BLUE),
                  (T('Mentor asignado', 'Assigned mentor'), T('Alguien que conoce a tu hijo, revisa evidencias, ajusta el plan y te avisa a tiempo.', 'Someone who knows your child, reviews evidence, adjusts the plan and alerts you early.'), TEAL),
                  (T('Un solo acceso al SIS', 'One SIS login'), T('Avance por bloque, alertas, calendario, circulares y documentos para familia, estudiante y mentor.', 'Progress by block, alerts, calendar, newsletters and documents for family, student and mentor.'), GOLD),
                  (T('Expediente oficial', 'Official record'), T('Boletines, transcript y, en High School, diploma emitidos por Chanak al cumplir los requisitos.', 'Report cards, transcript and, in High School, a diploma issued by Chanak once requirements are met.'), CORAL)]), PageBreak()]
    # un día de aprendizaje
    s += k.opener(T('Un día de aprendizaje', 'A day of learning'), T('Tres bloques que forman a la persona completa', 'Three blocks that form the whole person'),
        T('Cada familia organiza su rutina. Este es un día de ejemplo, ilustrativo.', 'Each family organizes its routine. This is an illustrative sample day.'))
    s += [DayTimeline(k, [(T('Mañana', 'Morning'), T('Bloque A · Core USA', 'Block A · Core USA'), T('Matemáticas, ELA, ciencias y estudios sociales en Chanak Flex.', 'Math, ELA, science and social studies in Chanak Flex.')),
                          (T('Media mañana', 'Mid-morning'), T('Mentor y familia', 'Mentor and family'), T('Revisión de evidencias y dudas; ajuste del plan.', 'Evidence review and questions; plan adjustments.')),
                          (T('Tarde', 'Afternoon'), T('Bloque B · Extensión Local', 'Block B · Local Extension'), T('Proyecto mensual sobre la historia, cultura y sociedad de su país.', 'Monthly project on their country’s history, culture and society.')),
                          (T('Semana', 'Weekly'), T('Bloque C · Life Skills', 'Block C · Life Skills'), T('Un rasgo de carácter con devocional familiar.', 'A character trait with a family devotional.'))], 62 * mm), k.sp(5),
          table_blocks(k, lang), k.sp(4), k.P(T('LOS SIETE DOMINIOS DE FORMACIÓN', 'THE SEVEN FORMATION DOMAINS'), 'eyebrow'), domains(k, lang), PageBreak()]
    # Flex pantalla y papel
    s += k.opener('Chanak Flex', T('Nuestra plataforma, en pantalla o en papel', 'Our platform, on screen or on paper'),
        T('Chanak Flex LMS es la vía curricular principal: unidades con lección, práctica y evaluación, alineadas con Florida (B.E.S.T., NGSSS y CPALMS) y una cosmovisión bíblica.', 'Chanak Flex LMS is the main curriculum path: units with lesson, practice and assessment, aligned with Florida (B.E.S.T., NGSSS and CPALMS) and a biblical worldview.'))
    lab = dict(unit=T('Unidad 4 · Fracciones', 'Unit 4 · Fractions'), lesson=T('Fracciones equivalentes', 'Equivalent fractions'), q=T('¿Qué fracción es equivalente a 1/2?', 'Which fraction is equivalent to 1/2?'), opts=['1/3', '2/4', '3/5', '4/9'],
               mastery=T('Dominio 80 %', 'Mastery 80%'), screen=T('LA MISMA UNIDAD, EN PANTALLA', 'THE SAME UNIT, ON SCREEN'), paper=T('…Y EN PAPEL A4', '…AND ON A4 PAPER'), paper_note=T('La clave de respuestas se descarga aparte.', 'The answer key downloads separately.'))
    s += [ScreenPaper(k, lab), k.P(T('Maqueta ilustrativa sin datos de estudiantes.', 'Illustrative mock-up with no student data.'), 'small'), k.sp(2),
          k.table([T('Paso de la unidad', 'Unit step'), T('Qué ocurre', 'What happens')], [
              [T('Lección y práctica', 'Lesson and practice'), T('Concepto, vocabulario y ejemplos; prácticas con corrección inmediata.', 'Concept, vocabulary and examples; practice with immediate feedback.')],
              ['Self-Test', T('Autoevaluación: con 90 % o más se abre el examen de la unidad.', 'Self-assessment: 90% or more opens the unit exam.')],
              ['Unit Test', T('Examen oficial, supervisado en pantalla por un adulto. <b>80 % o más = unidad dominada.</b>', 'Official assessment, supervised on screen by an adult. <b>80% or more = unit mastered.</b>')],
              [T('Re-enseñanza', 'Re-teach'), T('Si no se llega al 80 %, se repasan solo los objetivos débiles y se repite el examen.', 'Under 80%, only the weak objectives are reviewed and the exam is repeated.')]], [0.25, 0.75]), k.sp(4),
          k.grid([(T('Impresión A4', 'A4 printing'), T('Descarga unidades o el curso completo desde el perfil de la familia y trabaja con lápiz y papel. La clave de respuestas va aparte, para que el estudiante se autocorrija.', 'Download units or the full course from the family profile and work with pencil and paper. The answer key is separate, so students can self-check.'), TEAL),
                  (T('Otras editoriales, según el PEI', 'Other publishers, per the PEI'), T('Si el PEI lo recomienda, se pueden usar A.C.E., LIFEPAC o Christian Light. La familia adquiere esos materiales por separado y Chanak certifica el avance.', 'If the PEI recommends it, A.C.E., LIFEPAC or Christian Light can be used. Families acquire those materials separately and Chanak certifies progress.'), GOLD)]), PageBreak()]
    # PEI, mentor, familia, evaluación
    s += k.opener(T('Cómo funciona', 'How it works'), T('Plan, mentor, familia y evaluación', 'Plan, mentor, family and assessment'))
    s += [k.steps([(T('Diagnóstico y PEI', 'Diagnostic and PEI'), T('Evaluamos el nivel real en cada materia troncal y construimos el Plan Educativo Individualizado, con la vía curricular elegida.', 'We assess the real level in each core subject and build the Individualized Education Plan with the chosen curriculum path.')),
                   (T('El mentor', 'The mentor'), T('Revisa evidencias, ajusta el plan y mantiene a la familia al día. En Homeschool Guiado, mentoría familiar mensual; en Full Enrollment, mentoría individual semanal.', 'Reviews evidence, adjusts the plan and keeps the family informed. In Guided Homeschool, monthly family mentoring; in Full Enrollment, weekly individual mentoring.')),
                   (T('El papel de la familia', 'The family’s role'), T('Organiza la rutina, acompaña el trabajo, supervisa los exámenes de unidad y comunica dificultades a tiempo.', 'Organizes the routine, accompanies the work, supervises unit exams and communicates difficulties early.')),
                   (T('Evaluación y expediente', 'Assessment and record'), T('Se avanza al dominar (80 %). Chanak emite boletines, transcript y, en High School, diploma al cumplir los requisitos.', 'Students advance by mastering (80%). Chanak issues report cards, a transcript and, in High School, a diploma once requirements are met.'))]), k.sp(4),
          k.P(T('SCOPE & SEQUENCE', 'SCOPE & SEQUENCE'), 'eyebrow'),
          k.P(T('Chanak organiza su Scope & Sequence K–12: qué se enseña en cada grado y materia, en qué orden y con cuántos créditos en High School (24 créditos de secundaria). El PEI parte de esa secuencia y la ajusta al nivel real del estudiante: puede cursar una materia por debajo o por encima de su grado (nivelación) sin perder el recorrido.', 'Chanak organizes its K–12 Scope & Sequence: what is taught in each grade and subject, in what order and with how many credits in High School (24 secondary credits). The PEI starts from that sequence and adjusts it to the student’s real level: they can take a subject below or above their grade (leveling) without losing the path.')),
          k.sp(6), trust(k, lang), PageBreak()]
    # comparación y costes
    s += k.opener(T('Planes y costes', 'Plans and costs'), T('Homeschool Guiado y Full Enrollment', 'Guided Homeschool and Full Enrollment'), T('Importes confirmados en chanakacademy.org/tarifas (curso 2026–2027). Recibes el importe exacto por escrito antes de pagar.', 'Amounts confirmed at chanakacademy.org/en/tuition (2026–2027 school year). You receive the exact amount in writing before paying.'))
    s += [k.table(['', T('Homeschool Guiado', 'Guided Homeschool'), 'Full Enrollment · Guided Virtual School'], [
            [T('<b>Dónde</b>', '<b>Where</b>'), T('Solo fuera de EE. UU.', 'Outside the U.S. only'), T('EE. UU., fondos ESA e internacional', 'U.S., ESA funds and international')],
            [T('<b>Incluye</b>', '<b>Includes</b>'), T('Diagnóstico académico y PEI · mentoría familiar mensual · plataforma, seguimiento e informes · currículo Chanak Flex (en línea o imprimible)', 'Academic diagnostic and PEI · monthly family mentoring · platform, tracking and reports · Chanak Flex curriculum (online or printable)'), T('Tres clases en vivo de inglés (ELA) por semana · mentoría individual semanal y Life Skills en vivo · seguimiento académico y prueba estandarizada', 'Three live English (ELA) classes per week · weekly individual mentoring and live Life Skills · academic tracking and standardized test')],
            [T('<b>Mensualidad</b>', '<b>Monthly fee</b>'), T('70 €/mes en España · US$80/mes en Latinoamérica y resto del mundo', '€70/month in Spain · US$80/month in Latin America and the rest of the world'), T('K–5 US$275 · 6–8 US$320 · 9–12 US$365 (10 mensualidades)', 'K–5 US$275 · 6–8 US$320 · 9–12 US$365 (10 monthly payments)')],
            [T('<b>Matrícula anual</b>', '<b>Annual enrollment</b>'), T('180 € en España · US$180 en el resto', '€180 in Spain · US$180 elsewhere'), 'US$295'],
            [T('<b>Otras formas de pago</b>', '<b>Other payment options</b>'), '—', T('Trimestral (K–5 US$825 · 6–8 US$960 · 9–12 US$1,095, 4 cuotas) o colegiatura anual (US$2,750 · 3,200 · 3,650)', 'Quarterly (K–5 US$825 · 6–8 US$960 · 9–12 US$1,095, 4 payments) or annual tuition (US$2,750 · 3,200 · 3,650)')]], [0.18, 0.41, 0.41]), k.sp(4),
          k.P(T('EXCLUSIONES Y CONDICIONES CONFIRMADAS', 'CONFIRMED EXCLUSIONS AND CONDITIONS'), 'eyebrow'),
          k.callout(T('• <b>Materiales curriculares aparte</b> en Homeschool Guiado cuando se elige otra editorial; Chanak Flex no requiere comprar libros. Te indicamos por escrito qué materiales necesitas y su coste antes de formalizar.<br/>• La <b>prueba diagnóstica de entrada</b> independiente cuesta US$58 donde se ofrece por separado.<br/>• La <b>matrícula anual</b> incluye el diagnóstico académico inicial, el PEI y la inducción; una vez abonada no se devuelve, salvo los derechos de desistimiento, cancelación o reembolso que establezca la legislación aplicable.<br/>• <b>Fondos ESA:</b> en los estados donde Chanak es proveedor aprobado puedes solicitar el pago con tus fondos estatales; la elegibilidad y cada autorización las decide el programa de tu estado.<br/>• Esta solicitud no implica admisión ni genera un cargo hasta completar los pasos de matrícula.', '• <b>Curriculum materials are separate</b> in Guided Homeschool when another publisher is chosen; Chanak Flex does not require buying books. We tell you in writing which materials you need and their cost before you enroll.<br/>• The independent <b>entry diagnostic</b> costs US$58 where it is offered separately.<br/>• <b>Annual enrollment</b> includes the initial academic diagnostic, the PEI and onboarding; once paid it is non-refundable except for withdrawal, cancellation or refund rights set by applicable law.<br/>• <b>ESA funds:</b> in states where Chanak is an approved provider you may request payment with state funds; eligibility and each authorization are decided by your state’s program.<br/>• An application does not imply admission or create a charge until enrollment steps are completed.'), CORAL), k.sp(4),
          k.P(T('Servicios de otras modalidades no se prometen aquí. Comprueba siempre en chanakacademy.org/tarifas.', 'Services of other modalities are not promised here. Always check chanakacademy.org/en/tuition.'), 'small'), PageBreak()]
    # inicio
    s += k.opener(T('Cómo empezar', 'How to start'), T('De la orientación al primer día de clases', 'From orientation to the first day of class'))
    s += [k.steps([(T('Orientación', 'Orientation'), T('Conocemos país, edad y situación del estudiante y te orientamos sin compromiso.', 'We learn the student’s country, age and situation and guide you with no obligation.')),
                   (T('Diagnóstico', 'Diagnostic'), T('Diagnóstico académico inicial, incluido en la matrícula anual.', 'Initial academic diagnostic, included in the annual enrollment fee.')),
                   ('PEI', T('Recibes la ruta, la vía curricular elegida, los servicios y la inversión, antes de pagar.', 'You receive the path, the chosen curriculum route, services and investment, before you pay.')),
                   (T('Matrícula', 'Enrollment'), T('Formalización en el SIS, mentor asignado e inicio de clases.', 'Formalization in the SIS, assigned mentor and start of classes.'))]), k.sp(4),
          k.table([T('Pregunta', 'Question'), T('Respuesta', 'Answer')], [
              [T('¿Chanak Flex se puede imprimir?', 'Can Chanak Flex be printed?'), T('Sí: unidades o curso completo en A4. La evaluación oficial de la unidad se hace supervisada en pantalla.', 'Yes: units or a full course on A4. The official unit assessment is taken supervised on screen.')],
              [T('¿Qué pasa si mi hijo va por delante o por detrás?', 'What if my child is ahead or behind?'), T('El PEI nivela: puede cursar una materia por debajo o por encima de su grado.', 'The PEI levels: they can take a subject below or above their grade.')],
              [T('¿Chanak sustituye la normativa de mi país?', 'Does Chanak replace my country’s rules?'), T('No. Chanak registra y acompaña al estudiante como escuela privada de Florida; la familia conserva la responsabilidad de cumplir la normativa del país donde reside.', 'No. Chanak registers and accompanies the student as a Florida private school; the family remains responsible for complying with the rules of the country where they live.')]], [0.36, 0.64]), k.sp(5),
          k.cta(T('Solicita orientación gratuita · chanakacademy.org/off-campus', 'Request free guidance · chanakacademy.org/off-campus/en/')), k.sp(4),
          qrrow(k, [(SITE + T('/off-campus/', '/off-campus/en/'), T('Programa', 'Program')), (SITE + T('/tarifas/', '/en/tuition/'), T('Tarifas', 'Tuition')), (SITE + '/matricula/', T('Matrícula', 'Enroll'))]), k.sp(3),
          k.P('offcampus@chanakacademy.org', 'small')]
    return k, s

def table_blocks(k, lang):
    es = lang == 'es'; T = (lambda a, b: a if es else b)
    return k.table([T('Bloque', 'Block'), T('Qué trabaja', 'What it covers'), T('Peso', 'Weight')], [
        ['A · Core USA', T('Matemáticas, ELA, ciencias, estudios sociales, Biblia y electivas con estándares de Florida y cosmovisión bíblica. Vía: Chanak Flex, o cuadernillos de otras editoriales según el PEI.', 'Math, ELA, science, social studies, Bible and electives with Florida standards and a biblical worldview. Path: Chanak Flex, or other publishers’ workbooks per the PEI.'), '60 %'],
        ['B · ' + T('Extensión Local', 'Local Extension'), T('Un proyecto al mes sobre historia, cultura y sociedad de su país, mirando los siete ámbitos de influencia.', 'A monthly project on their country’s history, culture and society, through the seven spheres of influence.'), '20 %'],
        ['C · Life Skills, Character & Leadership', T('Un rasgo de carácter cada semana con devocional familiar, proyectos por trimestre, finanzas, empleabilidad y propósito. ChanakCoins reconoce el esfuerzo sin afectar las notas.', 'A character trait each week with a family devotional, quarterly projects, finances, employability and purpose. ChanakCoins recognize effort without affecting grades.'), '20 %']], [0.26, 0.62, 0.12])

# ════════════════════════════ DUAL DIPLOMA ════════════════════════════
def dual(lang, pm):
    es = lang == 'es'; T = (lambda a, b: a if es else b)
    k = Kit('A4', pm, lang, 'Dual Diploma')
    s = k.cover('hero-dualdiploma.webp', T('El High School Diploma estadounidense, sin cambiar de colegio', 'The U.S. High School Diploma, without changing schools'),
        T('Tu hijo sigue en su centro y suma una ruta americana con mentoría semanal. Chanak revisa su expediente y completa solo lo que falta.', 'Your child stays at their school and adds an American pathway with weekly mentoring. Chanak reviews their record and completes only what is missing.'),
        T('Dosier Dual Diploma', 'Dual Diploma Dossier'), focus=(0.5, 0.35), badges=('MSA-CESS', 'FLDOE #134620'))
    s += k.opener(T('Dos recorridos a la vez', 'Two journeys at once'), T('Una ruta americana construida sobre lo que ya estudia', 'An American pathway built on what they already study'),
        T('El estudiante mantiene su colegio, instituto o ciclo de FP y su calendario. Chanak revisa su expediente, define qué créditos pueden reconocerse y completa lo pendiente en línea.', 'The student keeps their school, institute or vocational track and their calendar. Chanak reviews their record, defines which credits may be recognized and completes the rest online.'))
    L = dict(years=['9', '10', '11', '12'], home=T('Colegio de origen', 'Home school'), chanak=T('Chanak (en línea)', 'Chanak (online)'), mentor=T('● Mentor semanal', '● Weekly mentor'),
             home_items=[T('Asignaturas habituales de su colegio · calendario y evaluaciones propias', 'Usual subjects at their school · own calendar and assessments'), T('Hasta 18 créditos pueden reconocerse tras revisar el expediente', 'Up to 18 credits may be recognized after record review'), T('Sigue su curso: no repite lo que ya estudia', 'Stays on their track: does not repeat what they already study')],
             chanak_items=[T('English I + Life Skills', 'English I + Life Skills'), T('English II + Life Skills · U.S. History disponible', 'English II + Life Skills · U.S. History available'), T('U.S. History + electiva + Life Skills', 'U.S. History + elective + Life Skills'), T('U.S. Government + Economics + Life Skills', 'U.S. Government + Economics + Life Skills')])
    s += [TwoTracks(k, L), k.P(T('Esquema ilustrativo: el calendario se adapta al nivel del estudiante y a la revisión del expediente.', 'Illustrative scheme: the schedule adapts to the student’s level and record review.'), 'small'), k.sp(3),
          k.stats([(T('hasta 18', 'up to 18'), T('créditos reconocibles (75 %)', 'recognizable credits (75%)')), ('24', T('créditos de secundaria', 'secondary credits')), ('3–5 h', T('por semana', 'per week')), ('100 %', T('en línea (LMS/SIS)', 'online (LMS/SIS)'))]), k.sp(4),
          k.grid([(T('1 · Continúa en su centro', '1 · Stays at their school'), T('Sirve para 7.º–8.º, ESO, Bachillerato, FP y 9.º–12.º de otros sistemas.', 'For grades 7–8, ESO, Bachillerato, vocational tracks and grades 9–12 of other systems.'), BLUE),
                  (T('2 · Revisión individual', '2 · Individual review'), T('Coordinación analiza asignaturas, calificaciones y evidencias. <b>No hay convalidaciones automáticas.</b>', 'Coordination analyzes subjects, grades and evidence. <b>There are no automatic equivalencies.</b>'), TEAL),
                  (T('3 · Completa el Core USA', '3 · Completes the U.S. core'), T('Cursa en Chanak los créditos pendientes con seguimiento en SIS y LMS.', 'Takes the pending credits at Chanak, tracked in the SIS and LMS.'), GOLD)], cols=3), PageBreak()]
    # caso ficticio
    s += k.opener(T('Un caso de ejemplo (ficticio)', 'A sample case (fictional)'), T('Cómo se ve la revisión de un expediente', 'What a record review looks like'),
        T('Estudiante ficticio de 3.º de ESO en España. Muestra cómo se distinguen los créditos reconocidos de los pendientes. Un resultado real depende del expediente de cada estudiante.', 'Fictional student in 3rd year of ESO in Spain. It shows how recognized credits are told apart from pending ones. A real outcome depends on each student’s record.'))
    s += [k.table([T('Área', 'Area'), T('Estado tras la revisión', 'Status after review'), T('Créditos', 'Credits')], [
            [T('Matemáticas', 'Mathematics'), T('Reconocidos (sujeto a revisión)', 'Recognized (subject to review)'), '3'],
            [T('Ciencias', 'Science'), T('Reconocidos (sujeto a revisión)', 'Recognized (subject to review)'), '3'],
            [T('Estudios sociales, World Geography y HOPE', 'Social studies, World Geography and HOPE'), T('Por transferencia', 'By transfer'), '2'],
            [T('Artes', 'Arts'), T('Reconocidos', 'Recognized'), '1'],
            [T('Electivas y lengua del hogar', 'Electives and home language'), T('Reconocidos', 'Recognized'), '7'],
            [T('<b>Total reconocido</b>', '<b>Total recognized</b>'), T('Menos de 18: el plan cubre la diferencia', 'Fewer than 18: the plan covers the difference'), '<b>16</b>'],
            [T('Pendiente en Chanak: los 6 créditos comunes', 'Pending at Chanak: the 6 common credits'), 'English I, II · U.S. History · U.S. Government · Economics · Life Skills · ' + T('electiva', 'elective'), '6'],
            [T('Pendiente en Chanak: diferencia', 'Pending at Chanak: difference'), T('2 créditos de electivas adicionales', '2 additional elective credits'), '2'],
            [T('<b>Plan completo</b>', '<b>Complete plan</b>'), T('16 reconocidos + 8 con Chanak', '16 recognized + 8 with Chanak'), '<b>24</b>']], [0.42, 0.46, 0.12]), k.sp(4),
          k.P(T('OPCIONES VIGENTES Y SIGUIENTE PASO', 'CURRENT OPTIONS AND NEXT STEP'), 'eyebrow'),
          k.grid([(T('Standard u Honors', 'Standard or Honors'), T('Standard sigue el plan de 24 créditos. Honors suma 2 créditos adicionales (26) o 1 crédito universitario de Dual Enrollment, que requiere admisión de la universidad y se registra por separado.', 'Standard follows the 24-credit plan. Honors adds 2 extra credits (26) or 1 college credit through Dual Enrollment, which requires university admission and is recorded separately.'), BLUE),
                  (T('Apoyo', 'Support'), T('Mentor semanal, inglés académico, SIS con Plan de Estudio y LMS con evaluación y retroalimentación.', 'Weekly mentor, academic English, SIS with the Study Plan and LMS with assessment and feedback.'), TEAL),
                  (T('Siguiente paso', 'Next step'), T('Plan de Estudio por escrito con créditos reconocidos, pendientes, itinerario y calendario.', 'A written Study Plan with recognized and pending credits, track and schedule.'), GOLD)], cols=3),
          k.callout(T('<b>Sin garantías.</b> Chanak no garantiza equivalencias, admisión universitaria ni graduación. Solo cuentan los créditos validados con el expediente del colegio de origen.', '<b>No guarantees.</b> Chanak does not guarantee equivalencies, university admission or graduation. Only credits validated with the home school record count.'), CORAL), PageBreak()]
    # plan 24
    s += k.opener(T('El plan de 24 créditos', 'The 24-credit plan'), T('Hasta el 75 % puede venir de tu colegio actual', 'Up to 75% can come from your current school'))
    s += [side(k, k.table([T('Procedencia', 'Source'), T('Créditos', 'Credits')], [[T('Colegio local acreditado', 'Accredited local school'), T('hasta 18 (75 %)', 'up to 18 (75%)')], [T('Cursos de Chanak', 'Chanak courses'), T('mínimo 6', 'minimum 6')], [T('<b>Total de secundaria</b>', '<b>Total secondary</b>'), '<b>24</b>']], [0.62, 0.38], frac=0.47) if False else k.table([T('Procedencia', 'Source'), T('Créditos', 'Credits')], [[T('Colegio local acreditado', 'Accredited local school'), T('hasta 18 (75 %)', 'up to 18 (75%)')], [T('Cursos de Chanak', 'Chanak courses'), T('mínimo 6', 'minimum 6')], [T('<b>Total</b>', '<b>Total</b>'), '<b>24</b>']], [0.62, 0.38]),
               k.table([T('6 créditos comunes de Chanak', 'The 6 common Chanak credits'), T('Créd.', 'Cr.')], [['English I', '1'], ['English II', '1'], ['U.S. History', '1'], ['U.S. Government', '0,5' if es else '0.5'], ['Economics', '0,5' if es else '0.5'], ['Life Skills, Character & Leadership', '1'], [T('Electiva libre', 'Free elective'), '1']], [0.78, 0.22])), k.sp(3),
          k.P(T('Coordinación revisa calificaciones y contenidos de inglés, matemáticas, ciencias, estudios sociales, artes y electivas. En Dual Diploma, World Geography y HOPE se evalúan por transferencia. Si se reconocen menos de 18 créditos, tu plan cubre la diferencia.', 'Coordination reviews grades and content in English, math, science, social studies, arts and electives. In Dual Diploma, World Geography and HOPE are evaluated by transfer. If fewer than 18 credits are recognized, your plan covers the difference.'), 'small'), k.sp(2),
          k.P(T('PLAN COMÚN POR GRADO', 'COMMON PLAN BY GRADE'), 'eyebrow'),
          k.table([T('Grado', 'Grade'), T('Asignaturas', 'Courses'), T('Créditos', 'Credits')], [['9', 'English I + Life Skills', '1,25' if es else '1.25'], ['10', 'English II + Life Skills', '1,25' if es else '1.25'], ['11', T('U.S. History + electiva + Life Skills', 'U.S. History + elective + Life Skills'), '2,25' if es else '2.25'], ['12', 'U.S. Government + Economics + Life Skills', '1,25' if es else '1.25']], [0.14, 0.68, 0.18]),
          k.P(T('U.S. History está disponible desde el primer año; U.S. Government y Economics se cursan en el último año.', 'U.S. History is available from the first year; U.S. Government and Economics are taken in the final year.'), 'small'), k.sp(2),
          PageBreak()]
    # semana y life skills
    s += k.opener(T('Una semana real', 'A real week'), T('Compatible con su colegio y con su vida', 'Compatible with their school and their life'))
    s += [DayTimeline(k, [(T('Mañana', 'Morning'), T('Va a su colegio', 'Attends their school'), T('Como siempre, con su horario y sus evaluaciones.', 'As usual, with its schedule and assessments.')),
                          ('3–5 h', T('Cursos de Chanak', 'Chanak courses'), T('En el LMS, a su ritmo, según la ruta elegida.', 'In the LMS, at their pace, depending on the track.')),
                          (T('1 vez / semana', 'Once a week'), T('Sesión con su mentor', 'Session with their mentor'), T('Avances, dudas y plan de la semana siguiente.', 'Progress, questions and next week’s plan.')),
                          (T('Cada semana', 'Every week'), 'Life Skills', T('Un rasgo de carácter y un proyecto por trimestre.', 'A character trait and a quarterly project.'))], 56 * mm), k.sp(4),
          k.P(T('STANDARD U HONORS', 'STANDARD OR HONORS'), 'eyebrow'),
          k.table([T('Área', 'Area'), 'Standard', 'Honors'], [[T('Inglés', 'English'), T('Ensayos guiados', 'Guided essays'), T('Análisis comparativo con fuentes', 'Comparative analysis with sources')], ['U.S. History', T('Explicar hechos históricos', 'Explain historical facts'), T('Contrastar fuentes primarias', 'Contrast primary sources')], ['Government & Economics', T('Aplicar conceptos a decisiones cotidianas', 'Apply concepts to everyday decisions'), T('Defender una postura con evidencias', 'Defend a position with evidence')], ['Life Skills', T('Proyecto personal', 'Personal project'), T('Dirigir y evaluar un proyecto comunitario', 'Lead and evaluate a community project')], [T('Electivas', 'Electives'), T('Actividad práctica', 'Hands-on activity'), T('Proyecto autónomo y defensa oral', 'Independent project and oral defense')]], [0.26, 0.37, 0.37]), k.sp(4),
          k.P(T('LIFE SKILLS, CHARACTER & LEADERSHIP', 'LIFE SKILLS, CHARACTER & LEADERSHIP'), 'eyebrow'),
          k.P(T('Todos los estudiantes cursan Life Skills, Character & Leadership (0,25 créditos por año) en el arquetipo de <b>Daniel</b>: identidad, finanzas, empleabilidad y proyecto de vida. Es una fortaleza diferencial en una solicitud universitaria y en la vida adulta.', 'Every student takes Life Skills, Character & Leadership (0.25 credits per year) in the archetype of <b>Daniel</b>: identity, finances, employability and life plan. It is a differentiating strength in a college application and in adult life.')), k.sp(2),
          k.P(T('ELECTIVAS', 'ELECTIVES'), 'eyebrow'),
          k.P(T('Un curso de 1 crédito tiene 12 unidades; uno de 0,5, seis. Ejemplos: <b>Bible 9–12</b>, <b>English III y IV</b>, <b>Fundamentals of AI, AI in the World y Applications of AI</b> (0,5 c/u), <b>Entrepreneurship / Digital Information Technology</b>, <b>Fine and Performing Arts</b>, <b>Speech</b> y <b>Spanish</b>. La selección se acuerda con Coordinación.', 'A 1-credit course has 12 units; a 0.5-credit course, six. Examples: <b>Bible 9–12</b>, <b>English III and IV</b>, <b>Fundamentals of AI, AI in the World and Applications of AI</b> (0.5 each), <b>Entrepreneurship / Digital Information Technology</b>, <b>Fine and Performing Arts</b>, <b>Speech</b> and <b>Spanish</b>. Selection is agreed with Coordination.')), PageBreak()]
    # costes y empezar
    s += k.opener(T('Costes y cómo empezar', 'Costs and how to start'), T('Importes confirmados por país', 'Confirmed amounts by country'), T('Dual Diploma no se ofrece en Estados Unidos. Importes del curso 2026–2027 publicados en chanakacademy.org/tarifas.', 'Dual Diploma is not offered in the United States. 2026–2027 amounts published at chanakacademy.org/en/tuition.'))
    s += [k.table([T('País', 'Country'), T('Mensualidad (10 al año)', 'Monthly fee (10 per year)'), T('Matrícula', 'Enrollment'), T('Diagnóstico y auditoría de créditos', 'Diagnostic and credit audit')], [
            [T('España', 'Spain'), T('110 € · 129 € · 148 € · 167 €/mes según itinerario (4, 3, 2 años o intensivo)', '€110 · €129 · €148 · €167/month depending on track (4, 3, 2 years or intensive)'), '210 €', '35 €'],
            [T('México', 'Mexico'), T('desde $3,400 MXN/mes ($4,100 · $5,800 · $6,500 según itinerario)', 'from $3,400 MXN/month ($4,100 · $5,800 · $6,500 depending on track)'), '$4,300 MXN', '$850 MXN'],
            [T('Panamá e internacional', 'Panama and international'), T('desde US$140/mes', 'from US$140/month'), 'US$250', 'US$50'],
            ['Colombia', T('desde COP 490.725/mes', 'from COP 490,725/month'), 'COP 876.295', 'COP 175.259']], [0.2, 0.42, 0.16, 0.22]),
          k.P(T('Colombia: equivalentes referenciales con TRM de COP 3.505,18 por US$1 (16/12/2026); Admisiones confirma la cotización antes del pago. Recibes el importe exacto por escrito antes de pagar.', 'Colombia: reference equivalents at COP 3,505.18 per US$1 (16 Dec 2026); Admissions confirms the quote before payment. You receive the exact amount in writing before paying.'), 'small'), k.sp(3),
          k.grid([(T('Opción 1 · Matrícula + diagnóstico + auditoría', 'Option 1 · Enrollment + diagnostic + audit'), T('La vía habitual: te matriculas y recibes el Plan de Estudio con créditos reconocidos y pendientes.', 'The usual path: you enroll and receive the Study Plan with recognized and pending credits.'), BLUE),
                  (T('Opción 2 · Solo diagnóstico + auditoría', 'Option 2 · Diagnostic + audit only'), T('Para decidir con datos antes de matricularte. Es un servicio independiente; te confirmamos por escrito su alcance y si se descuenta de la matrícula.', 'To decide with data before you enroll. It is a standalone service; we confirm its scope in writing and whether it is deducted from enrollment.'), GOLD)]), k.sp(1),
          PageBreak()] + k.opener(T('Cómo empezar', 'How to start'), T('De la orientación al plan de estudio', 'From orientation to your study plan')) + [
          k.steps([(T('Orientación gratuita', 'Free orientation'), T('Eliges país y curso actual; te explicamos qué podría reconocerse, cuánto tiempo requiere y cuánto cuesta.', 'You choose country and current grade; we explain what could be recognized, the time required and the cost.')),
                   (T('Diagnóstico y expediente', 'Diagnostic and record'), T('Evaluación inicial de inglés y revisión de calificaciones del colegio de origen.', 'Initial English assessment and review of home school grades.')),
                   (T('Plan de Estudio', 'Study Plan'), T('Créditos reconocidos, pendientes, itinerario y calendario, por escrito.', 'Recognized and pending credits, track and schedule, in writing.')),
                   (T('Matrícula e inicio', 'Enrollment and start'), T('Formalización en el SIS, mentor asignado y acceso al LMS.', 'Formalization in the SIS, assigned mentor and LMS access.'))]), k.sp(3),
          k.cta(T('Solicita orientación gratuita · chanakacademy.org/dual-diploma', 'Request free orientation · chanakacademy.org/dual-diploma/en/'), False), k.sp(4),
          qrrow(k, [(SITE + T('/dual-diploma/', '/dual-diploma/en/'), T('Programa', 'Program')), (SITE + T('/tarifas/', '/en/tuition/'), T('Tarifas', 'Tuition'))]), k.sp(2),
          k.P('dualdiploma@chanakacademy.org', 'small'), k.sp(6), trust(k, lang)]
    return k, s

def side(k, left, right):
    from reportlab.platypus import Table, TableStyle
    cw = k.W / 2 - 3 * mm
    # las tablas ya fijan su ancho completo; las reducimos
    for t, frac in ((left, 0.5), (right, 0.5)):
        t._argW = [w * 0.47 for w in t._argW]
    tb = Table([[left, right]], colWidths=[k.W / 2, k.W / 2])
    tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (0, 0), 4 * mm), ('RIGHTPADDING', (1, 0), (1, 0), 0)]))
    return tb

def main(which='all'):
    OUT.mkdir(parents=True, exist_ok=True)
    if which in ('us', 'all'):
        for lang in ('en', 'es'):
            for size, sfx in (('Letter', ''), ('A4', '-a4')):
                for pm in (False, True):
                    k, st = us_guide(lang, size, pm)
                    name = 'chanak-microschools-united-states' + ('-es' if lang == 'es' else '') + sfx + ('-print' if pm else '') + '.pdf'
                    k.build(OUT / name, st, 'Chanak · Founder’s Guide USA'); print('·', name)
    for lang in ('es', 'en'):
        for pm in (False, True):
            if which in ('off', 'all'):
                k, st = off_campus(lang, pm); n = 'chanak-dossier-off-campus-%s%s.pdf' % (lang, '-print' if pm else ''); k.build(OUT / n, st, 'Chanak · Off-Campus'); print('·', n)
            if which in ('dual', 'all'):
                k, st = dual(lang, pm); n = 'chanak-dossier-dual-diploma-%s%s.pdf' % (lang, '-print' if pm else ''); k.build(OUT / n, st, 'Chanak · Dual Diploma'); print('·', n)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'all')
