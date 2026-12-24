# -*- coding: utf-8 -*-
"""Diagramas y maquetas de los dosieres 2027: día de aprendizaje, misma unidad en pantalla y papel, dos recorridos de Dual Diploma, hoja de presupuesto editable."""
from reportlab.platypus import Flowable
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from dossier_kit import NAVY, BLUE, TEAL, GOLD, CORAL, CREAM, INK, MUTED, SOFT, LINE, H

def wrap_text(c, text, font, size, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if c.stringWidth(t, font, size) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

class DayTimeline(Flowable):
    """Línea de un día: bloques con hora, título y descripción breve."""
    def __init__(self, kit, blocks, height=58 * mm):
        super().__init__(); self.k, self.blocks, self.h = kit, blocks, height
    def wrap(self, aw, ah): return self.k.W, self.h
    def draw(self):
        c = self.canv; n = len(self.blocks); W = self.k.W; gap = 3 * mm; bw = (W - gap * (n - 1)) / n
        cols = [BLUE, TEAL, GOLD, CORAL, H('#8B5CF6'), TEAL]
        for i, (time, title, desc) in enumerate(self.blocks):
            x = i * (bw + gap); col = cols[i % len(cols)]
            c.setFillColor(col); c.roundRect(x, self.h - 9 * mm, bw, 9 * mm, 3, stroke=0, fill=1)
            c.setFillColor(colors.white); c.setFont('SansB', 9); c.drawCentredString(x + bw / 2, self.h - 6 * mm, time)
            c.setStrokeColor(LINE); c.setFillColor(colors.white if self.k.pm else H('#f6fafb')); c.roundRect(x, 0, bw, self.h - 11 * mm, 3, stroke=1, fill=1)
            c.setFillColor(NAVY); c.setFont('SansB', 9.5)
            y = self.h - 17 * mm
            for ln in wrap_text(c, title, 'SansB', 9.5, bw - 6 * mm): c.drawString(x + 3 * mm, y, ln); y -= 11.5
            c.setFillColor(INK); c.setFont('Sans', 8.8); y -= 2
            for ln in wrap_text(c, desc, 'Sans', 8.8, bw - 6 * mm): c.drawString(x + 3 * mm, y, ln); y -= 11

class ScreenPaper(Flowable):
    """La misma unidad de Chanak Flex en pantalla y en papel (maqueta ilustrativa, sin datos de alumnos)."""
    def __init__(self, kit, labels, height=82 * mm):
        super().__init__(); self.k, self.L, self.h = kit, labels, height
    def wrap(self, aw, ah): return self.k.W, self.h
    def draw(self):
        c = self.canv; W = self.k.W; L = self.L; pw = (W - 12 * mm) / 2; h = self.h - 8 * mm
        # pantalla
        x = 0
        c.setFillColor(H('#1f2d3d')); c.roundRect(x, 0, pw, h, 6, stroke=0, fill=1)
        c.setFillColor(colors.white); c.roundRect(x + 2.5 * mm, 2.5 * mm, pw - 5 * mm, h - 9 * mm, 3, stroke=0, fill=1)
        c.setFillColor(NAVY); c.rect(x + 2.5 * mm, h - 12 * mm, pw - 5 * mm, 6 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont('SansB', 8); c.drawString(x + 5 * mm, h - 10.2 * mm, 'Chanak Flex  ·  ' + L['unit'])
        c.setFillColor(NAVY); c.setFont('SansB', 11); c.drawString(x + 6 * mm, h - 21 * mm, L['lesson'])
        c.setFillColor(INK); c.setFont('Sans', 8.8); y = h - 28 * mm
        for ln in wrap_text(c, L['q'], 'Sans', 8.8, pw - 14 * mm): c.drawString(x + 6 * mm, y, ln); y -= 11
        y -= 5
        for i, opt in enumerate(L['opts']):
            sel = i == 1
            c.setStrokeColor(TEAL if sel else LINE); c.setFillColor(H('#e8f6f7') if sel else colors.white); c.roundRect(x + 6 * mm, y - 3, pw - 12 * mm, 5 * mm, 2, stroke=1, fill=1)
            c.setFillColor(INK); c.setFont('Sans', 8.6); c.drawString(x + 9 * mm, y - 0.5, opt); y -= 6 * mm
        # barra de dominio
        by = 6 * mm; c.setFillColor(LINE); c.roundRect(x + 6 * mm, by, pw - 12 * mm, 3, 1.5, stroke=0, fill=1)
        c.setFillColor(TEAL); c.roundRect(x + 6 * mm, by, (pw - 12 * mm) * 0.8, 3, 1.5, stroke=0, fill=1)
        c.setFillColor(MUTED); c.setFont('Sans', 7.5); c.drawString(x + 6 * mm, by + 5, L['mastery'])
        # papel
        x2 = pw + 12 * mm
        c.setFillColor(colors.white); c.setStrokeColor(LINE); c.setLineWidth(0.8); c.rect(x2 + 3 * mm, 0, pw - 6 * mm, h, stroke=1, fill=1)
        c.setFillColor(NAVY); c.setFont('SansB', 8); c.drawString(x2 + 8 * mm, h - 8 * mm, 'CHANAK FLEX · ' + L['unit'])
        c.setStrokeColor(GOLD); c.setLineWidth(1.2); c.line(x2 + 8 * mm, h - 10 * mm, x2 + 28 * mm, h - 10 * mm)
        c.setFillColor(NAVY); c.setFont('SansB', 11); c.drawString(x2 + 8 * mm, h - 19 * mm, L['lesson'])
        c.setFillColor(INK); c.setFont('Sans', 8.8); y = h - 26 * mm
        for ln in wrap_text(c, '1. ' + L['q'], 'Sans', 8.8, pw - 22 * mm): c.drawString(x2 + 8 * mm, y, ln); y -= 11
        y -= 2
        for opt in L['opts']:
            c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.circle(x2 + 10 * mm, y + 2.5, 2.2, stroke=1, fill=0)
            c.setFillColor(INK); c.drawString(x2 + 15 * mm, y, opt); y -= 10.5
        y -= 4; c.setStrokeColor(LINE)
        for _ in range(3): c.line(x2 + 8 * mm, y, x2 + pw - 11 * mm, y); y -= 10
        c.setFillColor(MUTED); c.setFont('Sans', 7.5); c.drawString(x2 + 8 * mm, 5 * mm, L['paper_note'])
        c.setFillColor(TEAL); c.setFont('SansB', 8.5); c.drawString(0, h + 2.5 * mm, L['screen']); c.drawString(x2, h + 2.5 * mm, L['paper'])

class TwoTracks(Flowable):
    """Dual Diploma: dos recorridos simultáneos (colegio de origen y Chanak)."""
    def __init__(self, kit, L, height=84 * mm):
        super().__init__(); self.k, self.L, self.h = kit, L, height
    def wrap(self, aw, ah): return self.k.W, self.h
    def draw(self):
        c = self.canv; W = self.k.W; L = self.L; years = L['years']; lx = 30 * mm; cw = (W - lx) / len(years)
        # cabecera años
        for i, yr in enumerate(years):
            c.setFillColor(NAVY); c.roundRect(lx + i * cw + 1, self.h - 8 * mm, cw - 2, 7 * mm, 2, stroke=0, fill=1)
            c.setFillColor(colors.white); c.setFont('SansB', 9); c.drawCentredString(lx + i * cw + cw / 2, self.h - 5.6 * mm, yr)
        lanes = [(L['home'], L['home_items'], BLUE, 28 * mm), (L['chanak'], L['chanak_items'], TEAL, 34 * mm)]
        y = self.h - 12 * mm
        for name, items, col, lh in lanes:
            c.setFillColor(col); c.setFont('SansB', 9); 
            for j, ln in enumerate(wrap_text(c, name, 'SansB', 9, lx - 4 * mm)): c.drawString(0, y - 8 - j * 11, ln)
            c.setFillColor(colors.white if self.k.pm else H('#f6fafb')); c.setStrokeColor(LINE); c.roundRect(lx, y - lh, W - lx, lh, 3, stroke=1, fill=1)
            c.setFillColor(col)
            n = len(items); bh = (lh - 4 * mm) / max(n, 1) 
            for j, label in enumerate(items):
                by = y - 3 * mm - (j + 1) * bh + 1.5
                c.setFillColor(col); c.setFillAlpha(0.14 if True else 1); c.roundRect(lx + 3, by, W - lx - 6, bh - 3, 3, stroke=0, fill=1); c.setFillAlpha(1)
                c.setFillColor(INK); c.setFont('Sans', 8.8); c.drawString(lx + 8, by + (bh - 3) / 2 - 3, label)
            y -= lh + 4 * mm
        # mentoría semanal
        c.setFillColor(GOLD); c.setFont('SansB', 8.5); c.drawString(0, 2, L['mentor'])
        for i in range(len(years) * 6):
            c.circle(lx + 3 + i * (W - lx - 6) / (len(years) * 6 - 1), 4, 1.5, stroke=0, fill=1)

class BudgetSheet(Flowable):
    """Hoja de presupuesto editable (campos de formulario PDF) + escenarios calculados solo con las cuotas confirmadas de Chanak."""
    def __init__(self, kit, L, height=88 * mm):
        super().__init__(); self.k, self.L, self.h = kit, L, height
    def wrap(self, aw, ah): return self.k.W, self.h
    def draw(self):
        c = self.canv; W = self.k.W; L = self.L; col = (W - 8 * mm) / 2
        c.setFillColor(NAVY); c.setFont('SansB', 10.5); c.drawString(0, self.h - 5 * mm, L['local_title'])
        y = self.h - 13 * mm
        for i, label in enumerate(L['local_rows']):
            c.setFillColor(INK); c.setFont('Sans', 9.5); c.drawString(0, y, label)
            try:
                c.acroForm.textfield(name='b_%s_%d' % (L['id'], i), x=col - 32 * mm, y=y - 2.5, width=32 * mm, height=6.2 * mm, borderStyle='underlined', borderColor=LINE, fillColor=colors.white, textColor=INK, fontName='Helvetica', fontSize=9, forceBorder=True, relative=True)
            except Exception:
                pass
            y -= 8.2 * mm
        x2 = col + 8 * mm
        c.setFillColor(NAVY); c.setFont('SansB', 10.5); c.drawString(x2, self.h - 5 * mm, L['chanak_title'])
        c.setFillColor(INK); c.setFont('Sans', 9.2); yy = self.h - 13 * mm
        c.setFillColor(SOFT if not self.k.pm else colors.white); c.setStrokeColor(LINE)
        rows = L['scen']
        if not rows:
            c.setFillColor(MUTED); c.setFont('Sans', 9.2)
            for ln in wrap_text(c, L['scen_note'], 'Sans', 9.2, col): c.drawString(x2, yy - 2, ln); yy -= 12
            return
        cw = [col * 0.46, col * 0.27, col * 0.27]
        c.setFillColor(NAVY); c.rect(x2, yy - 2, col, 7 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont('SansB', 8.6)
        xx = x2 + 2 * mm
        for j, h in enumerate(L['scen_head']):
            c.drawString(xx, yy + 1.5 * mm, h); xx += cw[j]
        yy -= 9 * mm
        for r in rows:
            c.setFillColor(INK); c.setFont('Sans', 9.2); xx = x2 + 2 * mm
            for j, v in enumerate(r): c.drawString(xx, yy, v); xx += cw[j]
            c.setStrokeColor(LINE); c.line(x2, yy - 2.5, x2 + col, yy - 2.5); yy -= 8 * mm
        c.setFillColor(MUTED); c.setFont('Sans', 8)
        for ln in wrap_text(c, L['scen_note'], 'Sans', 8, col): c.drawString(x2, yy - 2, ln); yy -= 10
