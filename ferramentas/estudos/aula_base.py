"""Base visual das aulas da CFG (mesmo formato do plano de estudo): cartões de números, quadros, barras de prioridade,
pegadinhas, questões estilo ANBIMA e cartão de revisão. Cada aula é um script que importa daqui e chama montar()."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base  # noqa: F401 (registra as fontes DejaVu)
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Flowable, KeepTogether,
                                PageBreak, CondPageBreak)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth

NAVY = colors.HexColor("#14213D"); TXT2 = colors.HexColor("#5B6475"); FUNDO = colors.HexColor("#F3F5F9")
TRILHO = colors.HexColor("#E3E7EE"); VERDE = colors.HexColor("#1E8449"); AZUL = colors.HexColor("#3E82C4")
CINZA = colors.HexColor("#A0A8B8"); AMBAR = colors.HexColor("#B9770E"); VERM = colors.HexColor("#C0392B")
W = A4[0] - 3.6 * cm

h1 = ParagraphStyle("h1", fontName="DVB", fontSize=20, leading=25, textColor=NAVY, spaceAfter=2)
h2 = ParagraphStyle("h2", fontName="DVB", fontSize=13.5, leading=18, textColor=NAVY, spaceBefore=12, spaceAfter=6, keepWithNext=1)
h3 = ParagraphStyle("h3", fontName="DVB", fontSize=10.5, leading=14, textColor=NAVY, spaceBefore=6, spaceAfter=3, keepWithNext=1)
tx = ParagraphStyle("tx", fontName="DV", fontSize=9.8, leading=14.2, spaceAfter=4)
sm = ParagraphStyle("sm", parent=tx, fontSize=8.6, leading=11.6, textColor=TXT2)
bl = ParagraphStyle("bl", parent=tx, leftIndent=14, firstLineIndent=-10, spaceAfter=2.5)
tc = ParagraphStyle("tc", fontName="DV", fontSize=8.7, leading=11.6)
tch = ParagraphStyle("tch", parent=tc, fontName="DVB", textColor=colors.white)
qst = ParagraphStyle("qst", parent=tx, spaceBefore=8, spaceAfter=3)
alt = ParagraphStyle("alt", parent=tx, leftIndent=20, firstLineIndent=-14, spaceAfter=1.5)

story = []


def P(t, s=tx): story.append(Paragraph(t, s))
def B(t): story.append(Paragraph("•&nbsp;&nbsp;" + t, bl))
def H(t): story.append(Paragraph(t, h2))
def H3(t): story.append(Paragraph(t, h3))
def ESP(h=0.25): story.append(Spacer(1, h * cm))


class Cards(Flowable):
    def __init__(self, itens, h=2.35 * cm):
        super().__init__(); self.itens, self.h = itens, h
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv; n = len(self.itens); gap = 0.3 * cm; cw = (self.w - gap * (n - 1)) / n
        for i, (rot, val, nota) in enumerate(self.itens):
            x = i * (cw + gap)
            c.setFillColor(FUNDO); c.setStrokeColor(TRILHO); c.roundRect(x, 0, cw, self.h, 7, fill=1, stroke=1)
            c.setFillColor(TXT2); c.setFont("DV", 8); c.drawString(x + 9, self.h - 15, rot)
            fs = 19
            while stringWidth(val, "DVB", fs) > cw - 18: fs -= 1
            c.setFillColor(NAVY); c.setFont("DVB", fs); c.drawString(x + 9, self.h - 40, val)
            c.setFillColor(TXT2); c.setFont("DV", 7.3); c.drawString(x + 9, 8, nota)


class Barras(Flowable):
    def __init__(self, linhas, maximo):
        super().__init__(); self.linhas, self.maximo = linhas, maximo
        self.lh = 0.92 * cm; self.h = len(linhas) * self.lh + 0.3 * cm
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv
        c.setFillColor(FUNDO); c.setStrokeColor(TRILHO); c.roundRect(0, 0, self.w, self.h, 8, fill=1, stroke=1)
        pad = 0.45 * cm; bw = self.w - 2 * pad
        for i, (rot, valtxt, v, cor) in enumerate(self.linhas):
            y = self.h - 0.15 * cm - (i + 1) * self.lh
            c.setFillColor(NAVY); c.setFont("DV", 8.8); c.drawString(pad, y + 0.42 * cm, rot)
            c.drawRightString(self.w - pad, y + 0.42 * cm, valtxt)
            c.setFillColor(TRILHO); c.roundRect(pad, y + 0.12 * cm, bw, 0.19 * cm, 0.095 * cm, fill=1, stroke=0)
            c.setFillColor(cor); c.roundRect(pad, y + 0.12 * cm, bw * v / self.maximo, 0.19 * cm, 0.095 * cm, fill=1, stroke=0)


def tabela(linhas, larguras, fs=None, zebra=True):
    c0 = ParagraphStyle("c0", parent=tc, fontSize=fs or tc.fontSize, leading=(fs or tc.fontSize) * 1.33)
    ch = ParagraphStyle("ch", parent=c0, fontName="DVB", textColor=colors.white)
    rows = [[x if isinstance(x, Flowable) else Paragraph(str(x), ch if i == 0 else c0) for x in r] for i, r in enumerate(linhas)]
    t = Table(rows, colWidths=larguras, repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), NAVY), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
           ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
           ("LINEBELOW", (0, 0), (-1, -1), 0.4, TRILHO)]
    if zebra:
        for i in range(2, len(rows), 2): sty.append(("BACKGROUND", (0, i), (-1, i), FUNDO))
    t.setStyle(TableStyle(sty)); return t


def caixa(texto, cor=AZUL, fundo=colors.HexColor("#EAF2FB")):
    t = Table([[Paragraph(texto, tx)]], colWidths=[W])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), fundo), ("BOX", (0, 0), (-1, -1), 0.6, cor),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                           ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    return t


def pegadinhas(lista):
    """Lista de (afirmação que a prova usa para enganar, a verdade)."""
    rows = [["Cuidado com", "O certo"]] + [[f"<font color='#C0392B'>✗</font> {a}", f"<font color='#1E8449'>✓</font> {b}"] for a, b in lista]
    story.append(tabela(rows, [W * 0.47, W * 0.53]))


def questoes(lista, gabarito_txt):
    """lista = [(enunciado, [a, b, c, d], letra_certa, comentário)]; o gabarito vai para fora do site."""
    for i, (en, alts, _, _) in enumerate(lista, 1):
        bloco = [Paragraph(f"<b>{i}.</b> {en}", qst)] + [Paragraph(f"<b>{l})</b> {a}", alt) for l, a in zip("ABCD", alts)]
        story.append(KeepTogether(bloco))
    os.makedirs(os.path.dirname(gabarito_txt), exist_ok=True)
    with open(gabarito_txt, "w") as f:
        f.write("Gabarito feito pelo Claude. NÃO publicar no site.\n")
        for i, (_, _, r, com) in enumerate(lista, 1): f.write(f"{i:2d}. {r}  {com}\n")


def montar(saida, titulo_rodape, titulo_pdf):
    def rodape(c, d):
        c.setFont("DV", 7.5); c.setFillColor(TXT2)
        c.drawString(1.8 * cm, 1.0 * cm, titulo_rodape)
        c.drawRightString(A4[0] - 1.8 * cm, 1.0 * cm, str(d.page))
    SimpleDocTemplate(saida, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.5 * cm,
                      bottomMargin=1.6 * cm, title=titulo_pdf).build(story, onFirstPage=rodape, onLaterPages=rodape)
    print(saida)
