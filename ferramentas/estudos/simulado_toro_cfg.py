#!/usr/bin/env python3
"""Refaz um simulado CFG da Rafael Toro (PDF enviado pelo Eduardo) com espaço de resolução embaixo de cada questão:
quadriculado de 5 mm nas de cálculo e linhas nas de teoria. Tira a página do gabarito (o gabarito vai para
ferramentas/gabaritos/, fora do site).
Uso: python3 ferramentas/estudos/simulado_toro_cfg.py <livro.pdf> <numero> ["T:9,22;C:15"]
(ex.: livro_2298.pdf 01 "T:9,22,23,35,37,45,54,60")"""
import os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base  # noqa: F401
from PIL import Image as PI
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Flowable, KeepTogether, Image, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.lib.pagesizes import A4

src, num = sys.argv[1], sys.argv[2]
# ajuste manual opcional: "T:9,22" força teoria; "C:15" força cálculo (ex.: argv[3] = "T:9,22;C:15")
FORCA = {}
if len(sys.argv) > 3:
    for parte in sys.argv[3].split(";"):
        tipo, nums = parte.split(":")
        for n_ in nums.split(","): FORCA[int(n_)] = tipo == "C"
SAIDA = f"public/arquivos/Simulado_CFG_Toro_{num}.pdf"
GAB = f"ferramentas/gabaritos/Gabarito_CFG_Toro_{num}.txt"
tmp = tempfile.mkdtemp()
DPI = 170; K = DPI / 72
NAVY = colors.HexColor("#14213D")

