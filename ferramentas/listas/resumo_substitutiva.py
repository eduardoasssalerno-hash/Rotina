#!/usr/bin/env python3
"""Resumo para a prova substitutiva de Micro II (Listas 1 e 2): cada tipo de questão com
como reconhecer, receita e um exemplo da lista. Uso: python3 ferramentas/listas/resumo_substitutiva.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base
from base import *  # noqa
from reportlab.platypus import SimpleDocTemplate
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm

SAIDA = "public/arquivos/Resumo_Substitutiva_Micro_II.pdf"
story = base.story


def M(n, nome, reconhecer, receita, exemplo, pegadinha=None):
    from reportlab.platypus import Table, TableStyle, KeepTogether, Paragraph, Spacer
    from reportlab.lib import colors
    rows = [["<b>Como reconhecer</b>", reconhecer], ["<b>Receita</b>", receita], ["<b>Exemplo da lista</b>", exemplo]]
    if pegadinha:
        rows.append(["<b>Pegadinha</b>", pegadinha])
    t = Table([[Paragraph(a, quad), Paragraph(b, quad)] for a, b in rows], colWidths=[3.4 * cm, 13.6 * cm])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#999999")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E8EEF5")),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    story.append(KeepTogether([Paragraph(f"{n}. {nome}", ah), t, Spacer(1, 8)]))


P("Resumo para a substitutiva de Micro II", atit)
P("Listas 1 (custos e oferta) e 2 (monopólio) · cada tipo de questão em uma ficha", asub)
CALL("<b>Como usar:</b> leia a ficha, tampe o exemplo e refaça a conta sozinho. Se travar, olhe só a receita. "
     "No fim, revise as frases de V ou F e a cola de fórmulas da última página.")

P("PARTE A · CUSTOS E OFERTA (LISTA 1)", ah)

M(1, "Curvas de custo a partir de c(y)",
  "Dão c(y) e pedem CMg, CMe, CVMe, CFMe, o mínimo do custo médio ou se deve produzir mais ou menos (Q2, Q8, Q13a, Q14a).",
  "Separe a parte que não tem y (custo fixo, CF) do resto (custo variável, CV).<br/>"
  "CMg = derivada de c(y) · CVMe = CV/y · CFMe = CF/y · CMe = c(y)/y.<br/>"
  "<b>Mínimo do CMe:</b> CMg = CMe (ou derive o CMe e iguale a zero). Antes do mínimo, aumentar a produção reduz o CMe.",
  "Q2: c = y² + 10y + 100 → CMe = y + 10 + 100/y. Mínimo: 1 − 100/y² = 0 → <b>y = 10</b>, CMe = <b>30</b>. "
  "Em y = 4, CMe = 4 + 10 + 25 = 39 &gt; 30 → deve <b>aumentar</b> a produção.",
  "O CFMe sempre cai quando y aumenta. O CMg corta o CMe e o CVMe nos seus mínimos.")

M(2, "Oferta da firma competitiva e preço de encerramento",
  "Pedem a curva de oferta, quanto a firma produz a um preço dado ou \"a que preço ela para de produzir\" (Q3a, Q7a, Q9, Q10, Q12, Q13b).",
  "1) <b>p = CMg</b> e isole y: essa é a oferta.<br/>"
  "2) <b>Curto prazo:</b> só vale acima do mínimo do CVMe (preço de encerramento). Abaixo dele, y = 0.<br/>"
  "3) <b>Longo prazo</b> (não há custo fixo): só vale acima do mínimo do CMe.",
  "Q7: C = 8y² + 20y + 800 → CMg = 16y + 20; CVMe = 8y + 20 (mínimo 20). Oferta: <b>y = (p − 20)/16 para p ≥ 20</b>.<br/>"
  "Q10: CVMe = y² − 8y + 30 → mínimo em y = 4 → <b>p = 14</b> (preço de encerramento).",
  "Com prejuízo, a firma ainda produz no curto prazo se p ≥ mín CVMe, porque perde menos do que fechando (perderia o CF).")

M(3, "Lucro e excedente do produtor",
  "Pedem lucro, π(p) ou excedente do produtor (EP) (Q3b, Q7b-c, Q8, Q13c).",
  "<b>Lucro</b> = p·y − c(y) (com o custo fixo).<br/>"
  "<b>EP</b> = p·y − CV(y) (sem o custo fixo) = área entre o preço e a curva de CMg.<br/>"
  "π(p): ache y(p) pela oferta e coloque no lucro.",
  "Q3: CMg = 3 + 2y, p = 9 → y = 3; EP = triângulo ½·3·(9 − 3) = <b>9</b>.<br/>"
  "Q13: c = 4y² + 400, p = 100 → y = 12,5; lucro = 1250 − 1025 = <b>225</b>; EP = 1250 − 625 = <b>625</b>.<br/>"
  "Q7c: p = 100 → y = 5; π = (p − 20)²/32 − 800 = <b>−600</b> (prejuízo, mas produz).",
  "Lucro e EP só são iguais quando não há custo fixo. EP = lucro + CF.")

M(4, "Longo prazo, livre entrada e oferta da indústria",
  "Falam de livre entrada, lucro zero, \"preço mínimo de longo prazo\" ou de n firmas iguais (Q7d, Q13d, Q14c-d).",
  "1) Livre entrada → lucro zero → <b>p = mínimo do CMe</b>.<br/>"
  "2) <b>Oferta da indústria</b> = n × oferta de uma firma (some na horizontal, em quantidades).<br/>"
  "3) Equilíbrio: oferta da indústria = demanda → acha p; depois y de cada firma.",
  "Q13d: CMe = 4y + 400/y → mínimo em y = 10 → <b>p = 80</b>, lucro zero.<br/>"
  "Q14c: c = y² + F → oferta y = p/2; 100 firmas → S = 50p; D = 102 − p → 51p = 102 → <b>p = 2</b>, y = 1 cada. "
  "Q14d: lucro zero → 2·1 − 1 − F = 0 → <b>F = 1</b>.",
  "No longo prazo a firma produz no fundo do CMe, e não no fundo do CVMe.")

M(5, "Demanda condicionada de fatores e função custo (Cobb-Douglas)",
  "Dão f(x1, x2) e os preços w1, w2; pedem demandas condicionadas, função custo, custo de curto prazo com fator fixo ou economias de escala (Q4, Q5, Q6).",
  "1) Custo mínimo: <b>TMST = w1/w2</b>. Na Cobb-Douglas x1ᵃx2ᵇ: (a·x2)/(b·x1) = w1/w2 → escreva x2 em função de x1.<br/>"
  "2) Coloque na função de produção e isole x1(y) e x2(y): são as demandas condicionadas.<br/>"
  "3) Custo: c(y) = w1·x1(y) + w2·x2(y).<br/>"
  "4) <b>Curto prazo:</b> fixe x2 = x̄2, isole x1 de y = f(x1, x̄2) e some w2·x̄2 como custo fixo.<br/>"
  "5) <b>Escala:</b> a + b = 1 retornos constantes (CMe constante, sem economias); a + b &gt; 1 economias; a + b &lt; 1 deseconomias.",
  "Q5: f = x1^0,5·x2^0,5, w1 = 20, w2 = 5 → x2/x1 = 4 → x2 = 4x1; y = 2x1 → <b>x1 = y/2, x2 = 2y</b>; "
  "<b>c(y) = 20y</b>. Para y = 100: x1 = 50, x2 = 200, custo 2000. Com x2 = 10: y = √(10·x1) → x1 = y²/10 → <b>c(y) = 2y² + 50</b>.",
  "Q6: o custo de longo prazo é o \"envelope\" dos custos de curto prazo: para cada y, escolhe-se o fator fixo que dá o menor custo.")

AH("V ou F da Lista 1 (questão 1)")
UL(["Lucro máximo é onde <b>RMg = CMg</b> (ou p = CMg na concorrência), não no menor CMg. a) F",
    "Lucro máximo = maior distância de RT acima de CT. b) V",
    "Se CMg &gt; RMg, deve <b>reduzir</b> a produção. c) F · Se RMg &gt; CMg, deve <b>aumentar</b>. j) F",
    "CMe caindo → CMg abaixo do CMe. d) V · CMg corta o CMe no mínimo dele. i) V",
    "O CFMe <b>sempre</b> cai quando a produção aumenta. e) F · O CF não muda com y no curto prazo. h) F",
    "CFMe → 0 faz o CMe se aproximar do CVMe. f) V · Na concorrência, lucro máximo em p = CMg. g) V"])

P("PARTE B · MONOPÓLIO (LISTA 2)", ah)

M(6, "Monopólio básico: RMg = CMg, eficiência e peso morto",
  "Dão a demanda e o custo de um monopolista; pedem preço, quantidade, lucro, excedente do consumidor, ponto eficiente ou peso morto (Q3, Q4, Q11, Q15a-c).",
  "1) Escreva a demanda com o P isolado: P = a − bQ. Então <b>RMg = a − 2bQ</b> (mesmo intercepto, inclinação dobrada).<br/>"
  "2) <b>RMg = CMg</b> → Q do monopólio; o <b>preço sai da demanda</b>.<br/>"
  "3) Eficiente: <b>P = CMg</b>.<br/>"
  "4) Peso morto = triângulo entre a demanda e o CMg, entre o Q do monopólio e o Q eficiente.<br/>"
  "5) Excedente do consumidor = ½·Q·(a − P). Discriminação perfeita (1º grau): Q eficiente, <b>peso morto zero</b>.",
  "Q3: P = 100 − 2y, CMg = 20 → RMg = 100 − 4y = 20 → <b>y = 20, P = 60</b>. Eficiente: P = 20, y = 40. "
  "Peso morto = ½·20·40 = <b>400</b>.<br/>"
  "Q4: some as 100 demandas: Q = 1000 − 100p → p = 10 − Q/100; RMg = 10 − Q/50 = 2 → <b>Q = 400, p = 6</b>, lucro 1100.<br/>"
  "Q15: CMg = −5 + 2Q; RMg = 55 − 4Q → <b>Q = 10, P = 35</b>, lucro 200, EC 100; concorrência Q = 15, P = 25; peso morto <b>50</b>.",
  "Com n consumidores iguais, some as demandas em Q (horizontal) antes de calcular a RMg.")

M(7, "Markup, elasticidade e índice de Lerner",
  "Aparecem elasticidade (ε), markup, \"poder de monopólio\" ou índice de Lerner (Q2c-d, Q5, Q8, Q9, Q11c, Q19).",
  "<b>RMg = P(1 − 1/|ε|)</b>. Com RMg = CMg: <b>P = CMg / (1 − 1/|ε|) = CMg·|ε|/(|ε| − 1)</b>.<br/>"
  "<b>Lerner</b> = (P − CMg)/P = 1/|ε|. Quanto mais elástica a demanda, menor o poder de monopólio.<br/>"
  "O monopolista nunca opera onde |ε| ≤ 1 (ali RMg ≤ 0).<br/>"
  "Demanda y = A·p^(−ε): a elasticidade é constante e igual a −ε.",
  "Q8: |ε| = 2, CMg = 20 → P = 20·2/1 = <b>40</b>; CMg sobe 25% (25) → P = 50: <b>sobe 25% também</b>.<br/>"
  "Q9: P = 40, |ε| = 2 → CMg = 40·(1 − ½) = <b>20</b>; markup = 50%; lucro = (40 − 15)·800 = <b>20.000</b> (o custo fixo já está no custo médio).<br/>"
  "Q11: P = 11 − Q, CMg = 6 → Q = 2,5, P = 8,5, lucro 6,25 (mil); Lerner = 2,5/8,5 = <b>0,29</b>.",
  "Na 2c, a fórmula do markup usa o <b>custo marginal</b>, não o custo total c(q): por isso é F.")

M(8, "Imposto por unidade",
  "Imposto t sobre cada unidade, na concorrência (Q10) ou no monopólio (Q12 a Q14).",
  "<b>Concorrência:</b> o produtor recebe Pp = Pc − t. Troque P por (Pc − t) na oferta e iguale à demanda.<br/>"
  "<b>Monopólio, demanda linear</b> e CMg constante: P = (a + CMg)/2 → o preço sobe <b>metade do imposto</b>.<br/>"
  "<b>Monopólio, elasticidade constante:</b> P = CMg·|ε|/(|ε| − 1) → o preço sobe <b>t·|ε|/(|ε| − 1)</b>, mais que o imposto.",
  "Q12 (linear): t = 6 → preço sobe <b>3</b>. Q13 (|ε| = 3): sobe 6·3/2 = <b>9</b>. Q14 (|ε| = 2): sobe 6·2 = <b>12</b>.<br/>"
  "Q10: 100 − 35Pc = 10 + 25(Pc − 10) → Pc = 5,67 e Pp = −4,33 → a quantidade daria negativa: o imposto <b>acaba com o mercado (Q = 0)</b>.",
  "Na Q10, confira se o preço do produtor e a quantidade fazem sentido (não podem ser negativos).")

M(9, "Preço máximo (teto) no monopólio",
  "O governo fixa um preço máximo para o monopolista (Q15d-f).",
  "Abaixo do teto, o monopolista vira \"tomador de preço\": a RMg passa a ser o próprio teto.<br/>"
  "1) Ache Q de oferta: <b>teto = CMg</b>. 2) Ache Q de demanda no teto. 3) Vende o <b>menor</b> dos dois.<br/>"
  "4) O melhor teto é onde demanda = CMg (Q eficiente): peso morto zero.",
  "Q15 (CMg = −5 + 2Q, P = 55 − 2Q): teto 27 → CMg dá 16, demanda dá 14 → <b>Q = 14</b>, lucro 152, EC 196, peso morto 2. "
  "Teto 23 → CMg dá <b>Q = 14</b>, lucro 96, peso morto 2. Teto 12 → <b>Q = 8,5</b>, lucro −27,75, peso morto 84,5.",
  "Teto muito baixo reduz a quantidade (pela oferta) e pode dar prejuízo à empresa.")

M(10, "Discriminação de 3º grau × preço único",
  "Dois mercados com demandas diferentes e um só custo (Q16, Q17, Q18).",
  "<b>Discriminando:</b> RMg1 = RMg2 = CMg (com CMg constante, cada mercado: RMg = CMg). Preço de cada um pela sua demanda.<br/>"
  "<b>Preço único:</b> some as demandas em Q (cuidado com a \"quebra\" onde um mercado sai), calcule a RMg da soma e faça RMg = CMg.<br/>"
  "Preço maior no mercado <b>menos elástico</b>. Com CMg crescente (c = q²), use CMg(Q1 + Q2).",
  "Q16: RMg1 = 15 − 2Q1 = 3 → Q1 = 6, P1 = 9; RMg2 = 25 − 4Q2 = 3 → Q2 = 5,5, P2 = 14; <b>lucro 91,5</b>. "
  "Preço único: Q = 27,5 − 1,5P → RMg = 18,33 − 1,33Q = 3 → Q = 11,5, <b>P ≈ 10,67</b>, lucro ≈ 83,2.<br/>"
  "Q18: 200 − 2q1 = 220 − 2q2 = 2(q1 + q2) → <b>q1 = 30, q2 = 40</b>; p1 = 170, p2 = 180; lucro 7400. "
  "Preço único: p = 175, lucro 7350 → multa que impede a discriminação: <b>F &gt; 50</b>.",
  "Na Q17, a quantidade total é a mesma com ou sem discriminação (15); o que muda é a divisão entre os mercados.")

M(11, "Teoria: poder de mercado e competição monopolística",
  "Perguntas discursivas (Q1, Q5, Q6, Q7, Q20 a Q22).",
  "<b>Sem curva de oferta (Q6):</b> o monopolista escolhe P e Q juntos, conforme a demanda; o mesmo Q pode ter preços diferentes.<br/>"
  "<b>Poder de mercado sem ser o único (Q7):</b> produto diferenciado, demanda pouco elástica, barreiras (patente, insumo, rede) ou condutas.<br/>"
  "<b>Competição monopolística:</b> curto prazo RMg = CMg, com lucro; livre entrada → no longo prazo <b>P = CMe &gt; CMg</b>, lucro zero, "
  "ainda com poder de mercado (capacidade ociosa).<br/>"
  "<b>Q1 (CMg &gt; RMg):</b> reduzir Q → o preço sobe; no ótimo a demanda é elástica (RMg &gt; 0). Custo fixo não muda o Q ótimo, só o lucro.",
  "Q21: a) F (não há barreiras) · b) V · c) V · d) V · e) V.<br/>"
  "Q22: na concorrência perfeita a firma vê demanda horizontal (P = RMg); na monopolística vê demanda inclinada (RMg &lt; P).")

AH("V ou F da Lista 2 (questão 2)")
UL(["a) F: na concorrência a firma é tomadora de preço; a demanda dela é horizontal e RMg = P.",
    "b) F: só a discriminação de 1º grau elimina o peso morto; a de 3º grau pode aumentar ou diminuir o bem-estar.",
    "c) F: o markup é sobre o <b>custo marginal</b>, não sobre o custo total.",
    "d) F: o monopolista opera na parte <b>elástica</b> da demanda."])

AH("Cola de fórmulas")
T([["Fórmula", "Quando usar"],
   ["CMg = c'(y) · CMe = c/y · CVMe = CV/y", "Toda questão de custos"],
   ["mín CMe: CMg = CMe", "Escala eficiente, preço de longo prazo"],
   ["Oferta: p = CMg, acima do mín CVMe", "Firma competitiva no curto prazo"],
   ["EP = p·y − CV · Lucro = p·y − c(y)", "Excedente e lucro"],
   ["TMST = w1/w2", "Custo mínimo e demandas condicionadas"],
   ["P = a − bQ → RMg = a − 2bQ", "Monopólio com demanda linear"],
   ["P = CMg·|ε|/(|ε| − 1) · Lerner = 1/|ε|", "Markup e poder de monopólio"],
   ["RMg1 = RMg2 = CMg", "Discriminação de 3º grau"],
   ["Imposto: linear sobe t/2; ε constante sobe t·|ε|/(|ε| − 1)", "Imposto no monopólio"]],
  [9 * cm, 8 * cm], s=quad)


def rodape(c, d):
    c.setFont("DV", 8); c.setFillGray(0.5)
    c.drawString(2 * cm, 1.0 * cm, "Resumo · substitutiva de Micro II · Listas 1 e 2")
    c.drawRightString(A4[0] - 2 * cm, 1.0 * cm, str(d.page))


SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
                  title="Resumo para a substitutiva de Micro II").build(story, onFirstPage=rodape, onLaterPages=rodape)
print(SAIDA)
