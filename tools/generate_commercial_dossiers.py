"""Dossiers comerciales 2026-2027 (Off-Campus y Dual Diploma, ES/EN). Sin precios por país: remiten a /tarifas/.
Uso: python3 tools/generate_commercial_dossiers.py  ->  assets/dossiers/chanak-dossier-{off-campus,dual-diploma}-{es,en}.pdf"""
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/dossiers'
FD = '/System/Library/Fonts/Supplemental/'
pdfmetrics.registerFont(TTFont('Sans', FD + 'Arial.ttf'))
pdfmetrics.registerFont(TTFont('SansB', FD + 'Arial Bold.ttf'))
pdfmetrics.registerFont(TTFont('SansI', FD + 'Arial Italic.ttf'))
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='SansB', italic='SansI', boldItalic='SansB')
H = colors.HexColor
NAVY, BLUE, TEAL, GOLD, CORAL, CREAM, INK, MUTED = H('#0c2d48'), H('#0F4C81'), H('#0C6E70'), H('#cb963a'), H('#E4572E'), H('#FFF8EC'), H('#22384a'), H('#5b6b79')
W = 174 * mm

def st(name, **kw):
    base = dict(fontName='Sans', fontSize=9.6, leading=13.6, textColor=INK, spaceAfter=5)
    base.update(kw); return ParagraphStyle(name, **base)
S = {
 'body': st('body'), 'small': st('small', fontSize=8, leading=11, textColor=MUTED),
 'h1': st('h1', fontName='SansB', fontSize=24, leading=28, textColor=colors.white, spaceAfter=6),
 'sub': st('sub', fontSize=11.5, leading=16, textColor=H('#e6f0f6')),
 'h2': st('h2', fontName='SansB', fontSize=14.5, leading=18, textColor=NAVY, spaceBefore=10, spaceAfter=3),
 'eyebrow': st('eyebrow', fontName='SansB', fontSize=8, leading=10, textColor=TEAL, spaceBefore=8, spaceAfter=0),
 'ct': st('ct', fontName='SansB', fontSize=10.5, leading=13, textColor=NAVY, spaceAfter=3),
 'cb': st('cb', fontSize=8.8, leading=12, spaceAfter=0),
 'stat': st('stat', fontName='SansB', fontSize=13.5, leading=17, textColor=BLUE, alignment=1, spaceAfter=0),
 'statl': st('statl', fontSize=7.6, leading=10, textColor=MUTED, alignment=1, spaceAfter=0),
 'th': st('th', fontName='SansB', fontSize=8.6, leading=11, textColor=colors.white, spaceAfter=0),
 'td': st('td', fontSize=8.6, leading=11.5, spaceAfter=0),
 'cta': st('cta', fontName='SansB', fontSize=12, leading=16, textColor=colors.white, alignment=1, spaceAfter=0),
}
P = lambda t, s='body': Paragraph(t, S[s])

def card(title, text, color=TEAL, w=None):
    t = Table([[P(title, 'ct')], [P(text, 'cb')]], colWidths=[w or W])
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), H('#f6fafb')), ('LINEBEFORE', (0,0), (0,-1), 3, color),
        ('LEFTPADDING', (0,0), (-1,-1), 9), ('RIGHTPADDING', (0,0), (-1,-1), 8), ('TOPPADDING', (0,0), (0,0), 7), ('BOTTOMPADDING', (0,-1), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (0,0), 1)]))
    return t

def grid(cards, cols=2, gap=4*mm):
    cw = (W - gap * (cols - 1)) / cols
    rows, row = [], []
    for c in cards:
        row.append(card(c[0], c[1], c[2] if len(c) > 2 else TEAL, cw))
        if len(row) == cols: rows.append(row); row = []
    if row: row += [''] * (cols - len(row)); rows.append(row)
    t = Table(rows, colWidths=[cw] * cols, hAlign='LEFT')
    t.setStyle(TableStyle([('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), gap), ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), gap), ('VALIGN', (0,0), (-1,-1), 'TOP')]))
    return t

def stats(items):
    cw = W / len(items)
    t = Table([[P(a, 'stat') for a, b in items], [P(b, 'statl') for a, b in items]], colWidths=[cw] * len(items))
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), H('#eef5f8')), ('TOPPADDING', (0,0), (-1,0), 9), ('BOTTOMPADDING', (0,-1), (-1,-1), 9),
        ('LINEAFTER', (0,0), (-2,-1), 0.6, colors.white)]))
    return t

def table(head, rows, widths, frac=1.0):
    data = [[P(h, 'th') for h in head]] + [[P(c, 'td') for c in r] for r in rows]
    t = Table(data, colWidths=[w * W * frac for w in widths], repeatRows=1)
    sty = [('BACKGROUND', (0,0), (-1,0), NAVY), ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, H('#f3f8fa')]),
           ('LINEBELOW', (0,0), (-1,-1), 0.3, H('#d5e1e8')), ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5), ('VALIGN', (0,0), (-1,-1), 'TOP')]
    t.setStyle(TableStyle(sty)); return t