subprocess.run(["pdftotext", "-bbox-layout", src, f"{tmp}/b.html"], check=True)
h = open(f"{tmp}/b.html").read()
paginas = h.split("<page ")[1:]
qs = []  # (pagina, y0, numero, texto)
bottom = {}
texto_gab = ""
for pi, pg in enumerate(paginas, 1):
    ls = re.findall(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">(.*?)</line>', pg, re.S)
    plano = " ".join(" ".join(re.findall(r">([^<]*)</word>", b)) for *_, b in ls)
    if "Gabarito" in plano and not re.search(r"\b\d{2} \[\w+\]", plano):
        texto_gab = plano; continue
    for x0, y0, y1, b in ls:
        ws = re.findall(r">([^<]*)</word>", b)
        if float(y1) < 790: bottom[pi] = max(bottom.get(pi, 0), float(y1))
        if len(ws) > 1 and re.fullmatch(r"\d{2}", ws[0]) and ws[1].startswith("["):
            qs.append([pi, float(y0), int(ws[0]), ""])
    # texto de cada questão (para classificar cálculo × teoria)
    for q in [q for q in qs if q[0] == pi]:
        prox = [r[1] for r in qs if r[0] == pi and r[1] > q[1]]
        lim = min(prox) if prox else 800
        q[3] = " ".join(" ".join(re.findall(r">([^<]*)</word>", b)) for x0, y0, y1, b in ls if q[1] <= float(y0) < lim)

imgs = {}
def pagina(p):
    if p not in imgs:
        subprocess.run(["pdftoppm", "-png", "-r", str(DPI), "-f", str(p), "-l", str(p), "-singlefile", src, f"{tmp}/p{p}"], check=True)
        imgs[p] = PI.open(f"{tmp}/p{p}.png").convert("RGB")
    return imgs[p]

def calculo(t):
    corpo = re.sub(r"^\d{2} \[\w+\]", "", t)
    return bool(re.search(r"R\$\s?[\d.]|\d+,\d+\s?%|\d+\s?%|\d{3,}|\bdias\b|taxa|retorno", corpo, re.I)) and \
        not re.search(r"Resolução|Código|Lei |Guia|ASG|Instrução|Stewardship|Open Banking|Blockchain", corpo)

class Grade(Flowable):
    def __init__(self, h): super().__init__(); self.h = h
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv; c.setStrokeColor(colors.HexColor("#CCD8E8")); c.setLineWidth(0.35)
        n = int(self.w / (5 * mm)); m = int(self.h / (5 * mm))
        for i in range(n + 1): c.line(i * 5 * mm, 0, i * 5 * mm, m * 5 * mm)
        for j in range(m + 1): c.line(0, j * 5 * mm, n * 5 * mm, j * 5 * mm)

class Linhas(Flowable):
    def __init__(self, n): super().__init__(); self.n = n; self.h = n * 0.85 * cm + 0.1 * cm
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv; c.setStrokeColor(colors.HexColor("#C8C8C8")); c.setLineWidth(0.5)
        for k in range(self.n):
            y = self.h - (k + 1) * 0.85 * cm; c.line(0, y, self.w, y)

class GradeCheia(Flowable):
    """Quadriculado de 5 mm até o fim da página."""
    def wrap(self, aw, ah_): self.w = aw; self.h = max(ah_ - 0.2 * cm, 2 * cm); return aw, self.h
    def draw(self):
        c = self.canv; c.setStrokeColor(colors.HexColor("#CCD8E8")); c.setLineWidth(0.35)
        n = int(self.w / (5 * mm)); m = int(self.h / (5 * mm))
        for i in range(n + 1): c.line(i * 5 * mm, self.h - m * 5 * mm, i * 5 * mm, self.h)
        for j in range(m + 1): c.line(0, self.h - j * 5 * mm, n * 5 * mm, self.h - j * 5 * mm)


class LinhasCheias(Flowable):
    """Linhas pautadas (0,85 cm) até o fim da página."""
    def wrap(self, aw, ah_): self.w = aw; self.h = max(ah_ - 0.2 * cm, 2 * cm); return aw, self.h
    def draw(self):
        c = self.canv; c.setStrokeColor(colors.HexColor("#C8C8C8")); c.setLineWidth(0.5)
        y = self.h - 0.85 * cm
        while y > 0: c.line(0, y, self.w, y); y -= 0.85 * cm


rot = ParagraphStyle("r", fontName="DV", fontSize=8.5, leading=11, textColor=colors.HexColor("#5B6475"))
h1 = ParagraphStyle("h1", fontName="DVB", fontSize=17, leading=22, textColor=NAVY)
tx = ParagraphStyle("tx", fontName="DV", fontSize=9.6, leading=13.5)
story = [Paragraph(f"CFG · Simulado {num} (Rafael Toro)", h1),
         Paragraph("60 questões, uma por página · o resto da folha é para a resolução: quadriculado nas de cálculo, linhas nas de teoria. "
                   "Os QR codes levam aos vídeos de resolução do curso.", rot), Spacer(1, 0.25 * cm)]
inst = Table([[Paragraph("<b>Modo aprendizado:</b> resolva cada questão escrevendo o raciocínio no espaço (conta ou "
                         "justificativa de por que as outras alternativas estão erradas). Marque <b>?</b> ao lado do número "
                         "quando chutar. Pode consultar as aulas, mas anote “consultei” na questão. No fim, me mande as "
                         "letras, os chutes e as consultas: eu corrijo e explico cada erro.", tx)]],
             colWidths=[A4[0] - 3.4 * cm])
inst.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F3F5F9")),
                          ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#E3E7EE")),
                          ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
nb = "&nbsp;"
campos = Paragraph(f"<b>Data:</b>{nb}___/___/_____{nb*3}<b>Início:</b>{nb}____h____{nb*3}"
                   f"<b>Término:</b>{nb}____h____{nb*3}<b>Acertos:</b>{nb}______{nb}/{nb}{len(qs)}{nb}={nb}______{nb}%",
                   ParagraphStyle("cp", parent=tx, spaceBefore=6))
story += [inst, campos, Spacer(1, 0.2 * cm)]

ncalc = 0
for i, (p, y0, n, t) in enumerate(qs):
    prox = [r[1] for r in qs if r[0] == p and r[1] > y0]
    fim = (min(prox) - 4) if prox else bottom[p] + 12
    im = pagina(p).crop((int(50 * K), int((y0 - 9) * K), int(547 * K), int(fim * K)))
    f = f"{tmp}/q{n}.png"; im.save(f)
    w, hh = im.size; largura = A4[0] - 3.4 * cm
    eh_calc = FORCA.get(n, calculo(t)); ncalc += eh_calc
    # uma questão por página: enunciado no topo e o resto da folha para a resolução
    if i > 0: story.append(PageBreak())
    story += [Image(f, width=largura, height=largura * hh / w), Spacer(1, 3),
              Paragraph("Resolução" + (" (cálculo)" if eh_calc else " (por que é essa e não as outras)"), rot),
              Spacer(1, 2), GradeCheia() if eh_calc else LinhasCheias()]

def rodape(c, d):
    c.setFont("DV", 7.5); c.setFillGray(0.45)
    c.drawString(1.7 * cm, 0.9 * cm, f"CFG · Simulado {num} (Rafael Toro) · versão com espaço para resolução · uso pessoal")
    c.drawRightString(A4[0] - 1.7 * cm, 0.9 * cm, str(d.page))

SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=1.7 * cm, rightMargin=1.7 * cm, topMargin=1.3 * cm, bottomMargin=1.5 * cm,
                  title=f"CFG Simulado {num} (Toro) para estudo").build(story, onFirstPage=rodape, onLaterPages=rodape)
gab = re.findall(r"(\d{2})\. ([A-D])", texto_gab)
with open(GAB, "w") as g:
    g.write(f"Gabarito do Simulado {num} da CFG (Rafael Toro), tirado do PDF do curso. NÃO publicar no site.\n")
    g.write(" ".join(f"{a}.{b}" for a, b in gab) + "\n")
print(SAIDA, len(qs), "questões,", ncalc, "de cálculo; gabarito com", len(gab), "respostas")
