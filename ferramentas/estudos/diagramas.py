"""Diagramas das aulas da CFG (desenhados em vetor com reportlab, no mesmo visual das aulas).
Pedido do Eduardo (08/12/2026): assunto mais complicado ganha diagrama. Uso numa aula: ("flow", SwapCambial())."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(__file__))
from aula_base import NAVY, TXT2, FUNDO, TRILHO  # noqa: E402
from reportlab.platypus import Flowable  # noqa: E402
from reportlab.lib import colors  # noqa: E402
from reportlab.lib.units import cm  # noqa: E402

CORAL = (colors.HexColor("#FAECE7"), colors.HexColor("#D85A30"), colors.HexColor("#712B13"))
TEAL = (colors.HexColor("#E1F5EE"), colors.HexColor("#0F6E56"), colors.HexColor("#085041"))
NEUTRO = (FUNDO, TRILHO, NAVY)


def caixa(c, x, y, w, h, titulo, sub, cor):
    fundo, borda, texto = cor
    c.setFillColor(fundo); c.setStrokeColor(borda); c.setLineWidth(0.8)
    c.roundRect(x, y, w, h, 6, fill=1, stroke=1)
    c.setFillColor(texto); c.setFont("DVB", 10); c.drawCentredString(x + w / 2, y + h / 2 + 0.08 * cm, titulo)
    c.setFillColor(borda if cor is not NEUTRO else TXT2); c.setFont("DV", 7.6); c.drawCentredString(x + w / 2, y + h / 2 - 0.38 * cm, sub)


def seta(c, x1, y1, x2, y2, cor, larg=1.4):
    c.setStrokeColor(cor); c.setFillColor(cor); c.setLineWidth(larg)
    s = 1 if y2 > y1 else -1
    c.line(x1, y1, x2, y2 - s * 0.18 * cm)
    p = c.beginPath(); p.moveTo(x2, y2); p.lineTo(x2 - 0.12 * cm, y2 - s * 0.24 * cm); p.lineTo(x2 + 0.12 * cm, y2 - s * 0.24 * cm); p.close()
    c.drawPath(p, fill=1, stroke=0)


def textos(c, x, y, linhas, fonte="DV", tam=7.8, cor=TXT2, alinhar="esq", passo=0.36 * cm):
    c.setFillColor(cor); c.setFont(fonte, tam)
    for i, t in enumerate(linhas):
        yy = y - i * passo
        (c.drawRightString if alinhar == "dir" else c.drawString)(x, yy, t)


class SwapCambial(Flowable):
    """Dívida em dólar da empresa (com o credor de fora) × contrato de swap em reais (BC → banco → empresa),
    com os dois cenários: dólar sobe e dólar cai."""
    def __init__(self): super().__init__(); self.h = 11.2 * cm
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h

    def draw(self):
        c = self.canv; h = self.h
        bw, bh = 5.6 * cm, 1.3 * cm; x0 = 0.9 * cm; cx = x0 + bw / 2
        yc, ye, yb, ybc = h - 1.5 * cm, h - 4.1 * cm, h - 7.0 * cm, h - 9.9 * cm
        # dívida em dólar
        caixa(c, x0, yc, bw, bh, "Credor lá fora", "banco estrangeiro", NEUTRO)
        seta(c, cx, yc, cx, ye + bh, TXT2, 1.1)
        textos(c, cx + 0.2 * cm, yc - 0.75 * cm, ["empresta US$ 1 milhão"])
        caixa(c, x0, ye, bw, bh, "Empresa local", "deve em dólar: tem medo da alta", CORAL)
        # contrato de swap (tracejado)
        c.setStrokeColor(TXT2); c.setLineWidth(0.6); c.setDash(4, 3)
        c.roundRect(x0 - 0.6 * cm, 0.15 * cm, bw + 1.6 * cm, yb + bh + 0.3 * cm - 0.15 * cm, 8, fill=0, stroke=1)
        c.setDash()
        c.setFillColor(TXT2); c.setFont("DVB", 7.8); c.drawCentredString(cx + 0.2 * cm, 0.5 * cm, "Contrato de swap (em reais)")
        caixa(c, x0, yb, bw, bh, "Banco", "repassa o contrato", NEUTRO)
        caixa(c, x0, ybc, bw, bh, "Banco Central", "vende o swap na B3", TEAL)
        # setas do swap: DI desce (verde), variação do dólar sobe (coral)
        dx = 0.9 * cm
        for topo, base in ((ye, yb + bh), (yb, ybc + bh)):
            seta(c, cx - dx, topo, cx - dx, base, TEAL[1])
            seta(c, cx + dx, base, cx + dx, topo, CORAL[1])
            ym = (topo + base) / 2
            textos(c, cx - dx - 0.15 * cm, ym + 0.12 * cm, ["paga DI", "(o seguro)"], cor=TEAL[2], alinhar="dir")
            textos(c, cx + dx + 0.15 * cm, ym + 0.12 * cm, ["paga a variação", "do dólar"], cor=CORAL[2])
        # cenários
        sx = x0 + bw + 1.6 * cm; sw = self.w - sx; ch = 5.05 * cm
        for (y, cor, tit, linhas, res) in (
            (h - ch - 0.15 * cm, CORAL, "Se o dólar sobe 10%  (R$ 5,00 → R$ 5,50)",
             ["Dívida: R$ 5 mi → R$ 5,5 mi", "a empresa perde R$ 500 mil", "",
              "Swap: o BC paga R$ 500 mil", "a empresa paga o DI: ~R$ 45 mil/mês"], "Resultado: protegida"),
            (0.15 * cm, TEAL, "Se o dólar cai 10%  (R$ 5,00 → R$ 4,50)",
             ["Dívida: R$ 5 mi → R$ 4,5 mi", "a empresa ganha R$ 500 mil", "",
              "Swap: a empresa paga R$ 500 mil ao BC", "e ainda paga o DI"], "Resultado: fica igual")):
            fundo, borda, texto = cor
            c.setFillColor(fundo); c.setStrokeColor(borda); c.setLineWidth(0.8); c.roundRect(sx, y, sw, ch, 8, fill=1, stroke=1)
            textos(c, sx + 0.4 * cm, y + ch - 0.6 * cm, [tit], fonte="DVB", tam=9, cor=texto)
            textos(c, sx + 0.4 * cm, y + ch - 1.35 * cm, linhas, tam=8.4, cor=texto, passo=0.46 * cm)
            textos(c, sx + 0.4 * cm, y + 0.45 * cm, [res], fonte="DVB", tam=9.6, cor=texto)


# ====================================================================== utilitários gerais
import math  # noqa: E402

AZULD = (colors.HexColor("#E6F1FB"), colors.HexColor("#185FA5"), colors.HexColor("#0C447C"))
AMBARD = (colors.HexColor("#FAEEDA"), colors.HexColor("#854F0B"), colors.HexColor("#633806"))


def seta_livre(c, x1, y1, x2, y2, cor, larg=1.3, ponta=0.22 * cm):
    """Seta em qualquer direção."""
    ang = math.atan2(y2 - y1, x2 - x1)
    c.setStrokeColor(cor); c.setFillColor(cor); c.setLineWidth(larg)
    c.line(x1, y1, x2 - math.cos(ang) * ponta * 0.8, y2 - math.sin(ang) * ponta * 0.8)
    p = c.beginPath(); p.moveTo(x2, y2)
    for s in (1, -1):
        a2 = ang + math.pi - s * 0.42
        p.lineTo(x2 + math.cos(a2) * ponta, y2 + math.sin(a2) * ponta)
    p.close(); c.drawPath(p, fill=1, stroke=0)


def txt(c, x, y, s, fonte="DV", tam=7.8, cor=TXT2, al="e"):
    c.setFillColor(cor); c.setFont(fonte, tam)
    {"e": c.drawString, "c": c.drawCentredString, "d": c.drawRightString}[al](x, y, s)


def bloco(c, x, y, w, h, titulo, linhas, cor, tam_t=9.4, tam=7.8, centro=False):
    """Caixa com título e várias linhas."""
    fundo, borda, texto = cor
    c.setFillColor(fundo); c.setStrokeColor(borda); c.setLineWidth(0.8); c.roundRect(x, y, w, h, 6, fill=1, stroke=1)
    n = len(linhas); total = 0.42 * cm + n * 0.36 * cm
    yt = y + h / 2 + total / 2 - 0.3 * cm
    if centro:
        txt(c, x + w / 2, yt, titulo, "DVB", tam_t, texto, "c")
        for i, l in enumerate(linhas): txt(c, x + w / 2, yt - 0.44 * cm - i * 0.36 * cm, l, "DV", tam, borda if cor is not NEUTRO else TXT2, "c")
    else:
        txt(c, x + 0.3 * cm, yt, titulo, "DVB", tam_t, texto)
        for i, l in enumerate(linhas): txt(c, x + 0.3 * cm, yt - 0.44 * cm - i * 0.36 * cm, l, "DV", tam, texto)


class _Diagrama(Flowable):
    altura = 8 * cm
    def __init__(self): super().__init__(); self.h = self.altura
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h


# ====================================================================== A04
class TempoJuros(_Diagrama):
    """Capitalizar × descontar na linha do tempo, simples × compostos e nominal → efetiva."""
    altura = 11.2 * cm

    def draw(self):
        c = self.canv; h, W = self.h, self.w
        # 1) linha do tempo
        bw = 3.9 * cm; yb = h - 2.3 * cm; bh = 1.2 * cm
        bloco(c, 0, yb, bw, bh, "VP = R$ 10.000", ["hoje (mês 0)"], TEAL, centro=True)
        bloco(c, W - bw, yb, bw, bh, "VF = R$ 11.261,62", ["mês 6"], CORAL, centro=True)
        x1, x2, yl = bw + 0.4 * cm, W - bw - 0.4 * cm, yb + bh / 2
        c.setStrokeColor(TXT2); c.setLineWidth(1); c.line(x1, yl, x2, yl)
        for k in range(7):
            xk = x1 + (x2 - x1) * k / 6; c.line(xk, yl - 0.12 * cm, xk, yl + 0.12 * cm)
            txt(c, xk, yl - 0.45 * cm, str(k), tam=7.4, al="c")
        seta_livre(c, x1, yb + bh + 0.45 * cm, x2, yb + bh + 0.45 * cm, CORAL[1])
        txt(c, (x1 + x2) / 2, yb + bh + 0.65 * cm, "capitalizar (levar para a frente): VF = VP × (1 + i)ⁿ", "DVB", 8, CORAL[2], "c")
        seta_livre(c, x2, yb - 0.55 * cm, x1, yb - 0.55 * cm, TEAL[1])
        txt(c, (x1 + x2) / 2, yb - 0.95 * cm, "descontar (trazer para hoje): VP = VF ÷ (1 + i)ⁿ", "DVB", 8, TEAL[2], "c")
        # 2) simples × compostos
        y0 = 3.9 * cm; hmax = 2.6 * cm
        txt(c, 0, y0 + hmax + 0.55 * cm, "Juros acumulados sobre R$ 10.000 a 2% ao mês", "DVB", 8.4, NAVY)
        simples = [200 * k for k in range(1, 7)]; comp = [10000 * 1.02 ** k - 10000 for k in range(1, 7)]
        gw = (W * 0.62) / 6; bwid = gw * 0.32
        for k in range(6):
            gx = k * gw + gw * 0.15
            for j, (v, cor) in enumerate(((simples[k], AZULD), (comp[k], CORAL))):
                hh = hmax * v / 1300; c.setFillColor(cor[1]); c.rect(gx + j * (bwid + 0.06 * cm), y0, bwid, hh, fill=1, stroke=0)
            txt(c, gx + bwid, y0 - 0.38 * cm, f"mês {k + 1}", tam=7, al="c")
        txt(c, 5 * gw + gw * 0.15 + bwid / 2, y0 + hmax * 1200 / 1300 + 0.12 * cm, "1.200", "DVB", 7.2, AZULD[2], "c")
        txt(c, 5 * gw + gw * 0.15 + bwid * 1.5 + 0.06 * cm, y0 + hmax * comp[5] / 1300 + 0.12 * cm, "1.261,62", "DVB", 7.2, CORAL[2], "e")
        lx = W * 0.68
        bloco(c, lx, y0 + 1.25 * cm, W - lx, 1.3 * cm, "Simples (azul)", ["juro só sobre os R$ 10.000: reta"], AZULD)
        bloco(c, lx, y0 - 0.2 * cm, W - lx, 1.3 * cm, "Compostos (laranja)", ["juro sobre juro: curva que acelera"], CORAL)
        # 3) nominal → efetiva
        y3 = 0.2 * cm; b3h = 1.5 * cm; gap = 2.3 * cm; b3w = (W - 2 * gap) / 3
        caixas = [("24% a.a. nominal", ["capitalização mensal", "(é só “de fachada”)"], NEUTRO),
                  ("2% ao mês", ["esta é a taxa efetiva", "do mês"], AZULD), ("26,82% a.a.", ["taxa efetiva do ano", "(maior que 24%)"], CORAL)]
        for i, (t, ls, cor) in enumerate(caixas):
            bloco(c, i * (b3w + gap), y3, b3w, b3h, t, ls, cor, centro=True)
        for i, rot in enumerate(["÷ 12", "(1,02)¹² − 1"]):
            xa = (i + 1) * b3w + i * gap + 0.15 * cm; xb = xa + gap - 0.3 * cm
            seta_livre(c, xa, y3 + b3h / 2, xb, y3 + b3h / 2, TXT2, 1.1)
            txt(c, (xa + xb) / 2, y3 + b3h / 2 + 0.2 * cm, rot, "DVB", 8, NAVY, "c")


# ====================================================================== A05
class SeriesPagamento(_Diagrama):
    """Postecipada × antecipada × perpetuidade na linha do tempo."""
    altura = 8.6 * cm

    def draw(self):
        c = self.canv; h, W = self.h, self.w
        lw = 4.6 * cm; x1 = lw + 0.6 * cm; x2 = W - 0.4 * cm
        linhas = [("Anuidade postecipada", ["1ª parcela no fim do 1º mês", "VP = PMT × [1 − (1+i)⁻ⁿ] ÷ i"], AZULD, range(1, 6), False),
                  ("Anuidade antecipada", ["1ª parcela hoje (mês 0)", "VP = postecipada × (1 + i)"], TEAL, range(0, 5), False),
                  ("Perpetuidade", ["parcelas para sempre", "VP = PMT ÷ i", "crescente: VP = PMT₁ ÷ (i − g)"], CORAL, range(1, 6), True)]
        rh = h / 3
        for r, (tit, ls, cor, pags, inf) in enumerate(linhas):
            yb = h - (r + 1) * rh + 0.25 * cm; yl = yb + 0.55 * cm
            bloco(c, 0, yb, lw, rh - 0.5 * cm, tit, ls, cor, tam=7.3)
            c.setStrokeColor(TXT2); c.setLineWidth(1)
            c.line(x1, yl, x2 - (0.9 * cm if inf else 0), yl)
            if inf: c.setDash(2, 2); c.line(x2 - 0.9 * cm, yl, x2, yl); c.setDash(); txt(c, x2 - 0.1 * cm, yl - 0.45 * cm, "… ∞", "DVB", 8, NAVY, "d")
            n = 6
            for k in range(n):
                xk = x1 + (x2 - x1 - (0.9 * cm if inf else 0.3 * cm)) * k / (n - 1)
                c.setStrokeColor(TXT2); c.line(xk, yl - 0.1 * cm, xk, yl + 0.1 * cm)
                txt(c, xk, yl - 0.42 * cm, str(k), tam=7, al="c")
                if k in pags:
                    seta_livre(c, xk, yl + 0.15 * cm, xk, yl + 1.05 * cm, cor[1], 1.6)
                    if k == min(pags): txt(c, xk + 0.15 * cm, yl + 0.8 * cm, "PMT", "DVB", 7.4, cor[2])
            c.setFillColor(NAVY); c.circle(x1, yl, 0.09 * cm, fill=1, stroke=0)
            txt(c, x1 - 0.15 * cm, yl - 0.1 * cm, "VP", "DVB", 7.4, NAVY, "d")


# ====================================================================== A06
class CurvaNormal(_Diagrama):
    """Faixas de ±1σ, ±2σ e ±3σ na normal e os z mais usados."""
    altura = 7.6 * cm

    def draw(self):
        c = self.canv; h, W = self.h, self.w
        gw = W * 0.6; base = 1.6 * cm; alt = h - 2.4 * cm; cx = gw / 2; esc = gw / 7.2
        f = lambda z: math.exp(-z * z / 2)
        def faixa(a, b, cor):
            p = c.beginPath(); p.moveTo(cx + a * esc, base)
            z = a
            while z <= b + 1e-9: p.lineTo(cx + z * esc, base + alt * f(z)); z += 0.05
            p.lineTo(cx + b * esc, base); p.close(); c.setFillColor(cor); c.drawPath(p, fill=1, stroke=0)
        faixa(-3.5, 3.5, colors.HexColor("#F1EFE8")); faixa(-3, 3, colors.HexColor("#E6F1FB"))
        faixa(-2, 2, colors.HexColor("#B5D4F4")); faixa(-1, 1, colors.HexColor("#85B7EB"))
        p = c.beginPath(); z = -3.5; p.moveTo(cx + z * esc, base + alt * f(z))
        while z <= 3.5: p.lineTo(cx + z * esc, base + alt * f(z)); z += 0.05
        c.setStrokeColor(NAVY); c.setLineWidth(1.2); c.drawPath(p, fill=0, stroke=1)
        c.setStrokeColor(TXT2); c.setLineWidth(0.8); c.line(cx - 3.6 * esc, base, cx + 3.6 * esc, base)
        for k in range(-3, 4):
            c.line(cx + k * esc, base - 0.08 * cm, cx + k * esc, base + 0.08 * cm)
            txt(c, cx + k * esc, base - 0.4 * cm, "média" if k == 0 else f"{k:+d}σ", tam=7, al="c")
        for i, (k, rot) in enumerate(((1, "68%"), (2, "95%"), (3, "99,7%"))):
            yy = base - 0.75 * cm - i * 0.3 * cm
            c.setStrokeColor(AZULD[1]); c.setLineWidth(0.8); c.line(cx - k * esc, yy, cx + k * esc, yy)
            c.line(cx - k * esc, yy, cx - k * esc, yy + 0.1 * cm); c.line(cx + k * esc, yy, cx + k * esc, yy + 0.1 * cm)
            txt(c, cx + k * esc + 0.1 * cm, yy - 0.08 * cm, rot, "DVB", 7, AZULD[2])
        rx = gw + 0.5 * cm; rw = W - rx
        bloco(c, rx, h - 3.3 * cm, rw, 3.1 * cm, "Os z que mais caem", ["1,645 → 90% bicaudal / 95% unicaudal", "1,96 → 95% bicaudal",
              "2,33 → 99% unicaudal", "2,58 → 99% bicaudal", "z = (x − média) ÷ σ"], AZULD, tam=7.4)
        bloco(c, rx, 0.2 * cm, rw, 2.9 * cm, "Forma da distribuição", ["assimetria +: cauda à direita,", "média > mediana (lognormal: preços)",
              "curtose alta (leptocúrtica):", "caudas grossas, mais extremos"], CORAL, tam=7.4)


# ====================================================================== A07
class TesteHipotese(_Diagrama):
    """Regra do p-valor e a matriz dos erros tipo I e II."""
    altura = 7.4 * cm

    def draw(self):
        c = self.canv; h, W = self.h, self.w
        lw = W * 0.46; bw = lw; bh = 1.1 * cm
        bloco(c, 0, h - 1.3 * cm, bw, bh, "Calcule o p-valor do teste", ["e compare com α (ex.: 5%)"], NEUTRO, centro=True)
        seta_livre(c, bw / 2, h - 1.3 * cm, bw / 2, h - 2.15 * cm, TXT2, 1.1)
        bloco(c, bw * 0.12, h - 3.3 * cm, bw * 0.76, bh, "p-valor < α ?", [""], AMBARD, centro=True)
        yb = 0.9 * cm
        bloco(c, 0, yb, bw * 0.47, 1.6 * cm, "Sim: rejeita H₀", ["há evidência de efeito", "ex.: p = 0,03 a 5%"], TEAL, centro=True, tam=7.2)
        bloco(c, bw * 0.53, yb, bw * 0.47, 1.6 * cm, "Não: não rejeita H₀", ["sem evidência suficiente", "ex.: p = 0,08 a 5%"], NEUTRO, centro=True, tam=7.2)
        seta_livre(c, bw * 0.3, h - 3.3 * cm, bw * 0.235, yb + 1.6 * cm, TEAL[1], 1.1)
        seta_livre(c, bw * 0.7, h - 3.3 * cm, bw * 0.765, yb + 1.6 * cm, TXT2, 1.1)
        txt(c, 0, 0.3 * cm, "H₀ normalmente é “não tem efeito” (ex.: β = 0).", tam=7.2)
        # matriz
        mx = lw + 1.0 * cm; mw = W - mx; cw = (mw - 2.6 * cm) / 2; ch = 1.75 * cm; my = 0.6 * cm
        txt(c, mx + 2.6 * cm + cw, my + 2 * ch + 0.75 * cm, "A realidade", "DVB", 8.4, NAVY, "c")
        for j, rot in enumerate(["H₀ verdadeira", "H₀ falsa"]):
            txt(c, mx + 2.6 * cm + j * cw + cw / 2, my + 2 * ch + 0.25 * cm, rot, "DVB", 7.8, NAVY, "c")
        for i, rot in enumerate(["Rejeitei H₀", "Não rejeitei"]):
            txt(c, mx, my + (1 - i) * ch + ch / 2 - 0.1 * cm, rot, "DVB", 7.8, NAVY)
        cel = [[("Erro tipo I", "probabilidade = α", CORAL), ("Acerto", "poder do teste", TEAL)],
               [("Acerto", "", TEAL), ("Erro tipo II", "probabilidade = β", CORAL)]]
        for i in range(2):
            for j in range(2):
                t, s, cor = cel[i][j]
                bloco(c, mx + 2.6 * cm + j * cw + 0.05 * cm, my + (1 - i) * ch + 0.05 * cm, cw - 0.1 * cm, ch - 0.1 * cm, t, [s] if s else [], cor, centro=True, tam=7.2)


# ====================================================================== A08
class CaminhoOrdem(_Diagrama):
    """Do investidor à liquidação em D+2, e a ordem stop."""
    altura = 8.2 * cm

    def draw(self):
        c = self.canv; h, W = self.h, self.w
        n = 4; gap = 0.9 * cm; bw = (W - (n - 1) * gap) / n; bh = 1.6 * cm; yb = h - bh - 0.5 * cm
        cx = [("Investidor", ["decide comprar"], NEUTRO), ("Corretora", ["recebe a ordem:", "mercado, limitada, stop…"], AZULD),
              ("Pregão da B3", ["casa compra com venda", "(o negócio acontece)"], AZULD), ("Câmara da B3", ["contraparte central:", "garante os dois lados"], TEAL)]
        for i, (t, ls, cor) in enumerate(cx):
            bloco(c, i * (bw + gap), yb, bw, bh, t, ls, cor, centro=True, tam=7.2)
            if i: seta_livre(c, i * (bw + gap) - gap + 0.1 * cm, yb + bh / 2, i * (bw + gap) - 0.1 * cm, yb + bh / 2, TXT2, 1.1)
        # liquidação
        ly = yb - 1.6 * cm; lx1, lx2 = 0.4 * cm, W * 0.55
        txt(c, 0, ly + 0.55 * cm, "Liquidação das ações à vista", "DVB", 8.4, NAVY)
        c.setStrokeColor(TXT2); c.setLineWidth(1); c.line(lx1, ly, lx2, ly)
        for k, (rot, sub) in enumerate((("D0", "negócio"), ("D+1", ""), ("D+2", "liquidação"))):
            xk = lx1 + (lx2 - lx1) * k / 2; c.circle(xk, ly, 0.08 * cm, fill=1, stroke=0)
            txt(c, xk, ly - 0.42 * cm, rot, "DVB", 7.6, NAVY, "c"); txt(c, xk, ly - 0.78 * cm, sub, tam=7, al="c")
        bloco(c, lx2 - 3.2 * cm, 0.2 * cm, 3.6 * cm, 1.2 * cm, "Dinheiro ↔ ações", ["trocam de mão em D+2"], TEAL, centro=True, tam=7)
        # stop loss
        sx = W * 0.62; sw = W - sx; sy = 0.3 * cm; sh = ly + 0.5 * cm - sy
        txt(c, sx, sy + sh + 0.05 * cm, "Ordem stop loss (gatilho R$ 18)", "DVB", 8.4, NAVY)
        pts = [(0, 0.85), (0.15, 0.8), (0.3, 0.88), (0.45, 0.66), (0.6, 0.55), (0.72, 0.4), (0.85, 0.3), (1, 0.22)]
        c.setStrokeColor(NAVY); c.setLineWidth(1.2)
        p = c.beginPath(); p.moveTo(sx + pts[0][0] * sw, sy + pts[0][1] * sh)
        for a, b in pts[1:]: p.lineTo(sx + a * sw, sy + b * sh)
        c.drawPath(p, fill=0, stroke=1)
        gy = sy + 0.45 * sh; c.setStrokeColor(CORAL[1]); c.setDash(3, 2); c.line(sx, gy, sx + sw, gy); c.setDash()
        txt(c, sx + sw, gy + 0.12 * cm, "R$ 18: gatilho", "DVB", 7, CORAL[2], "d")
        ix = sx + 0.66 * sw; c.setFillColor(CORAL[1]); c.circle(ix, gy, 0.1 * cm, fill=1, stroke=0)
        txt(c, ix - 0.15 * cm, gy - 0.45 * cm, "tocou: vira ordem de venda", tam=7, cor=CORAL[2], al="d")


# ====================================================================== A09
class OfertaPublica(_Diagrama):
    """Primária × secundária (para onde vai o dinheiro) e quem fica com a sobra em cada regime."""
    altura = 8.4 * cm

    def draw(self):
        c = self.canv; h, W = self.h, self.w
        lw = W * 0.52; bw = 3.2 * cm; bh = 1.3 * cm
        txt(c, 0, h - 0.35 * cm, "Para onde vai o dinheiro", "DVB", 8.8, NAVY)
        bloco(c, 0, h / 2 - bh / 2 - 0.3 * cm, bw, bh + 0.6 * cm, "Investidores", ["compram na", "oferta"], NEUTRO, centro=True, tam=7.2)
        alvos = [(h - 2.4 * cm, "Empresa", ["ações NOVAS: primária", "capital ↑, dilui quem não compra"], TEAL),
                 (0.4 * cm, "Acionistas vendedores", ["ações que já existiam:", "secundária, empresa não recebe"], CORAL)]
        for (y, t, ls, cor) in alvos:
            bloco(c, lw - 4.4 * cm, y, 4.4 * cm, 1.7 * cm, t, ls, cor, centro=True, tam=7)
            seta_livre(c, bw + 0.1 * cm, h / 2, lw - 4.5 * cm, y + 0.85 * cm, cor[1], 1.3)
            txt(c, (bw + lw - 4.4 * cm) / 2 - 0.45 * cm, (h / 2 + y + 0.85 * cm) / 2 - 0.1 * cm, "R$", "DVB", 8, cor[2], "c")
        rx = lw + 0.6 * cm; rw = W - rx
        txt(c, rx, h - 0.35 * cm, "Sobrou ação? Quem fica com ela", "DVB", 8.8, NAVY)
        regs = [("Garantia firme", ["o coordenador compra a sobra:", "a empresa recebe tudo"], TEAL),
                ("Melhores esforços", ["o coordenador só tenta vender:", "a oferta pode sair menor"], AMBARD),
                ("Stand-by", ["o coordenador compra a sobra", "e revende depois no mercado"], AZULD)]
        rh = (h - 1.0 * cm - 0.2 * cm) / 3
        for i, (t, ls, cor) in enumerate(regs):
            bloco(c, rx, h - 0.75 * cm - (i + 1) * rh + 0.1 * cm, rw, rh - 0.2 * cm, t, ls, cor, tam=7.2)


# ====================================================================== A10
class DescobertoSegmentos(_Diagrama):
    """Venda a descoberto com aluguel (passo a passo) e a escada dos segmentos de listagem."""
    altura = 9.0 * cm

    def draw(self):
        c = self.canv; h, W = self.h, self.w
        lw = W * 0.5; bw = 3.5 * cm; bh = 1.2 * cm
        txt(c, 0, h - 0.35 * cm, "Venda a descoberto (aposta na queda)", "DVB", 8.8, NAVY)
        yA = h - 2.0 * cm
        bloco(c, 0, yA, bw, bh, "Doador", ["empresta as ações"], NEUTRO, centro=True, tam=7)
        bloco(c, lw - bw, yA, bw, bh, "Você (tomador)", ["aluga e paga taxa"], AZULD, centro=True, tam=7)
        seta_livre(c, bw + 0.1 * cm, yA + bh / 2, lw - bw - 0.1 * cm, yA + bh / 2, TXT2, 1.1)
        txt(c, lw / 2, yA + bh / 2 + 0.18 * cm, "1. aluga", "DVB", 7.4, NAVY, "c")
        passos = [("2. vende hoje a R$ 30", AZULD), ("3. a ação cai: recompra a R$ 25", TEAL), ("4. devolve as ações ao doador", NEUTRO)]
        for i, (t, cor) in enumerate(passos):
            y = yA - 1.15 * cm - i * 0.95 * cm
            c.setFillColor(cor[0]); c.setStrokeColor(cor[1]); c.setLineWidth(0.7); c.roundRect(0.4 * cm, y, lw - 0.8 * cm, 0.75 * cm, 5, fill=1, stroke=1)
            txt(c, 0.7 * cm, y + 0.27 * cm, t, "DVB", 7.6, cor[2])
        bloco(c, 0, 0.2 * cm, lw, 1.5 * cm, "Resultado", ["caiu: ganha 30 − 25 − taxa do aluguel", "subiu para 40: perde 10 (perda sem limite)"], CORAL, tam=7.2)
        # escada de segmentos
        rx = lw + 0.6 * cm; rw = W - rx
        txt(c, rx, h - 0.35 * cm, "Segmentos de listagem (governança ↑)", "DVB", 8.8, NAVY)
        degs = [("Básico", ["só a lei", "e a CVM"], NEUTRO), ("Nível 1", ["free float", "25%"], AZULD),
                ("Nível 2", ["ON e PN", "tag along", "100% (todas)"], AZULD), ("Novo Merc.", ["só ON", "tag along", "100%"], TEAL)]
        sw = rw / 4; base = 0.2 * cm
        for i, (t, ls, cor) in enumerate(degs):
            hh = 2.0 * cm + i * 1.35 * cm
            fundo, borda, texto = cor
            c.setFillColor(fundo); c.setStrokeColor(borda); c.setLineWidth(0.8); c.roundRect(rx + i * sw, base, sw - 0.08 * cm, hh, 5, fill=1, stroke=1)
            txt(c, rx + i * sw + (sw - 0.08 * cm) / 2, base + hh - 0.45 * cm, t, "DVB", 7.4, texto, "c")
            for k, l in enumerate(ls):
                txt(c, rx + i * sw + (sw - 0.08 * cm) / 2, base + hh - 0.85 * cm - k * 0.32 * cm, l, tam=6.2, cor=texto, al="c")
        txt(c, rx, base + 2.0 * cm + 3 * 1.35 * cm + 0.25 * cm, "Lei das S.A.: tag along de 80%, só ON", tam=7, cor=TXT2)
