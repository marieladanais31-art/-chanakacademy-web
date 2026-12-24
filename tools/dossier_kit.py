# -*- coding: utf-8 -*-
"""Plantilla editorial común de los dosieres Chanak 2027 (reportlab).
Un mismo kit para Microschool USA, Off-Campus y Dual Diploma, ES/EN, A4 o US Letter, versión pantalla o impresión.
Tipografías de marca (OFL): Playfair Display (títulos) y DM Sans (texto), en tools/fonts/."""
from pathlib import Path
import io
from PIL import Image
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak,
                                NextPageTemplate, Flowable, KeepTogether, Image as RLImage)
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF

ROOT = Path(__file__).resolve().parents[1]
FD = ROOT / 'tools/fonts'
for n, f in (('Play', 'Playfair-Bold.ttf'), ('PlaySemi', 'Playfair-Semi.ttf'), ('Sans', 'DMSans-Regular.ttf'), ('SansM', 'DMSans-Medium.ttf'), ('SansB', 'DMSans-Bold.ttf')):
    pdfmetrics.registerFont(TTFont(n, str(FD / f)))
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='SansB', italic='Sans', boldItalic='SansB')
H = colors.HexColor
NAVY, BLUE, TEAL, GOLD, CORAL, CREAM, INK, MUTED, SOFT, LINE = (H(x) for x in ('#0c2d48', '#0F4C81', '#168b98', '#c38b23', '#E4572E', '#FFF8EC', '#22384a', '#5b6b79', '#eef5f8', '#d5e1e8'))
SIZES = {'A4': A4, 'Letter': letter}
IMG = ROOT / 'assets/img'