def side(left, right):
    t = Table([[left, right]], colWidths=[W*0.5, W*0.5])
    t.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (0,0), 4*mm), ('RIGHTPADDING', (1,0), (1,0), 0)]))
    return t

def callout(text, color=GOLD):
    t = Table([[P(text, 'cb')]], colWidths=[W])
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), CREAM), ('BOX', (0,0), (-1,-1), 0.8, color), ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 10), ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8)]))
    return t

def cta(text, bg=TEAL):
    t = Table([[P(text, 'cta')]], colWidths=[W])
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), bg), ('TOPPADDING', (0,0), (-1,-1), 11), ('BOTTOMPADDING', (0,0), (-1,-1), 11)]))
    return t

def cover(title, sub, tag, stat_items):
    logo = Image(str(ROOT / 'assets/chanak-logo.png'), width=20*mm, height=20*mm)
    head = Table([[logo, P(tag, 'sub')]], colWidths=[26*mm, W - 26*mm])
    head.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'MIDDLE'), ('LEFTPADDING', (0,0), (-1,-1), 0)]))
    band = Table([[head], [P(title, 'h1')], [P(sub, 'sub')]], colWidths=[W])
    band.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), NAVY), ('LEFTPADDING', (0,0), (-1,-1), 14), ('RIGHTPADDING', (0,0), (-1,-1), 14), ('TOPPADDING', (0,0), (0,0), 12), ('BOTTOMPADDING', (0,-1), (-1,-1), 16), ('TOPPADDING', (0,1), (0,1), 14)]))
    return [band, Spacer(1, 4*mm), stats(stat_items)]

def build(name, story, foot):
    def deco(c, d):
        c.saveState(); c.setStrokeColor(TEAL); c.setLineWidth(0.8); c.line(18*mm, 16*mm, 192*mm, 16*mm)
        c.setFont('Sans', 7.5); c.setFillColor(MUTED); c.drawString(18*mm, 11.5*mm, foot); c.drawRightString(192*mm, 11.5*mm, str(d.page)); c.restoreState()
    doc = BaseDocTemplate(str(OUT / name), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=15*mm, bottomMargin=21*mm,
                          title='Chanak - ' + name[:-4], author='Chanak International Academy')
    doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(18*mm, 21*mm, W, A4[1] - 36*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=deco)])
    doc.build(story)

DOMS = {
 'es': [('Fe y Fundamento', 'Identidad en Cristo, cosmovisión bíblica'), ('Excelencia Personal', 'Hábitos, disciplina, trabajo bien hecho'), ('Relaciones y Comunidad', 'Comunicación, servicio, convivencia'),
        ('Pilar de la Familia', 'Honra, hogar, vocación familiar'), ('Mayordomía y Tecnología', 'Finanzas, tiempo, uso sabio de la tecnología'), ('Influencia en los Ámbitos', 'Familia, educación, economía, gobierno, medios, artes, ciencia'), ('Misión y Legado', 'Propósito, vocación y proyecto de vida')],
 'en': [('Faith & Foundation', 'Identity in Christ, biblical worldview'), ('Personal Excellence', 'Habits, discipline, work done well'), ('Relationships & Community', 'Communication, service, living together'),
        ('Family Pillar', 'Honor, home, family calling'), ('Stewardship & Technology', 'Finances, time, wise use of technology'), ('Influence in the Spheres', 'Family, education, economy, government, media, arts, science'), ('Mission & Legacy', 'Purpose, calling and life plan')],
}
DCOL = [H('#0EA5E9'), H('#F59E0B'), H('#EC4899'), H('#10B981'), H('#8B5CF6'), H('#06B6D4'), H('#F97316')]
def domains(lang):
    cells = [P(f'<font color="#{c.hexval()[2:]}"><b>■</b></font> <b>{a}</b><br/><font size="8" color="#5b6b79">{b}</font>', 'cb') for (a, b), c in zip(DOMS[lang], DCOL)]
    cells.append('')
    rows = [cells[i:i+4] for i in range(0, 8, 4)]
    t = Table(rows, colWidths=[W/4]*4); t.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 5), ('LEFTPADDING', (0,0), (-1,-1), 3), ('RIGHTPADDING', (0,0), (-1,-1), 5)]))
    return t

def trust(lang):
    es = ('<b>Credenciales y transparencia.</b> Chanak International Academy está acreditada K–12 por las Commissions on Elementary and Secondary Schools de Middle States (MSA-CESS), periodo 6-nov-2026 a 1-ene-2034; está registrada como escuela privada en Florida (FLDOE #134620) y es una entidad sin fines de lucro 501(c)(3). Es miembro de Dallas Baptist University Global Community (membresía institucional: no garantiza admisión, becas ni créditos universitarios). '
          'La acreditación no sustituye autorizaciones locales ni garantiza convalidaciones u homologaciones en ningún sistema educativo; la aceptación de créditos depende de cada institución receptora.')
    en = ('<b>Credentials and transparency.</b> Chanak International Academy is accredited K–12 by the Commissions on Elementary and Secondary Schools of Middle States (MSA-CESS), term 6 Nov 2026 to 1 Jan 2034; it is registered as a private school in Florida (FLDOE #134620) and is a 501(c)(3) nonprofit. It is a member of Dallas Baptist University Global Community (institutional membership: it does not guarantee admission, scholarships or college credit). '
          'Accreditation does not replace local authorizations nor guarantee recognition or equivalency in any education system; credit acceptance depends on each receiving institution.')
    return callout(es if lang == 'es' else en, TEAL)

