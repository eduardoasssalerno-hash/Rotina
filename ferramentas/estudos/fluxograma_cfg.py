#!/usr/bin/env python3
"""Fluxograma das 43 aulas da CFG por segmento (módulo) da prova, no estilo do fluxo da matriz curricular do CAECO/UFG:
colunas = segmentos, caixas = aulas (código, semana, título), cor = tipo (cálculo, teoria, norma), setas = pré-requisitos.
Uso (na raiz do repositório): python3 ferramentas/estudos/fluxograma_cfg.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base  # noqa: F401 (fontes DejaVu)
from math import atan2, cos, sin
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A3, landscape
from reportlab.pdfbase.pdfmetrics import stringWidth

SAIDA = "public/arquivos/Fluxograma_CFG.pdf"
W, H = landscape(A3)
MARROM = colors.HexColor("#6B3E1E"); MARROM2 = colors.HexColor("#A9643A"); CREME = colors.HexColor("#FBF4EA")
AZUL = colors.HexColor("#2E3192"); OURO = colors.HexColor("#8A6A12"); VERDE = colors.HexColor("#14632C")
VERM = colors.HexColor("#D62828"); CINZA = colors.HexColor("#5B6475"); PRETO = colors.HexColor("#1B1B1B")
COR = {"C": AZUL, "T": OURO, "N": VERDE, "S": VERM}

# semana em que cada aula acontece (plano v2, prova em 04/02/2027)
SEM = {}
for sem, (a, b) in {1: (1, 10), 2: (11, 16), 3: (17, 20), 4: (21, 26), 5: (27, 34), 6: (35, 42), 7: (43, 43)}.items():
    for n in range(a, b + 1): SEM[f"A{n:02d}"] = sem

COLUNAS = [
 ("02 · ECONOMIA", "5% · 3 questões", [("A01", "SFN e reguladores", "T"), ("A02", "Taxas e índices: Selic, DI, IPCA", "T"),
                                       ("A03", "Câmbio, política fiscal e micro", "T")]),
 ("01 · QUANTITATIVOS", "10% · 6 questões", [("A04", "Juros e taxas equivalentes", "C"), ("A05", "Anuidades e perpetuidades", "C"),
                                             ("A06", "Estatística de carteiras", "C"), ("A07", "Inferência e regressão", "C")]),
 ("05 · MERCADOS I", "15% · 9 questões", [("A08", "Primário, secundário, bolsa e balcão", "T"), ("A09", "Ofertas públicas", "T"),
                                         ("A10", "Operações na B3 e segmentos", "T"), ("A11", "Índices de mercado", "N"),
                                         ("A12", "Ações, ADR, BDR e DuPont", "C")]),
 ("05 · MERCADOS II", "renda fixa e crédito", [("A13", "Precificação de renda fixa", "C"), ("A14", "Títulos públicos", "C"),
                                             ("A15", "Títulos privados", "T"), ("A16", "Crédito e ratings", "T")]),
 ("05 · MERCADOS III", "derivativos e outros", [("A17", "Termo e futuro", "C"), ("A18", "Opções: payoff e lucro", "C"),
                                                    ("A19", "Estratégias, Black-Scholes e gregas", "C"),
                                                    ("A20", "Swaps, alternativos e best execution", "T")]),
 ("06 · CARTEIRAS", "10% · 6 questões", [("A21", "Utilidade e aversão a risco", "T"), ("A22", "Fronteira eficiente", "C"),
                                         ("A23", "CML, beta e risco sistemático", "C"), ("A24", "CAPM, APT e fatores", "C"),
                                         ("A25", "Valuation: DDM, FCF e múltiplos", "C")]),
 ("03 · RELATÓRIOS", "04 · FINANÇAS CORP.", [("A26", "Demonstrações financeiras", "T"), ("A27", "Indicadores e fraudes", "C"),
                                             ("A28", "VPL, TIR e WACC", "C"), ("A29", "Proventos e governança", "T")]),
 ("07 · COMPORT.", "08 · IPS", [("A30", "Finanças comportamentais", "T"), ("A31", "IPS do investidor individual", "T"),
                               ("A32", "IPS institucional e previdência", "T")]),
 ("09 · ALOCAÇÃO", "10 · TECNOLOGIA", [("A33", "Gestão ativa, passiva e alocação", "T"), ("A34", "Bloco ESG completo", "N"),
                                       ("A35", "Fintechs, blockchain e Open Finance", "T")]),
 ("12 · LEGISLAÇÃO", "10% · 6 questões", [("A36", "Lei 6.385 e crimes (RCVM 62)", "N"), ("A37", "Fundos: RCVM 175 (1)", "N"),
                                          ("A38", "RCVM 175 (2) e RCVM 21", "N"), ("A39", "RCVM 160, RCVM 30 e EFPC", "N"),
                                          ("A40", "PLD, compliance e tributação", "N")]),
 ("11 · ÉTICA", "10% · 6 questões", [("A41", "Ética e regras de certificação", "N"), ("A42", "Códigos ANBIMA: ofertas e gestão", "N"),
                                     ("A43", "Regras, FIF e serviços qualificados", "N")]),
 ("SIMULADOS", "Rafael Toro", [("T01", "Sábados: questões dos módulos já vistos", "S"), ("Toro 02", "Sáb 23/01 · ≥ 40", "S"),
                                ("Toro 03", "Qua 27/01 · ≥ 42", "S"), ("Toro 04", "Sáb 30/01 · ≥ 44", "S"),
                                ("Toro 05", "Seg 01/02 · ≥ 46", "S"), ("PROVA", "Quinta, 04/02/2027", "S")]),
]
# pesos dos módulos 09/10 etc. ficam no subtítulo; setas = o que precisa vir antes
SETAS = [("A01", "A08"), ("A02", "A13"), ("A04", "A05"), ("A04", "A13"), ("A05", "A25"), ("A06", "A22"),
         ("A13", "A14"), ("A13", "A17"), ("A17", "A18"), ("A18", "A19"), ("A21", "A31"), ("A22", "A23"),
         ("A23", "A24"), ("A24", "A28"), ("A26", "A27"), ("A30", "A31"), ("A31", "A33"), ("A09", "A39"),
         ("A37", "A38"), ("A38", "A42"), ("A15", "A34")]

c = canvas.Canvas(SAIDA, pagesize=(W, H))
c.setTitle("Fluxograma das aulas da CFG por segmento da prova")
c.setFillColor(CREME); c.rect(0, 0, W, H, fill=1, stroke=0)
# padrão leve de hexágonos, como no fluxo do CAECO
c.setStrokeColor(colors.HexColor("#EFE2D0")); c.setLineWidth(0.4)
r = 0.55 * cm
y = 0
while y < H + r:
    x = 0 if int(y / (r * 1.5)) % 2 == 0 else r * 0.866
    while x < W + r:
        pts = [(x + r * cos(a), y + r * sin(a)) for a in [i * 3.14159 / 3 + 3.14159 / 6 for i in range(6)]]
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.drawPath(p, stroke=1, fill=0)
        x += r * 1.732
    y += r * 1.5

# título
c.setFillColor(MARROM); c.roundRect(6.5 * cm, H - 3.3 * cm, W - 13 * cm, 2.4 * cm, 0.8 * cm, fill=1, stroke=0)
c.setFillColor(colors.white); c.setFont("DVB", 17)
c.drawCentredString(W / 2, H - 1.9 * cm, "FLUXO DE ESTUDO DA CFG ANBIMA · 43 AULAS POR SEGMENTO DA PROVA")
c.setFont("DV", 11)
c.drawCentredString(W / 2, H - 2.7 * cm, "Programa Detalhado vigente desde 30/07/2026 · prova alvo: quinta, 04/02/2027 · "
                                         "60 questões, 42 acertos para passar")
# selo
c.saveState(); c.translate(2.9 * cm, H - 2.0 * cm); c.rotate(18)
c.setFillColor(VERM); c.roundRect(-2.2 * cm, -0.75 * cm, 4.4 * cm, 1.5 * cm, 0.3 * cm, fill=1, stroke=0)
c.setFillColor(colors.white); c.setFont("DVB", 11); c.drawCentredString(0, 0.12 * cm, "PROVA EM")
c.drawCentredString(0, -0.42 * cm, "04/02/2027"); c.restoreState()

# colunas
mx = 1.0 * cm; gap = 0.32 * cm; n = len(COLUNAS)
cw = (W - 2 * mx - gap * (n - 1)) / n
topo_banner = H - 4.1 * cm
bh_head, bh_body, vgap = 0.75 * cm, 2.1 * cm, 0.62 * cm
pos = {}
caixas = []


def quebra(txt, fonte, tam, larg):
    linhas, atual = [], ""
    for w in txt.split():
        t = (atual + " " + w).strip()
        if stringWidth(t, fonte, tam) <= larg: atual = t
        else: linhas.append(atual); atual = w
    linhas.append(atual); return linhas


for i, (nome, sub, aulas) in enumerate(COLUNAS):
    x = mx + i * (cw + gap)
    # faixa (banner) do segmento
    c.setFillColor(MARROM2)
    p = c.beginPath(); y0 = topo_banner
    p.moveTo(x - 0.1 * cm, y0); p.lineTo(x + cw + 0.1 * cm, y0); p.lineTo(x + cw - 0.15 * cm, y0 - 0.6 * cm)
    p.lineTo(x + cw + 0.1 * cm, y0 - 1.2 * cm); p.lineTo(x - 0.1 * cm, y0 - 1.2 * cm); p.lineTo(x + 0.15 * cm, y0 - 0.6 * cm)
    p.close(); c.drawPath(p, fill=1, stroke=0)
    c.setFillColor(colors.white); fb = 8.3
    while stringWidth(nome, "DVB", fb) > cw - 0.3 * cm: fb -= 0.2
    c.setFont("DVB", fb); c.drawCentredString(x + cw / 2, y0 - 0.5 * cm, nome)
    fsb = 6.8
    while stringWidth(sub, "DV", fsb) > cw - 0.3 * cm: fsb -= 0.2
    c.setFont("DV", fsb); c.drawCentredString(x + cw / 2, y0 - 0.95 * cm, sub)
    yb = y0 - 1.75 * cm
    for cod, titulo, tipo in aulas:
        top = yb; base_ = top - bh_head - bh_body
        pos[cod] = (x, base_, cw, bh_head + bh_body)
        caixas.append((x, top, base_, cod, titulo, tipo))
        yb = base_ - vgap


def desenha_caixa(x, top, base_, cod, titulo, tipo):
    if True:
        c.setFillColor(colors.HexColor("#00000022")); c.rect(x + 0.08 * cm, base_ - 0.08 * cm, cw, bh_head + bh_body, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setStrokeColor(PRETO); c.setLineWidth(1.1)
        c.rect(x, base_, cw, bh_head + bh_body, fill=1, stroke=1)
        c.setFillColor(COR[tipo]); c.rect(x, top - bh_head, cw, bh_head, fill=1, stroke=1)
        c.setFillColor(colors.white); c.setFont("DVB", 9.2)
        cab = cod if tipo == "S" else f"{cod} · semana {SEM[cod]}"
        c.drawCentredString(x + cw / 2, top - bh_head + 0.24 * cm, cab)
        c.setFillColor(PRETO); fs = 8.8
        ls = quebra(titulo.upper(), "DVB", fs, cw - 0.3 * cm)
        while len(ls) > 4 or any(stringWidth(l, "DVB", fs) > cw - 0.2 * cm for l in ls):
            fs -= 0.3; ls = quebra(titulo.upper(), "DVB", fs, cw - 0.3 * cm)
        c.setFont("DVB", fs)
        meio = base_ + bh_body / 2 + len(ls) * fs * 1.2 / 2 - fs * 0.95
        for k, l in enumerate(ls): c.drawCentredString(x + cw / 2, meio - k * fs * 1.2, l)

# setas de pré-requisito
c.setStrokeColor(VERM); c.setFillColor(VERM); c.setLineWidth(1.3)


def seta(x1, y1, x2, y2):
    c.line(x1, y1, x2, y2)
    ang = atan2(y2 - y1, x2 - x1); L = 0.25 * cm
    p = c.beginPath(); p.moveTo(x2, y2)
    p.lineTo(x2 - L * cos(ang - 0.45), y2 - L * sin(ang - 0.45)); p.lineTo(x2 - L * cos(ang + 0.45), y2 - L * sin(ang + 0.45))
    p.close(); c.drawPath(p, fill=1, stroke=0)


for a, b in SETAS:
    xa, ya, wa, ha = pos[a]; xb, yb_, wb, hb = pos[b]
    if abs(xa - xb) < 1:  # mesma coluna: seta para baixo, entre as caixas
        seta(xa + wa / 2, ya, xb + wb / 2, yb_ + hb + 0.03 * cm)
    else:
        seta(xa + wa, ya + ha * 0.4, xb - 0.03 * cm, yb_ + hb * 0.4)

for cx in caixas: desenha_caixa(*cx)

# legenda e notas no rodapé
ly = 1.2 * cm
c.setFillColor(colors.white); c.setStrokeColor(PRETO); c.setLineWidth(0.8)
c.roundRect(mx, ly - 0.45 * cm, 23.5 * cm, 1.5 * cm, 0.2 * cm, fill=1, stroke=1)
c.setFillColor(MARROM); c.setFont("DVB", 10); c.drawString(mx + 0.35 * cm, ly + 0.3 * cm, "LEGENDA:")
lx = mx + 2.5 * cm
for cor, txt in [(AZUL, "CÁLCULO"), (OURO, "TEORIA / CONCEITO"), (VERDE, "NORMA (DECORAR)"), (VERM, "SIMULADO E PROVA")]:
    c.setFillColor(cor); c.rect(lx, ly + 0.15 * cm, 0.55 * cm, 0.55 * cm, fill=1, stroke=0)
    c.setFillColor(PRETO); c.setFont("DVB", 9); c.drawString(lx + 0.75 * cm, ly + 0.3 * cm, txt)
    lx += stringWidth(txt, "DVB", 9) + 1.7 * cm
c.setStrokeColor(VERM); c.setFillColor(VERM); seta(mx + 0.4 * cm, ly - 0.15 * cm, mx + 1.6 * cm, ly - 0.15 * cm)
c.setFillColor(PRETO); c.setFont("DV", 8.2)
c.drawString(mx + 1.9 * cm, ly - 0.25 * cm, "As setas mostram o que precisa vir antes (pré-requisito). "
             "A semana em cada caixa segue o cronograma do plano.")
c.setFillColor(MARROM); c.roundRect(W - mx - 14.5 * cm, ly - 0.45 * cm, 14.5 * cm, 1.5 * cm, 0.2 * cm, fill=1, stroke=0)
c.setFillColor(colors.white); c.setFont("DVB", 9)
c.drawString(W - mx - 14.2 * cm, ly + 0.3 * cm, "Pesos: 05 e 09 = 15% cada · 01, 06, 11 e 12 = 10% cada · demais = 5% cada")
c.setFont("DV", 8.2)
c.drawString(W - mx - 14.2 * cm, ly - 0.25 * cm, "Semanas: 1 = 07/12 · 2 = 14/12 · 3 = 21/12 · 4 = 28/12 · 5 = 04/01 · 6 = 11/01 · 7 = 18/01")
c.showPage(); c.save()
print(SAIDA)