class Kit:
    def __init__(self, size='A4', print_mode=False, lang='en', program='', edition='2027'):
        self.size, self.pm, self.lang, self.program, self.edition = size, print_mode, lang, program, edition
        self.PW, self.PH = SIZES[size]
        self.MX, self.MT, self.MB = 20 * mm, 24 * mm, 24 * mm
        self.W = self.PW - 2 * self.MX
        self.S = self._styles()
        self.cover_cfg = None

    # ───────── estilos (cuerpo 11 pt) ─────────
    def _styles(self):
        def st(n, **k):
            b = dict(fontName='Sans', fontSize=11, leading=16, textColor=INK, spaceAfter=6); b.update(k); return ParagraphStyle(n, **b)
        return {
            'body': st('body'), 'lead': st('lead', fontSize=13, leading=19, textColor=H('#34475a'), spaceAfter=10),
            'small': st('small', fontSize=9, leading=12.5, textColor=MUTED, spaceAfter=4),
            'eyebrow': st('eyebrow', fontName='SansB', fontSize=9, leading=12, textColor=TEAL, spaceBefore=0, spaceAfter=3, wordSpace=0),
            'h1': st('h1', fontName='Play', fontSize=26, leading=31, textColor=NAVY, spaceAfter=8),
            'h2': st('h2', fontName='Play', fontSize=17, leading=22, textColor=NAVY, spaceBefore=10, spaceAfter=5),
            'h3': st('h3', fontName='SansB', fontSize=11.5, leading=15, textColor=NAVY, spaceAfter=3),
            'card': st('card', fontSize=10.5, leading=14.5, spaceAfter=0),
            'cardh': st('cardh', fontName='SansB', fontSize=11.5, leading=15, textColor=NAVY, spaceAfter=3),
            'th': st('th', fontName='SansB', fontSize=10, leading=13, textColor=colors.white, spaceAfter=0),
            'td': st('td', fontSize=10.5, leading=14.5, spaceAfter=0),
            'stat': st('stat', fontName='Play', fontSize=22, leading=26, textColor=BLUE, alignment=1, spaceAfter=0),
            'statl': st('statl', fontSize=9, leading=12, textColor=MUTED, alignment=1, spaceAfter=0),
            'quote': st('quote', fontName='Play', fontSize=17, leading=24, textColor=NAVY, spaceAfter=0),
            'cta': st('cta', fontName='SansB', fontSize=13, leading=18, textColor=colors.white, alignment=1, spaceAfter=0),
            'ctad': st('ctad', fontName='SansB', fontSize=13, leading=18, textColor=NAVY, alignment=1, spaceAfter=0),
        }

    def P(self, t, s='body'): return Paragraph(t, self.S[s])
    def sp(self, h=4): return Spacer(1, h * mm)

    # ───────── imágenes ─────────
    @staticmethod
    def photo(name, w, h, focus=(0.5, 0.5)):
        im = Image.open(IMG / name).convert('RGB')
        iw, ih = im.size; tr = w / h
        if iw / ih > tr:
            nw = int(ih * tr); x0 = int((iw - nw) * focus[0]); im = im.crop((x0, 0, x0 + nw, ih))
        else:
            nh = int(iw / tr); y0 = int((ih - nh) * focus[1]); im = im.crop((0, y0, iw, y0 + nh))
        im = im.resize((min(im.size[0], 1800), int(min(im.size[0], 1800) * h / w)))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=86); b.seek(0); return ImageReader(b)

    class PhotoBand(Flowable):
        def __init__(self, kit, name, h, caption='', focus=(0.5, 0.5), w=None):
            super().__init__(); self.k, self.name, self.h, self.cap, self.focus = kit, name, h, caption, focus
            self.w = w or kit.W
        def wrap(self, aw, ah): return self.w, self.h + (14 if self.cap else 0)
        def draw(self):
            c = self.canv; img = Kit.photo(self.name, self.w, self.h, self.focus)
            c.saveState(); p = c.beginPath(); p.roundRect(0, 14 if self.cap else 0, self.w, self.h, 8); c.clipPath(p, stroke=0, fill=0)
            c.drawImage(img, 0, 14 if self.cap else 0, self.w, self.h); c.restoreState()
            if self.cap:
                c.setFont('Sans', 8.5); c.setFillColor(MUTED); c.drawString(0, 2, self.cap)

    class QR(Flowable):
        def __init__(self, url, size=26 * mm, label=''):
            super().__init__(); self.url, self.size, self.label = url, size, label
        def wrap(self, aw, ah): return self.size, self.size + (11 if self.label else 0)
        def draw(self):
            w = QrCodeWidget(self.url); b = w.getBounds(); bw, bh = b[2] - b[0], b[3] - b[1]
            d = Drawing(self.size, self.size, transform=[self.size / bw, 0, 0, self.size / bh, 0, 0]); d.add(w)
            renderPDF.draw(d, self.canv, 0, 11 if self.label else 0)
            if self.label:
                self.canv.setFont('Sans', 7.5); self.canv.setFillColor(MUTED); self.canv.drawCentredString(self.size / 2, 1, self.label)

    # ───────── bloques ─────────
    def opener(self, eyebrow, title, lead=''):
        out = [self.P(eyebrow.upper(), 'eyebrow'), self.P(title, 'h1')]
        if lead: out.append(self.P(lead, 'lead'))
        return out

    def card(self, title, text, color=TEAL, w=None):
        t = Table([[self.P(title, 'cardh')], [self.P(text, 'card')]], colWidths=[w or self.W])
        sty = [('LINEBEFORE', (0, 0), (0, -1), 3, color), ('LEFTPADDING', (0, 0), (-1, -1), 11), ('RIGHTPADDING', (0, 0), (-1, -1), 10), ('TOPPADDING', (0, 0), (0, 0), 9), ('BOTTOMPADDING', (0, 0), (0, 0), 1), ('BOTTOMPADDING', (0, -1), (-1, -1), 10)]
        if self.pm: sty += [('BOX', (0, 0), (-1, -1), 0.5, LINE)]
        else: sty += [('BACKGROUND', (0, 0), (-1, -1), H('#f6fafb'))]
        t.setStyle(TableStyle(sty)); return t

    def grid(self, cards, cols=2, gap=5 * mm):
        cw = (self.W - gap * (cols - 1)) / cols
        rows, row = [], []
        for c in cards:
            row.append(self.card(c[0], c[1], c[2] if len(c) > 2 else TEAL, cw))
            if len(row) == cols: rows.append(row); row = []
        if row: row += [''] * (cols - len(row)); rows.append(row)
        t = Table(rows, colWidths=[cw] * cols, hAlign='LEFT')
        t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), gap), ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), gap), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
        return t

    def stats(self, items):
        cw = self.W / len(items)
        t = Table([[self.P(a, 'stat') for a, b in items], [self.P(b, 'statl') for a, b in items]], colWidths=[cw] * len(items))
        sty = [('TOPPADDING', (0, 0), (-1, 0), 11), ('BOTTOMPADDING', (0, -1), (-1, -1), 11), ('LINEAFTER', (0, 0), (-2, -1), 0.6, LINE if self.pm else colors.white)]
        sty += [('BOX', (0, 0), (-1, -1), 0.5, LINE)] if self.pm else [('BACKGROUND', (0, 0), (-1, -1), SOFT)]
        t.setStyle(TableStyle(sty)); return t

    def table(self, head, rows, widths, zebra=True, first_bold=False):
        data = [[self.P(h, 'th') for h in head]] + [[self.P(('<b>%s</b>' % c) if (first_bold and i == 0) else c, 'td') for i, c in enumerate(r)] for r in rows]
        t = Table(data, colWidths=[w * self.W for w in widths], repeatRows=1)
        sty = [('BACKGROUND', (0, 0), (-1, 0), NAVY), ('LINEBELOW', (0, 0), (-1, -1), 0.3, LINE), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('VALIGN', (0, 0), (-1, -1), 'TOP')]
        if zebra and not self.pm: sty.append(('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, H('#f3f8fa')]))
        t.setStyle(TableStyle(sty)); return t

    def callout(self, text, color=GOLD, title=''):
        inner = ([self.P(title, 'cardh')] if title else []) + [self.P(text, 'card')]
        t = Table([[inner]], colWidths=[self.W])
        sty = [('BOX', (0, 0), (-1, -1), 1, color), ('LEFTPADDING', (0, 0), (-1, -1), 12), ('RIGHTPADDING', (0, 0), (-1, -1), 12), ('TOPPADDING', (0, 0), (-1, -1), 10), ('BOTTOMPADDING', (0, 0), (-1, -1), 10)]
        if not self.pm: sty.append(('BACKGROUND', (0, 0), (-1, -1), CREAM))
        t.setStyle(TableStyle(sty)); return t

    def quote(self, text, who=''):
        t = Table([[self.P('“' + text + '”', 'quote')] + ([self.P(who, 'small')] if who else [])], colWidths=[self.W - 10 * mm])
        t.setStyle(TableStyle([('LINEBEFORE', (0, 0), (0, -1), 4, GOLD), ('LEFTPADDING', (0, 0), (-1, -1), 14), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
        return t

    def cta(self, text, dark=True):
        t = Table([[self.P(text, 'cta' if dark else 'ctad')]], colWidths=[self.W])
        sty = [('TOPPADDING', (0, 0), (-1, -1), 13), ('BOTTOMPADDING', (0, 0), (-1, -1), 13)]
        sty += [('BACKGROUND', (0, 0), (-1, -1), TEAL)] if (dark and not self.pm) else [('BOX', (0, 0), (-1, -1), 1.5, TEAL)]
        t.setStyle(TableStyle(sty))
        if self.pm and dark: t._cellvalues[0][0].style = self.S['ctad']
        return t

    def steps(self, items, colors_=None):
        """Pasos numerados en fila vertical con círculo."""
        rows = []
        for i, (a, b) in enumerate(items, 1):
            rows.append([self.P('<font color="#ffffff"><b>%d</b></font>' % i, 'stat') if False else Num(i), [self.P(a, 'cardh'), self.P(b, 'card')]])
        t = Table(rows, colWidths=[12 * mm, self.W - 12 * mm])
        t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 7), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('LINEBELOW', (1, 0), (1, -2), 0.3, LINE)]))
        return t

    # ───────── páginas ─────────
    def cover(self, photo, title, subtitle, eyebrow, focus=(0.5, 0.5), badges=()):
        self.cover_cfg = dict(photo=photo, focus=focus, eyebrow=eyebrow, badges=badges, title=title, subtitle=subtitle)
        return [Spacer(1, 1), NextPageTemplate('body'), PageBreak()]

    def _cover_image(self, cfg):
        w, h = int(self.PW / mm * 8), int(self.PH / mm * 8)  # ~200 dpi
        im = Image.open(IMG / cfg['photo']).convert('RGB'); tr = w / h; iw, ih = im.size
        if iw / ih > tr:
            nw = int(ih * tr); x0 = int((iw - nw) * cfg['focus'][0]); im = im.crop((x0, 0, x0 + nw, ih))
        else:
            nh = int(iw / tr); y0 = int((ih - nh) * cfg['focus'][1]); im = im.crop((0, y0, iw, y0 + nh))
        im = im.resize((w, h), Image.LANCZOS)
        ov = Image.new('RGBA', (w, h)); px = ov.load()
        for y in range(h):
            t = max(0.0, (y / h - 0.20) / 0.80)  # 0 arriba del 20 %, opaco abajo
            a = int(255 * min(0.95, 0.95 * t ** 1.15)) + (int(255 * 0.40) if y < h * 0.16 else 0)
            for x in range(w): px[x, y] = (12, 45, 72, min(a, 255))
        im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
        b = io.BytesIO(); im.save(b, 'JPEG', quality=88); b.seek(0); return ImageReader(b)

    def _draw_cover(self, c, d):
        cfg = self.cover_cfg; PW, PH = self.PW, self.PH
        logo = ImageReader(str(ROOT / 'assets/chanak-logo.png'))
        if not self.pm:
            c.drawImage(self._cover_image(cfg), 0, 0, PW, PH)
            c.setFillColor(colors.white); c.roundRect(self.MX, PH - 42 * mm, 24 * mm, 24 * mm, 3, stroke=0, fill=1)
            c.drawImage(logo, self.MX + 1.5 * mm, PH - 40.5 * mm, 21 * mm, 21 * mm, mask='auto', preserveAspectRatio=True)
            c.setFillColor(colors.white); c.setFont('SansB', 8.5); c.drawString(self.MX + 30 * mm, PH - 28 * mm, cfg['eyebrow'].upper())
            c.setFont('Sans', 8.5); c.drawString(self.MX + 30 * mm, PH - 33 * mm, 'Chanak International Academy')
        else:
            ph = PH * 0.5
            img = Kit.photo(cfg['photo'], PW - 2 * self.MX, ph - 10 * mm, cfg['focus'])
            c.saveState(); p = c.beginPath(); p.roundRect(self.MX, PH - 18 * mm - (ph - 10 * mm), PW - 2 * self.MX, ph - 10 * mm, 8); c.clipPath(p, stroke=0, fill=0)
            c.drawImage(img, self.MX, PH - 18 * mm - (ph - 10 * mm), PW - 2 * self.MX, ph - 10 * mm); c.restoreState()
            c.drawImage(logo, self.MX, PH - 18 * mm - (ph - 10 * mm) - 25 * mm, 18 * mm, 18 * mm, mask='auto', preserveAspectRatio=True)
            c.setFillColor(TEAL); c.setFont('SansB', 8.5); c.drawString(self.MX + 22 * mm, PH - 18 * mm - (ph - 10 * mm) - 14 * mm, cfg['eyebrow'].upper())
        self._cover_text(c)

    def _cover_text(self, c):
        cfg = self.cover_cfg; white = not self.pm; PW, PH = self.PW, self.PH
        tw = self.W
        ts = ParagraphStyle('ct', fontName='Play', fontSize=37, leading=43, textColor=colors.white if white else NAVY)
        ss = ParagraphStyle('cs', fontName='Sans', fontSize=14.5, leading=21, textColor=H('#e6f0f6') if white else H('#34475a'))
        p1 = Paragraph(cfg['title'], ts); _, h1 = p1.wrap(tw, 999)
        p2 = Paragraph(cfg['subtitle'], ss); _, h2 = p2.wrap(tw * 0.9, 999)
        bottom = 40 * mm if white else 40 * mm
        y2 = bottom; p2.drawOn(c, self.MX, y2)
        y1 = y2 + h2 + 8; p1.drawOn(c, self.MX, y1)
        c.setFillColor(GOLD); c.rect(self.MX, y1 + h1 + 8, 22 * mm, 2.2, stroke=0, fill=1)
        c.setFont('SansM', 9); c.setFillColor(colors.white if white else MUTED)
        c.drawString(self.MX, 22 * mm, (('Edición ' if self.lang == 'es' else 'Edition ') + self.edition + ' · ') + ' · '.join(cfg['badges']))

    def _draw_body(self, c, d):
        c.saveState(); PW, PH = self.PW, self.PH
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(self.MX, PH - 15 * mm, PW - self.MX, PH - 15 * mm)
        c.setFont('SansM', 8); c.setFillColor(MUTED); c.drawString(self.MX, PH - 12 * mm, 'Chanak International Academy · ' + self.program)
        c.drawRightString(PW - self.MX, PH - 12 * mm, self.edition)
        c.line(self.MX, 17 * mm, PW - self.MX, 17 * mm)
        c.drawString(self.MX, 12 * mm, 'FLDOE #134620 · MSA-CESS FL175 · chanakacademy.org')
        c.setFont('SansB', 9); c.setFillColor(NAVY); c.drawRightString(PW - self.MX, 12 * mm, str(d.page - 1))
        c.restoreState()

    def build(self, path, story, title):
        doc = BaseDocTemplate(str(path), pagesize=(self.PW, self.PH), leftMargin=self.MX, rightMargin=self.MX, topMargin=self.MT, bottomMargin=self.MB, title=title, author='Chanak International Academy', subject=self.program)
        body = Frame(self.MX, self.MB, self.W, self.PH - self.MT - self.MB, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id='b')
        coverf = Frame(self.MX, 22 * mm, self.W, 20 * mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id='c')
        doc.addPageTemplates([PageTemplate(id='cover', frames=[coverf], onPage=self._draw_cover), PageTemplate(id='body', frames=[body], onPage=self._draw_body)])
        doc.build(story)

class Num(Flowable):
    def __init__(self, n): super().__init__(); self.n = n
    def wrap(self, aw, ah): return 10 * mm, 10 * mm
    def draw(self):
        c = self.canv; c.setFillColor(TEAL); c.circle(4.5 * mm, 4.5 * mm, 4.5 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont('SansB', 10.5); c.drawCentredString(4.5 * mm, 3 * mm, str(self.n))

