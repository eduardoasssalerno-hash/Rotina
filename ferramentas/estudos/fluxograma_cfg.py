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
 ("02 · Economia", "5% · 3 questões", [("A01", "SFN e reguladores", "T"), ("A02", "Taxas e índices: Selic, DI, IPCA", "T"),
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

NAVY = colors.HexColor("#14213D"); TXT2 = colors.HexColor("#5B6475"); LINHA = colors.HexColor("#C9D1DE")
FUNDO = colors.HexColor("#F6F8FB")
# cor do tipo: (forte, clara)
TIPO = {"C": (colors.HexColor("#2F5FA8"), colors.HexColor("#E8F0FB"), "Cálculo"),
        "T": (colors.HexColor("#B07A12"), colors.HexColor("#FBF3E2"), "Teoria"),
        "N": (colors.HexColor("#2C7A4B"), colors.HexColor("#E7F4EC"), "Norma"),
        "S": (colors.HexColor("#C0392B"), colors.HexColor("#FBEAE8"), "Simulado")}
PESO = [5, 10, 15, 15, 15, 10, 5, 5, 15, 10, 10, None]  # peso (%) mostrado na barra de cada coluna

c = canvas.Canvas(SAIDA, pagesize=(W, H))
c.setTitle("Fluxograma das aulas da CFG por segmento da prova")
c.setFillColor(colors.white); c.rect(0, 0, W, H, fill=1, stroke=0)

mx = 1.3 * cm
# título
c.setFillColor(NAVY); c.setFont("DVB", 24); c.drawString(mx, H - 2.0 * cm, "Fluxo de estudo da CFG")
c.setFillColor(TXT2); c.setFont("DV", 11)
c.drawString(mx, H - 2.75 * cm, "43 aulas organizadas pelos segmentos da prova · setas = o que vem antes · "
                                "número da semana no canto de cada aula")
# cartão da prova (canto direito)
bw = 7.2 * cm
c.setFillColor(NAVY); c.roundRect(W - mx - bw, H - 3.0 * cm, bw, 1.75 * cm, 0.35 * cm, fill=1, stroke=0)
c.setFillColor(colors.HexColor("#C9D6EE")); c.setFont("DV", 8.5); c.drawString(W - mx - bw + 0.45 * cm, H - 1.75 * cm, "PROVA")
c.setFillColor(colors.white); c.setFont("DVB", 15); c.drawString(W - mx - bw + 0.45 * cm, H - 2.55 * cm, "Qui, 04/02/2027")
c.setFillColor(colors.HexColor("#C9D6EE")); c.setFont("DV", 8.5); c.drawRightString(W - mx - 0.45 * cm, H - 1.75 * cm, "42 acertos de 60")

gap = 0.38 * cm; n = len(COLUNAS)
cw = (W - 2 * mx - gap * (n - 1)) / n
topo = H - 4.0 * cm
bh, vgap = 2.95 * cm, 0.6 * cm
pos = {}; caixas = []


def quebra(txt, fonte, tam, larg):
    linhas, atual = [], ""
    for w in txt.split():
        t = (atual + " " + w).strip()
        if stringWidth(t, fonte, tam) <= larg: atual = t
        else: linhas.append(atual); atual = w
    linhas.append(atual); return linhas


def cabeca(i, x, nome, sub):
    # nome do segmento + barra fina com o peso
    c.setFillColor(NAVY); fb = 8.6
    while stringWidth(nome, "DVB", fb) > cw: fb -= 0.2
    c.setFont("DVB", fb); c.drawString(x, topo, nome)
    c.setFillColor(TXT2); fs = 7.2
    while stringWidth(sub, "DV", fs) > cw: fs -= 0.2
    c.setFont("DV", fs); c.drawString(x, topo - 0.42 * cm, sub)
    c.setFillColor(colors.HexColor("#E6EAF1")); c.roundRect(x, topo - 0.78 * cm, cw, 0.12 * cm, 0.06 * cm, fill=1, stroke=0)
    if PESO[i]:
        c.setFillColor(NAVY); c.roundRect(x, topo - 0.78 * cm, cw * PESO[i] / 15, 0.12 * cm, 0.06 * cm, fill=1, stroke=0)


for i, (nome, sub, aulas) in enumerate(COLUNAS):
    x = mx + i * (cw + gap)
    NOMES = ["02 Economia", "01 Quantitativos", "05 Mercados I", "05 Mercados II", "05 Mercados III", "06 Carteiras",
             "03 e 04 Empresas", "07 e 08 Investidor", "09 e 10 Alocação", "12 Legislação", "11 Ética", "Simulados"]
    SUBS = ["5% · 3 questões", "10% · 6 questões", "estrutura e ações", "renda fixa e crédito", "derivativos · 15% no total",
            "10% · 6 questões", "relatórios e fin. corp. · 5% + 5%", "comport. e IPS · 5% + 5%", "alocação 15% · tecnologia 5%",
            "10% · 6 questões", "10% · 6 questões", "Rafael Toro"]
    cabeca(i, x, NOMES[i], SUBS[i])
    yb = topo - 1.25 * cm
    for cod, titulo, tipo in aulas:
        base_ = yb - bh
        pos[cod] = (x, base_, cw, bh); caixas.append((x, base_, cod, titulo, tipo))
        yb = base_ - vgap

# setas: curvas suaves cinza, atrás dos cartões
c.setStrokeColor(LINHA); c.setFillColor(LINHA); c.setLineWidth(1.1)


def ponta(x2, y2, ang):
    L = 0.2 * cm; p = c.beginPath(); p.moveTo(x2, y2)
    p.lineTo(x2 - L * cos(ang - 0.5), y2 - L * sin(ang - 0.5)); p.lineTo(x2 - L * cos(ang + 0.5), y2 - L * sin(ang + 0.5))
    p.close(); c.drawPath(p, fill=1, stroke=0)


for a, b in SETAS:
    xa, ya, wa, ha = pos[a]; xb, yb_, wb, hb = pos[b]
    if abs(xa - xb) < 1:
        x1, y1, x2, y2 = xa + wa / 2, ya, xb + wb / 2, yb_ + hb + 0.04 * cm
        c.line(x1, y1, x2, y2); ponta(x2, y2, -3.14159 / 2)
    else:
        x1, y1 = xa + wa, ya + ha / 2; x2, y2 = xb - 0.05 * cm, yb_ + hb / 2
        dx = (x2 - x1) * 0.5
        p = c.beginPath(); p.moveTo(x1, y1); p.curveTo(x1 + dx, y1, x2 - dx, y2, x2, y2); c.drawPath(p, stroke=1, fill=0)
        ponta(x2, y2, 0)

# cartões
for x, base_, cod, titulo, tipo in caixas:
    forte, clara, rot = TIPO[tipo]
    c.setFillColor(colors.HexColor("#E9EDF3")); c.roundRect(x + 0.05 * cm, base_ - 0.07 * cm, cw, bh, 0.25 * cm, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setStrokeColor(colors.HexColor("#DCE2EA")); c.setLineWidth(0.8)
    c.roundRect(x, base_, cw, bh, 0.25 * cm, fill=1, stroke=1)
    # código e semana
    c.setFillColor(forte); c.setFont("DVB", 10.5); c.drawString(x + 0.3 * cm, base_ + bh - 0.6 * cm, cod)
    if tipo != "S":
        sem = f"sem. {SEM[cod]}"
        c.setFillColor(FUNDO); tw = stringWidth(sem, "DV", 7) + 0.3 * cm
        c.roundRect(x + cw - 0.25 * cm - tw, base_ + bh - 0.72 * cm, tw, 0.4 * cm, 0.2 * cm, fill=1, stroke=0)
        c.setFillColor(TXT2); c.setFont("DV", 7); c.drawCentredString(x + cw - 0.25 * cm - tw / 2, base_ + bh - 0.6 * cm, sem)
    # título
    fs = 8.6; larg = cw - 0.55 * cm
    ls = quebra(titulo, "DV", fs, larg)
    while len(ls) > 3 or any(stringWidth(l, "DV", fs) > larg for l in ls):
        fs -= 0.3; ls = quebra(titulo, "DV", fs, larg)
    c.setFillColor(NAVY); c.setFont("DV", fs)
    for k, l in enumerate(ls): c.drawString(x + 0.3 * cm, base_ + bh - 1.15 * cm - k * fs * 1.22, l)
    # etiqueta do tipo
    tw = stringWidth(rot, "DVB", 6.6) + 0.36 * cm
    c.setFillColor(clara); c.roundRect(x + 0.3 * cm, base_ + 0.22 * cm, tw, 0.42 * cm, 0.21 * cm, fill=1, stroke=0)
    c.setFillColor(forte); c.setFont("DVB", 6.6); c.drawString(x + 0.48 * cm, base_ + 0.36 * cm, rot)

# legenda
ly = 1.15 * cm; lx = mx
c.setFillColor(TXT2); c.setFont("DVB", 8.5); c.drawString(lx, ly, "TIPOS"); lx += 1.3 * cm
for t in "CTNS":
    forte, clara, rot = TIPO[t]; tw = stringWidth(rot, "DVB", 8) + 0.5 * cm
    c.setFillColor(clara); c.roundRect(lx, ly - 0.15 * cm, tw, 0.52 * cm, 0.26 * cm, fill=1, stroke=0)
    c.setFillColor(forte); c.setFont("DVB", 8); c.drawString(lx + 0.25 * cm, ly, rot); lx += tw + 0.3 * cm
lx += 0.6 * cm
c.setStrokeColor(LINHA); c.setFillColor(LINHA); c.setLineWidth(1.1); c.line(lx, ly + 0.1 * cm, lx + 1.1 * cm, ly + 0.1 * cm)
ponta(lx + 1.1 * cm, ly + 0.1 * cm, 0)
c.setFillColor(TXT2); c.setFont("DV", 8); c.drawString(lx + 1.4 * cm, ly, "pré-requisito")
lx += 3.6 * cm
c.setFillColor(NAVY); c.roundRect(lx, ly + 0.04 * cm, 1.4 * cm, 0.12 * cm, 0.06 * cm, fill=1, stroke=0)
c.setFillColor(TXT2); c.drawString(lx + 1.65 * cm, ly, "barra sob o segmento = peso na prova (cheia = 15%)")
c.drawRightString(W - mx, ly, "Semanas: 1 = 07/12 · 2 = 14/12 · 3 = 21/12 · 4 = 28/12 · 5 = 04/01 · 6 = 11/01 · 7 = 18/01")
c.showPage(); c.save()
print(SAIDA)