# ───────────────────────── OFF-CAMPUS ─────────────────────────
def offcampus(lang):
    es = lang == 'es'
    T = (lambda a, b: a if es else b)
    s = cover(T('Off-Campus K–12: una escuela cristiana estadounidense, desde tu casa', 'Off-Campus K–12: an American Christian school, from your home'),
              T('Un solo recorrido, de Kindergarten a 12.º: plan individual, mentoría, plataforma propia, carácter y liderazgo, y expediente oficial emitido por Chanak.',
                'One journey from Kindergarten to 12th grade: an individual plan, mentoring, our own platform, character and leadership, and an official record issued by Chanak.'),
              T('DOSSIER 2026–2027 · PROGRAMA OFF-CAMPUS', '2026–2027 DOSSIER · OFF-CAMPUS PROGRAM'),
              [('K–12', T('Kindergarten a 12.º', 'Kindergarten to 12th')), ('MSA-CESS', T('Acreditación K–12', 'K–12 accreditation')), ('FLDOE #134620', T('Escuela privada en Florida', 'Florida private school')), ('80 %', T('Dominio para avanzar', 'Mastery to advance')), ('60/20/20', T('Core · Local · Carácter', 'Core · Local · Character'))])
    s += [P(T('Por qué Chanak', 'Why Chanak'), 'eyebrow'), P(T('No compras solo libros: matriculas a tu hijo en una escuela', 'You are not just buying books: you enroll your child in a school'), 'h2'),
          P(T('Muchas familias combinan un currículo, una plataforma y un tutor por separado. En Chanak todo está conectado y supervisado: sabes qué estudia tu hijo, cómo avanza y qué documento oficial recibirá al final.',
              'Many families piece together a curriculum, a platform and a tutor. At Chanak everything is connected and supervised: you know what your child studies, how they progress and which official record they will receive.')),
          grid([(T('Plan individual (PEI)', 'Individual plan (PEI)'), T('Diagnóstico académico y Plan Educativo Individualizado: nivel real, metas, ritmo y vía curricular. Sin repetir lo que ya domina ni saltar lo que le falta.', 'Academic diagnostic and Individualized Education Plan: real level, goals, pace and curriculum path. No repeating what is mastered, no skipping gaps.'), BLUE),
                (T('Mentor asignado', 'Assigned mentor'), T('Una persona que conoce a tu hijo: revisa evidencias, ajusta el plan y te avisa a tiempo si necesita refuerzo.', 'A person who knows your child: reviews evidence, adjusts the plan and alerts you early if reinforcement is needed.'), TEAL),
                (T('Portal para familia, estudiante y mentor', 'Family, student and mentor portal'), T('Un solo acceso al SIS: avance por bloque, alertas, calendario, circulares, documentos y una guía familiar que explica todo por áreas.', 'One SIS login: progress by block, alerts, calendar, newsletters, documents and a family guide explaining everything by area.'), GOLD),
                (T('Expediente oficial', 'Official record'), T('Boletines, transcript y, en High School, diploma emitidos por Chanak al cumplir los requisitos.', 'Report cards, transcript and, in High School, a diploma issued by Chanak once requirements are met.'), CORAL)]),
          P(T('El modelo educativo 60/20/20', 'The 60/20/20 education model'), 'eyebrow'), P(T('Tres bloques que forman a la persona completa', 'Three blocks that form the whole person'), 'h2'),
          table([T('Bloque', 'Block'), T('Qué trabaja', 'What it covers'), T('Peso', 'Weight')], [
              [T('<b>A · Core USA</b>', '<b>A · Core USA</b>'), T('Matemáticas, English Language Arts, ciencias, estudios sociales, Biblia y electivas, con estándares de Florida y cosmovisión bíblica. Vía a elegir: <b>Chanak Flex</b> (nuestra plataforma, en línea o impresa), o cuadernillos de otras editoriales aprobadas.', 'Math, English Language Arts, science, social studies, Bible and electives, with Florida standards and a biblical worldview. Path to choose: <b>Chanak Flex</b> (our platform, online or printed), or workbooks from other approved publishers.'), '60 %'],
              [T('<b>B · Extensión Local</b>', '<b>B · Local Extension</b>'), T('Un proyecto al mes que conecta lo que aprende con la historia, la cultura y la sociedad de su país, mirando los siete ámbitos de influencia.', 'A monthly project connecting what they learn with their country’s history, culture and society, through the seven spheres of influence.'), '20 %'],
              [T('<b>C · Life Skills, Character & Leadership</b>', '<b>C · Life Skills, Character & Leadership</b>'), T('Un rasgo de carácter cada semana con devocional familiar, proyectos por trimestre, finanzas, empleabilidad y propósito de vida.', 'A character trait each week with a family devotional, quarterly projects, finances, employability and life purpose.'), '20 %']], [0.24, 0.64, 0.12]),
          PageBreak()]
    s += [P('CHANAK FLEX', 'eyebrow'), P(T('Nuestra plataforma: aprender hasta dominar, en pantalla o en papel', 'Our platform: learn until mastered, on screen or on paper'), 'h2'),
          P(T('Chanak Flex es el currículo propio de Chanak, de Kindergarten a 12.º: unidades con lección, práctica y evaluación, alineadas a los estándares de Florida (B.E.S.T. para Matemáticas y ELA; NGSSS y CPALMS para el resto) y a una cosmovisión bíblica (versión KJV en inglés). Cada curso se divide en unidades de 12 (6 en los de medio crédito).',
              'Chanak Flex is Chanak’s own curriculum, Kindergarten to 12th grade: units with lesson, practice and assessment, aligned to Florida standards (B.E.S.T. for Math and ELA; NGSSS and CPALMS for the rest) and a biblical worldview (KJV in English). Each course has 12 units (6 for half-credit courses).')),
          table([T('Paso de cada unidad', 'Each unit’s step'), T('Qué ocurre', 'What happens')], [
              [T('Lectura y práctica guiada', 'Reading and guided practice'), T('Concepto, vocabulario y ejemplos; tres prácticas con corrección inmediata y explicación.', 'Concept, vocabulary and examples; three practices with immediate feedback and explanations.')],
              [T('Self-Test', 'Self-Test'), T('Autoevaluación: con 90 % o más se abre el examen de la unidad.', 'Self-assessment: 90 % or more opens the unit test.')],
              [T('Unit Test', 'Unit Test'), T('Examen supervisado por un adulto (con PIN) y calificado por el sistema. <b>80 % o más = unidad dominada</b> y se abre la siguiente.', 'Exam supervised by an adult (with PIN) and graded by the system. <b>80 % or more = unit mastered</b> and the next one opens.')],
              [T('Re-enseñanza', 'Re-teach'), T('Si no se llega al 80 %, se repasan solo los objetivos débiles y se repite el examen. Sin presión de “reprobar”: se trata de dominar.', 'If under 80 %, only the weak objectives are reviewed and the exam is repeated. No pressure of “failing”: the goal is mastery.')]], [0.28, 0.72]),
          Spacer(1, 3*mm),
          grid([(T('En línea o impreso', 'Online or printed'), T('Cada unidad (o el curso completo) se descarga en A4 desde el perfil de la familia y se trabaja con lápiz y papel. La <b>clave de respuestas se descarga aparte</b>, para que el estudiante se autocorrija, como en un cuadernillo tradicional.', 'Each unit (or the full course) downloads in A4 from the family profile and is done with pencil and paper. The <b>answer key downloads separately</b>, so students can self-check, as with a traditional workbook.'), BLUE),
                (T('Sin envíos ni aduanas', 'No shipping or customs'), T('Todo se descarga al instante: ideal para familias que viajan, viven en el extranjero o prefieren alternar pantalla y papel.', 'Everything downloads instantly: ideal for families who travel, live abroad or prefer alternating screen and paper.'), TEAL)]),
          callout(T('<b>¿Prefieres otra editorial?</b> Puedes usar A.C.E., LIFEPAC o Christian Light bajo el mismo PEI: la familia adquiere esos materiales por separado y <b>Chanak certifica</b> el avance (seguimiento, evaluación y expediente). Los costes de esas editoriales están en la web, en la sección de modalidades curriculares.',
                    '<b>Prefer another publisher?</b> You may use A.C.E., LIFEPAC or Christian Light under the same PEI: families acquire those materials separately and <b>Chanak certifies</b> progress (tracking, assessment and record). Those publishers’ costs are on our website, in the curriculum options section.')),
          P(T('SCOPE & SEQUENCE', 'SCOPE & SEQUENCE'), 'eyebrow'), P(T('Una secuencia clara por grado y por materia', 'A clear sequence by grade and subject'), 'h2'),
          P(T('Chanak organiza su Scope & Sequence K–12: qué se enseña en cada grado y materia, en qué orden y con qué créditos en High School (24 créditos de secundaria para el diploma estándar de Florida). El PEI parte de esa secuencia y la ajusta al nivel real del estudiante: puede cursar una materia por debajo o por encima de su grado (nivelación) sin perder el recorrido.',
              'Chanak organizes its K–12 Scope & Sequence: what is taught in each grade and subject, in what order and with how many credits in High School (24 secondary credits for the Florida standard diploma). The PEI starts from that sequence and adjusts it to the student’s real level: they can take a subject below or above their grade (leveling) without losing the path.')),
          PageBreak()]
    s += [P(T('BLOQUES B Y C', 'BLOCKS B AND C'), 'eyebrow'), P(T('Lo que nos distingue: carácter, liderazgo e identidad', 'What sets us apart: character, leadership and identity'), 'h2'),
          P(T('Formamos jóvenes en el arquetipo de <b>Daniel</b>: fieles a Dios, excelentes en lo que hacen e influyentes de forma positiva en su familia, su comunidad y su nación. Es el 40 % de la nota y de la vida escolar, no un “extra”.',
              'We form young people in the archetype of <b>Daniel</b>: faithful to God, excellent in what they do and a positive influence on their family, community and nation. It is 40 % of the grade and of school life, not an “extra”.')),
          grid([(T('Bloque B · Extensión Local (20 %)', 'Block B · Local Extension (20 %)'), T('Cada mes, un tema de su país (historia, cultura, sociedad), lecciones semanales y un proyecto mensual con rúbrica. El estudiante elige uno de los siete ámbitos de influencia, lo estudia en su país y propone una acción concreta para servir en él. Los encuentros locales los organizan las familias de cada zona.', 'Each month, a topic about their country (history, culture, society), weekly lessons and a monthly project with a rubric. The student chooses one of seven spheres of influence, studies it in their country and proposes a concrete action to serve there. Local meetups are organized by families in each area.'), TEAL),
                (T('Bloque C · Life Skills (20 %)', 'Block C · Life Skills (20 %)'), T('Cada semana, un rasgo de carácter con apertura, devocional familiar de cinco días y cápsulas. Un proyecto por trimestre evaluado con rúbrica por un mentor. Incluye finanzas, empleabilidad, oratoria y orientación vocacional.', 'Each week, a character trait with opening, a five-day family devotional and capsules. One project per quarter assessed by a mentor with a rubric. Includes finances, employability, public speaking and vocational guidance.'), GOLD)]),
          P(T('<b>Los siete dominios de formación</b>', '<b>The seven formation domains</b>'), 'body'), domains(lang), Spacer(1, 2*mm),
          grid([(T('ChanakCoins: reconocer el esfuerzo y el carácter', 'ChanakCoins: recognizing effort and character'), T('Un sistema de reconocimiento que no afecta a las notas. Se ganan por unidades dominadas, evidencias, proyectos y rasgos de carácter; la familia ve la caja de ingresos y gastos con fechas y aprueba los canjes (por ejemplo, una tarde de película).', 'A recognition system that does not affect grades. Coins are earned for mastered units, evidence, projects and character traits; the family sees the income and expenses ledger with dates and approves redemptions (for example, a movie afternoon).'), CORAL),
                (T('La familia, protagonista', 'Family at the center'), T('Cada semana, devocional en familia; cada mes, el pasaje y la circular; el día del cumpleaños, una felicitación en el perfil del estudiante y aviso al mentor.', 'Each week, a family devotional; each month, the passage and newsletter; on a birthday, a greeting in the student’s profile and an alert to the mentor.'), BLUE)]),
          P(T('CÓMO EMPEZAR', 'HOW TO START'), 'eyebrow'), P(T('De la orientación al primer día de clases', 'From orientation to the first day of class'), 'h2'),
          table([T('Paso', 'Step'), T('Qué hacemos', 'What we do')], [
              ['1 · ' + T('Orientación', 'Orientation'), T('Conocemos país, edad y situación del estudiante y te orientamos sin compromiso.', 'We learn the student’s country, age and situation and guide you with no obligation.')],
              ['2 · ' + T('Diagnóstico', 'Diagnostic'), T('Diagnóstico académico inicial, incluido en la matrícula anual, para ver el dominio real en cada materia troncal.', 'Initial academic diagnostic, included in the annual enrollment fee, to see real mastery in each core subject.')],
              ['3 · PEI', T('Entregamos la ruta, la vía curricular elegida, los servicios y la inversión, antes de pagar.', 'We deliver the path, the chosen curriculum route, services and investment, before you pay.')],
              ['4 · ' + T('Matrícula', 'Enrollment'), T('Formalización en el SIS, mentor asignado e inicio de clases. Las clases virtuales siguen el calendario escolar.', 'Formalization in the SIS, assigned mentor and start of classes. Virtual classes follow the school calendar.')]], [0.2, 0.8]),
          PageBreak()]
    s += [P(T('PLANES', 'PLANS'), 'eyebrow'), P(T('Elige cuánto quieres liderar tú y cuánto Chanak', 'Choose how much you lead and how much Chanak leads'), 'h2'),
          table([T('', ''), T('Homeschool Guiado', 'Guided Homeschool'), 'Full Enrollment'], [
              [T('<b>Para quién</b>', '<b>Best for</b>'), T('Familias que quieren dirigir el día a día con un plan y una guía.', 'Families who want to lead daily learning with a plan and guidance.'), T('Familias que quieren que Chanak sea su colegio a tiempo completo.', 'Families who want Chanak as their full-time school.')],
              [T('<b>Incluye</b>', '<b>Includes</b>'), T('Diagnóstico y PEI, mentoría familiar mensual, plataforma, seguimiento e informes.', 'Diagnostic and PEI, monthly family mentoring, platform, tracking and reports.'), T('Todo lo anterior más tres clases en vivo de inglés (ELA) por semana, mentoría individual semanal, Life Skills en vivo, evaluación, boletines, expediente y diploma al cumplir requisitos.', 'Everything in Guided Homeschool plus three live English (ELA) classes per week, weekly one-to-one mentoring, live Life Skills, assessment, report cards, record and diploma when requirements are met.')],
              [T('<b>Desde</b>', '<b>From</b>'), T('US$80/mes (70 €/mes en España) · solo fuera de EE. UU.', 'US$80/month (€70/month in Spain) · outside the U.S. only'), T('US$275/mes (K–5) · 320 (6–8) · 365 (9–12)', 'US$275/month (K–5) · 320 (6–8) · 365 (9–12)')]], [0.16, 0.38, 0.46]),
          P(T('Tarifas por país, matrícula anual (incluye diagnóstico, PEI e inducción) y formas de pago: <b>chanakacademy.org/tarifas</b>. Con Chanak Flex no necesitas comprar libros; si eliges otra editorial, esos materiales se adquieren aparte.', 'Rates by country, annual enrollment (includes the diagnostic, PEI and onboarding) and payment options: <b>chanakacademy.org/tarifas</b>. With Chanak Flex you do not need to buy books; if you choose another publisher, those materials are purchased separately.'), 'small'),
          Spacer(1, 3*mm), trust(lang), Spacer(1, 5*mm),
          cta(T('Solicita orientación gratuita · chanakacademy.org/off-campus', 'Request a free orientation · chanakacademy.org/off-campus')), Spacer(1, 2*mm),
          P(T('offcampus@chanakacademy.org · Servicio bilingüe español–inglés', 'offcampus@chanakacademy.org · Bilingual Spanish–English service'), 'small')]
    return s

