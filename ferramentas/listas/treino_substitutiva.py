# Folha de treino da substitutiva: recorta as questões das Listas 1 e 2 (PDFs originais em /tmp/lst/l1.pdf e l2.pdf, com pdftotext -bbox-layout em b1.html e b2.html) e põe quadriculado.
import re, subprocess, sys
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/claude/rotina/ferramentas/correcao")
import base
from base import *  # noqa
from PIL import Image as PI
from reportlab.platypus import SimpleDocTemplate, Image, KeepTogether, Spacer, Flowable, Paragraph, PageBreak
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
story = base.story
DPI = 150; K = DPI / 72

def linhas(n):
    h = open(f'/tmp/lst/b{n}.html').read()
    out = []
    for pi, pg in enumerate(h.split('<page ')[1:], 1):
        for ln in re.findall(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">(.*?)</line>', pg, re.S):
            ws = re.findall(r'>([^<]*)</word>', ln[3])
            out.append((pi, float(ln[0]), float(ln[1]), float(ln[2]), ws))
    return out

def mapa(n):
    L = linhas(n); qs = {}
    for pi, x, y0, y1, ws in L:
        if ws and re.fullmatch(r'\d{1,2}\.', ws[0]) and x < 90:
            qs[int(ws[0][:-1])] = (pi, y0)
    bottom = {}; top = {}
    for pi, x, y0, y1, ws in L:
        if y1 < 800: bottom[pi] = max(bottom.get(pi, 0), y1)
        top[pi] = min(top.get(pi, 9999), y0)
    return qs, bottom, top

imgs = {}
def pagina(n, p):
    k = (n, p)
    if k not in imgs:
        subprocess.run(['pdftoppm', '-png', '-r', str(DPI), '-f', str(p), '-l', str(p), '-singlefile', f'/tmp/lst/l{n}.pdf', f'/tmp/lst/p{n}_{p}'], check=True)
        imgs[k] = PI.open(f'/tmp/lst/p{n}_{p}.png').convert('RGB')
    return imgs[k]

def recorte(n, q):
    qs, bottom, top = mapa(n)
    p, y = qs[q]
    nxt = qs.get(q + 1)
    pedacos = []
    if nxt and nxt[0] == p:
        pedacos.append((p, y - 5, nxt[1] - 4))
    else:
        pedacos.append((p, y - 5, bottom[p] + 4))
        if nxt and nxt[1] > top.get(nxt[0], 0) + 5:
            pedacos.append((nxt[0], top[nxt[0]] - 5, nxt[1] - 4))
        elif not nxt and (p + 1) in bottom:  # última questão continua na página seguinte
            pedacos.append((p + 1, top[p + 1] - 5, bottom[p + 1] + 4))
    out = []
    for i, (pp, a, b) in enumerate(pedacos):
        im = pagina(n, pp)
        c = im.crop((int(45 * K), int(a * K), int(560 * K), int(b * K)))
        f = f'/tmp/lst/c{n}_{q}_{i}.png'; c.save(f)
        out.append(f)
    return out

class Grade(Flowable):
    def __init__(self, h): self.w, self.h = 17 * cm, h
    def wrap(self, *a): return self.w, self.h
    def draw(self):
        c = self.canv; c.setStrokeColorRGB(0.80, 0.85, 0.91); c.setLineWidth(0.4)
        x = 0
        while x <= self.w + 0.1: c.line(x, 0, x, self.h); x += 5 * mm
        y = 0
        while y <= self.h + 0.1: c.line(0, y, self.w, y); y += 5 * mm

def QUEST(n, q, rotulo, grade_cm):
    fl = [Paragraph(f"Lista {n} · Questão {q}{rotulo}", ah)]
    for f in recorte(n, q):
        w, h = PI.open(f).size
        fl.append(Image(f, width=17 * cm, height=17 * cm * h / w))
    fl += [Spacer(1, 4), Grade(grade_cm * cm), Spacer(1, 6)]
    story.append(KeepTogether(fl))

P("Treino para a substitutiva de Micro II", atit)
P("Questões das Listas 1 e 2 para refazer sem olhar · com quadriculado para as contas", asub)
CALL("<b>Como usar:</b> faça cada questão sem olhar o resumo. Só depois confira com a ficha do resumo indicada ao lado "
     "do número. Os enunciados são os da lista da professora; o quadriculado tem 5 mm.")
P("PARTE A · LISTA 1 (custos e oferta)", ah)
for q, r, g in [(2, " · ficha 1", 9), (7, " · fichas 2, 3 e 4", 11), (13, " · fichas 1 a 4", 11), (14, " · fichas 1 e 4", 11)]:
    QUEST(1, q, r, g)
story.append(PageBreak())
P("PARTE B · LISTA 2 (monopólio)", ah)
for q, r, g in [(3, " · ficha 6", 9), (9, " · ficha 7", 8), (12, " · ficha 8", 6), (13, " · ficha 8", 7), (14, " · ficha 8", 7),
                (15, " · a–c: ficha 6 · d–f: ficha 9", 11), (16, " · ficha 10", 11), (18, " · ficha 10", 11)]:
    QUEST(2, q, r, g)

def rodape(c, d):
    c.setFont("DV", 8); c.setFillGray(0.5)
    c.drawString(2 * cm, 1.0 * cm, "Treino · substitutiva de Micro II · Listas 1 e 2")
    c.drawRightString(A4[0] - 2 * cm, 1.0 * cm, str(d.page))

SAIDA = "/home/claude/rotina/public/arquivos/Treino_Substitutiva_Micro_II.pdf"
SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
                  title="Treino para a substitutiva de Micro II").build(story, onFirstPage=rodape, onLaterPages=rodape)
print(SAIDA)
