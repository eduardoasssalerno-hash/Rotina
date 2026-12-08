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