# ───────────────────────── DUAL DIPLOMA ─────────────────────────
def dual(lang):
    es = lang == 'es'
    T = (lambda a, b: a if es else b)
    s = cover(T('Dual Diploma: el High School Diploma estadounidense, sin cambiar de colegio', 'Dual Diploma: the U.S. High School Diploma, without changing schools'),
              T('Tu hijo sigue en su colegio, instituto o ciclo de FP y suma una ruta americana con mentoría semanal. Chanak revisa su expediente y completa solo lo que falta.',
                'Your child stays in their school and adds an American pathway with weekly mentoring. Chanak reviews their record and completes only what is missing.'),
              T('DOSSIER 2026–2027 · PROGRAMA DUAL DIPLOMA', '2026–2027 DOSSIER · DUAL DIPLOMA PROGRAM'),
              [(T('hasta 18', 'up to 18'), T('créditos reconocibles', 'credits recognizable')), ('24', T('créditos de secundaria', 'secondary credits')), ('3–5 h', T('por semana', 'per week')), ('Standard · Honors', T('itinerarios', 'tracks')), ('100 %', T('en línea (LMS/SIS)', 'online (LMS/SIS)'))])
    s += [P(T('NO EMPIEZA DE CERO', 'NOT STARTING FROM ZERO'), 'eyebrow'), P(T('Una ruta americana construida sobre lo que ya estudia', 'An American pathway built on what they already study'), 'h2'),
          grid([(T('1 · Continúa en su centro', '1 · Stays at their school'), T('Mantiene su colegio, instituto o ciclo de FP y su calendario habitual. Sirve para 7.º–8.º, ESO, Bachillerato, FP y 9.º–12.º de otros sistemas.', 'Keeps their school, institute or vocational track and usual calendar. Works for grades 7–8, ESO, Bachillerato, vocational tracks and grades 9–12 of other systems.'), BLUE),
                (T('2 · Revisión individual', '2 · Individual review'), T('Coordinación Académica analiza asignaturas, calificaciones y evidencias, y construye el Plan de Estudio. <b>No prometemos convalidaciones automáticas.</b>', 'Academic Coordination analyzes subjects, grades and evidence, and builds the Study Plan. <b>We do not promise automatic recognition.</b>'), TEAL),
                (T('3 · Completa el Core USA', '3 · Completes the U.S. Core'), T('Cursa con Chanak los créditos estadounidenses pendientes, con seguimiento en el SIS y el LMS.', 'Takes the pending U.S. credits with Chanak, tracked in the SIS and LMS.'), GOLD)], cols=3),
          P(T('EL PLAN DE 24 CRÉDITOS', 'THE 24-CREDIT PLAN'), 'eyebrow'), P(T('Hasta el 75 % puede venir de tu colegio actual', 'Up to 75 % can come from your current school'), 'h2'),
          side(table([T('Procedencia', 'Source'), T('Créditos', 'Credits')], [[T('Colegio local acreditado', 'Accredited local school'), T('hasta 18 (75 %)', 'up to 18 (75 %)')], [T('Cursos de Chanak', 'Chanak courses'), T('mínimo 6', 'minimum 6')], [T('<b>Total de secundaria</b>', '<b>Total secondary</b>'), '<b>24</b>']], [0.62, 0.38], 0.47),
               table([T('Los 6 créditos de Chanak', 'The 6 Chanak credits'), T('Créd.', 'Cr.')], [['English I', '1'], ['English II', '1'], ['U.S. History', '1'], ['U.S. Government', '0,5' if es else '0.5'], ['Economics', '0,5' if es else '0.5'], ['Life Skills, Character & Leadership', '1'], [T('Electiva libre', 'Free elective'), '1']], [0.78, 0.22], 0.47)),
          Spacer(1, 2*mm),
          P(T('Coordinación revisa calificaciones y contenidos de inglés, matemáticas, ciencias, estudios sociales, artes y electivas. World Geography y HOPE (salud y educación física) se evalúan por transferencia. Solo cuentan los créditos validados con el expediente del colegio de origen; si se reconocen menos de 18, el plan cubre la diferencia.',
              'Coordination reviews grades and content in English, math, science, social studies, arts and electives. World Geography and HOPE (health and physical education) are evaluated by transfer. Only credits validated with the home school record count; if fewer than 18 are recognized, the plan covers the difference.'), 'small'),
          ]
    s += [P(T('TU CALENDARIO', 'YOUR SCHEDULE'), 'eyebrow'), P(T('Plan común por año', 'Common plan by year'), 'h2'),
          table([T('Año', 'Year'), T('Asignaturas', 'Courses'), T('Créditos', 'Credits')], [
              [T('1.º año', 'Year 1'), 'English I + Life Skills', '1,25' if es else '1.25'], [T('2.º año', 'Year 2'), 'English II + Life Skills', '1,25' if es else '1.25'],
              [T('3.º año', 'Year 3'), T('U.S. History + electiva + Life Skills', 'U.S. History + elective + Life Skills'), '2,25' if es else '2.25'], [T('4.º año', 'Year 4'), 'U.S. Government + Economics + Life Skills', '1,25' if es else '1.25']], [0.18, 0.62, 0.2]),
          P(T('U.S. History está disponible desde el primer año; U.S. Government y Economics se cursan en el último año. El calendario se adapta al nivel del estudiante.', 'U.S. History is available from the first year; U.S. Government and Economics are taken in the final year. The schedule adapts to the student’s level.'), 'small'),
          P(T('ELIGE TU ITINERARIO', 'CHOOSE YOUR TRACK'), 'eyebrow'), P(T('Standard u Honors', 'Standard or Honors'), 'h2'),
          table([T('Itinerario', 'Track'), T('Créditos de secundaria', 'Secondary credits'), T('Qué aporta', 'What it adds')], [
              ['Standard', T('Plan común de 24', 'Common plan of 24'), T('Camino directo al diploma con el plan común.', 'Direct path to the diploma with the common plan.')],
              ['Honors', T('Plan común + 2 créditos adicionales', 'Common plan + 2 extra credits'), T('Profundiza con más asignaturas y nivel de exigencia mayor.', 'Goes deeper with more courses and a higher level of rigor.')],
              ['Honors · Dual Enrollment', T('Plan común + 1 crédito universitario', 'Common plan + 1 college credit'), T('Suma un crédito universitario (requiere admisión de la universidad; se registra por separado).', 'Adds one college credit (requires university admission; recorded separately).')]], [0.25, 0.35, 0.4]),
          P(T('UNA SEMANA REAL', 'A REAL WEEK'), 'eyebrow'), P(T('Compatible con su colegio y con su vida', 'Compatible with their school and their life'), 'h2'),
          grid([(T('Mañana', 'Morning'), T('Va a su colegio como siempre.', 'Attends their school as usual.'), BLUE), (T('De 3 a 5 horas por semana', '3 to 5 hours per week'), T('Cursos de Chanak en el LMS, a su ritmo, según la ruta.', 'Chanak courses in the LMS, at their pace, depending on the track.'), TEAL),
                (T('Una sesión semanal', 'One session per week'), T('Con su mentor: revisión de avances, dudas y plan de la siguiente semana.', 'With their mentor: progress review, questions and next week’s plan.'), GOLD)], cols=3),
          P(T('LIFE SKILLS, CHARACTER & LEADERSHIP', 'LIFE SKILLS, CHARACTER & LEADERSHIP'), 'eyebrow'), P(T('Más que un diploma: formación del carácter', 'More than a diploma: character formation'), 'h2'),
          P(T('Todos los alumnos cursan Life Skills, Character & Leadership (0,25 créditos por año) en el arquetipo de <b>Daniel</b>: identidad, finanzas, empleabilidad y proyecto de vida, con un rasgo de carácter cada semana y un proyecto por trimestre evaluado con rúbrica. Es una ventaja diferencial en una solicitud universitaria y en la vida adulta.',
              'Every student takes Life Skills, Character & Leadership (0.25 credits per year) in the archetype of <b>Daniel</b>: identity, finances, employability and life plan, with a character trait each week and a quarterly project assessed with a rubric. It is a differentiating strength in a college application and in adult life.')),
          domains(lang), PageBreak()]
    s += [P(T('ELECTIVAS', 'ELECTIVES'), 'eyebrow'), P(T('Para el crédito de libre elección', 'For the free-elective credit'), 'h2'),
          P(T('Un curso de 1 crédito tiene 12 unidades; uno de 0,5, seis. Ejemplos del catálogo de Chanak: <b>Bible 9–12</b> (Antiguo y Nuevo Testamento y cosmovisión cristiana), <b>English III y IV</b>, <b>Fundamentals of AI, AI in the World y Applications of AI</b> (0,5 c/u), <b>Entrepreneurship / Digital Information Technology</b>, <b>Fine and Performing Arts</b>, <b>Speech</b> (oratoria) y <b>Spanish</b> (lengua del hogar). La selección se acuerda con Coordinación.',
              'A 1-credit course has 12 units; a 0.5-credit course, six. Examples from Chanak’s catalog: <b>Bible 9–12</b> (Old and New Testament and a Christian worldview), <b>English III and IV</b>, <b>Fundamentals of AI, AI in the World and Applications of AI</b> (0.5 each), <b>Entrepreneurship / Digital Information Technology</b>, <b>Fine and Performing Arts</b>, <b>Speech</b> and <b>Spanish</b> (home language). Selection is agreed with Coordination.')),
          P(T('TU ESPACIO DE SEGUIMIENTO', 'YOUR TRACKING SPACE'), 'eyebrow'), P(T('Familia, estudiante y mentor, en un solo lugar', 'Family, student and mentor in one place'), 'h2'),
          grid([(T('SIS: tu expediente oficial', 'SIS: your official record'), T('Créditos reconocidos, Plan de Estudio, calificaciones, transcript y documentos. Chanak comunica por escrito qué créditos reconoce.', 'Recognized credits, Study Plan, grades, transcript and documents. Chanak confirms in writing which credits it recognizes.'), BLUE),
                (T('LMS: tus cursos', 'LMS: your courses'), T('Cursos en línea con evaluación, evidencias y retroalimentación. Sin libros físicos ni material PACE.', 'Online courses with assessment, evidence and feedback. No physical books or PACE material.'), TEAL),
                (T('Mentor semanal', 'Weekly mentor'), T('Una persona que conoce el expediente, el inglés y la carga real del estudiante, y ajusta el ritmo.', 'A person who knows the record, the English level and the student’s real workload, and adjusts the pace.'), GOLD),
                (T('ChanakCoins y guía familiar', 'ChanakCoins and family guide'), T('Reconocimiento al esfuerzo y al carácter, con historial visible para la familia, y una guía por áreas dentro del perfil.', 'Recognition of effort and character, with a history visible to the family, and a guide by area inside the profile.'), CORAL)]),
          P(T('CÓMO EMPEZAR', 'HOW TO START'), 'eyebrow'), P(T('Del primer contacto a la primera clase', 'From first contact to first class'), 'h2'),
          table([T('Paso', 'Step'), T('Qué hacemos', 'What we do')], [
              ['1 · ' + T('Orientación gratuita', 'Free orientation'), T('Eliges país y curso actual; te explicamos qué podría reconocerse, cuánto tiempo requiere y cuánto cuesta.', 'You choose country and current grade; we explain what could be recognized, the time required and the cost.')],
              ['2 · ' + T('Diagnóstico y expediente', 'Diagnostic and record'), T('Evaluación inicial de inglés y revisión de calificaciones del colegio de origen.', 'Initial English assessment and review of the home school grades.')],
              ['3 · ' + T('Plan de Estudio', 'Study Plan'), T('Créditos reconocidos, créditos pendientes, itinerario y calendario, por escrito.', 'Recognized credits, pending credits, track and schedule, in writing.')],
              ['4 · ' + T('Matrícula e inicio', 'Enrollment and start'), T('Formalización en el SIS, mentor asignado y acceso al LMS.', 'Formalization in the SIS, assigned mentor and LMS access.')]], [0.24, 0.76]),
          P(T('Tarifas por país (diagnóstico, matrícula y mensualidad): <b>chanakacademy.org/tarifas</b>.', 'Rates by country (diagnostic, enrollment and monthly fee): <b>chanakacademy.org/tarifas</b>.'), 'small'),
          trust(lang), Spacer(1, 4*mm), cta(T('Solicita orientación gratuita · chanakacademy.org/dual-diploma', 'Request a free orientation · chanakacademy.org/dual-diploma'), BLUE)]
    return s

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ('es', 'en'):
        foot = 'Chanak International Academy · FLDOE #134620 · MSA-CESS · ' + ('2026–2027' if True else '')
        build(f'chanak-dossier-off-campus-{lang}.pdf', offcampus(lang), foot)
        build(f'chanak-dossier-dual-diploma-{lang}.pdf', dual(lang), foot)
    print('ok')
