#!/usr/bin/env python3
"""Revisão de 1 hora dos erros do treino da substitutiva de Micro II (30/11/2026), com aula de
discriminação de preços e exercícios novos, um para cada erro. As respostas ficam fora do site
(ferramentas/gabaritos/Respostas_Revisao_Erros_Treino.txt).
Uso (na raiz do repositório): python3 ferramentas/listas/revisao_erros_treino.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base
from base import *  # noqa
from reportlab.platypus import SimpleDocTemplate, Flowable, Spacer, KeepTogether, Paragraph, PageBreak
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm

SAIDA = "public/arquivos/Revisao_Erros_Treino_Micro_II.pdf"
story = base.story
AMAR, AMAR_B = "#FDF3D8", "#E2C36B"
VERDE, VERDE_B = "#E8F3EC", "#8CC5A0"


class Grade(Flowable):
    def __init__(self, h_cm): self.w, self.h = 17 * cm, h_cm * cm
    def wrap(self, *a): return self.w, self.h
    def draw(self):
        c = self.canv; c.setStrokeColorRGB(0.80, 0.85, 0.91); c.setLineWidth(0.4)
        x = 0
        while x <= self.w + 0.1: c.line(x, 0, x, self.h); x += 5 * mm
        y = 0
        while y <= self.h + 0.1: c.line(0, y, self.w, y); y += 5 * mm


def EX(cod, porque, enunciado, itens, grade_cm):
    """Exercício: código, qual erro ele treina, enunciado, itens e quadriculado (tudo junto na página)."""
    fl = [Paragraph(f"<b>Exercício {cod}</b>", ParagraphStyle("ex", parent=body, fontName="DVB", textColor=ACC, spaceBefore=8)),
          Paragraph(f"<i>Treina o erro: {porque}</i>", ParagraphStyle("pq", parent=body, fontSize=9, textColor=colors.HexColor("#8A5A00"))),
          Paragraph(enunciado, body)]
    fl += [Paragraph(f"{l}) {t}", item) for l, t in itens]
    fl += [Spacer(1, 4), Grade(grade_cm), Spacer(1, 4)]
    story.append(KeepTogether(fl))


def REGRA(t):
    CALL(t, fundo=VERDE, borda=VERDE_B)


def ARMADILHA(t):
    CALL("<b>Onde você errou:</b> " + t, fundo=AMAR, borda=AMAR_B)


# ---------------------------------------------------------------- capa
P("Revisão dos erros do treino · Micro II", atit)
P("≈ 1h10 antes da substitutiva · aula de discriminação de preços + um exercício novo para cada erro", asub)
CALL("<b>Como usar:</b> leia a explicação de cada bloco e faça o exercício logo em seguida, sem olhar a resolução. "
     "Os números são novos, mas cada exercício ataca um erro exato do seu treino (está escrito qual). "
     "As respostas eu mando no chat, à parte, para você conferir no fim de cada bloco. "
     "Se o tempo apertar, faça os blocos 1, 2 e 4 primeiro.")
T([["Bloco", "Assunto", "Onde você errou no treino", "Tempo"],
   ["1", "Discriminação de preços (aula)", "Lista 2, Q16 e Q18 em branco", "25 min"],
   ["2", "Imposto no monopólio", "Lista 2, Q12 a Q14 em branco", "8 min"],
   ["3", "Elasticidade, markup e Lerner", "Lista 2, Q9a e Q9b", "5 min"],
   ["4", "Excedentes (aula), peso morto e preço máximo", "Lista 2, Q3c e Q15; Lista 1, Q13c", "17 min"],
   ["5", "Oferta da firma, lucro, indústria e gráfico", "Lista 1, Q7, Q13 e Q14", "13 min"]],
  [1.4 * cm, 5.6 * cm, 7.2 * cm, 2.8 * cm])

AH3("Mapa: cada erro do treino e o exercício que treina ele")
T([["Erro no treino", "Exercício"],
   ["L2 Q16 e Q18 em branco: discriminação (CMg constante e crescente, preço único, multa)", "D1, D2"],
   ["L2 Q12 a Q14 em branco: imposto no monopólio (linear e elasticidade constante)", "I1, I2"],
   ["L2 Q9a e 9b: CMg pela elasticidade, markup e Lerner", "M1"],
   ["L2 Q15a e 15b: altura do triângulo do EC; lucro competitivo faltando", "X1, E1a, E1b"],
   ["L2 Q3c e Q15c: peso morto não calculado ou com área errada", "X1, E1c"],
   ["L2 Q15d a 15f: preço máximo (teto = demanda × teto = CMg)", "X1, E1d, E1e"],
   ["L1 Q13c: excedente do produtor faltando", "X1, O1b"],
   ["L1 Q7a e Q14b: oferta sem isolar y; preço de encerramento", "O1a, O2a"],
   ["L1 Q7b e Q13c: sinais ao subtrair o custo; contas", "O1b, O1e"],
   ["L1 Q7d e Q13d: preço de longo prazo (mín CMe) e livre entrada", "O1c, O1d, O2d"],
   ["L1 Q14c: somar as ofertas das firmas (indústria)", "O1d, O2b"],
   ["L1 Q14d: F que zera o lucro", "O2c"],
   ["L1 Q13a: gráfico do CMe em formato de U", "O2d"]],
  [13.6 * cm, 3.4 * cm], s=quad)

# ---------------------------------------------------------------- bloco 1
story.append(Spacer(1, 6))
AH("Bloco 1 · Discriminação de preços (25 min)")
P("<b>A ideia.</b> Discriminar é cobrar preços diferentes pelo mesmo produto. O monopolista faz isso para ficar com "
  "uma parte maior do excedente do consumidor. Só funciona se ele conseguir separar os grupos e se ninguém puder "
  "comprar barato num lugar e revender caro no outro.")
T([["Tipo", "Como funciona", "Resultado"],
   ["1º grau (perfeita)", "Cobra de cada consumidor o máximo que ele aceita pagar (o preço de reserva).",
    "Produz até P = CMg, como na concorrência. Peso morto = 0, mas o EC também é 0: tudo vira lucro."],
   ["2º grau", "Preço depende da quantidade comprada (pacotes, descontos por volume).",
    "O próprio cliente escolhe a faixa. Cai mais em teoria do que em conta."],
   ["3º grau", "Separa grupos (regiões, estudante × adulto) e cobra um preço por grupo.",
    "É o que cai em conta: Q16, Q17 e Q18 da Lista 2."]],
  [3.2 * cm, 7.2 * cm, 6.6 * cm], s=quad)

AH3("A regra do 3º grau")
REGRA("<b>RMg₁ = RMg₂ = CMg</b><br/>"
      "Por quê: se a última unidade vendida no mercado 1 rendesse mais que a do mercado 2, valeria a pena tirar uma "
      "unidade do 2 e vender no 1. Só para de mexer quando as duas rendem o mesmo, e esse valor tem de ser igual ao "
      "custo de produzir mais uma. <b>O preço de cada mercado sai da demanda daquele mercado.</b>")
P("<b>Consequência (regra do inverso da elasticidade):</b> como RMg = P(1 − 1/|ε|), igualar as RMg dá "
  "P₁(1 − 1/|ε₁|) = P₂(1 − 1/|ε₂|). <b>O mercado menos elástico (menos sensível a preço) paga mais caro.</b> "
  "Em cada mercado, o índice de Lerner é (P − CMg)/P = 1/|ε|.")

AH3("Receita com CMg constante (tipo Q16)")
UL(["Ache a RMg de cada mercado: se P = a − bQ, então RMg = a − 2bQ (mesmo intercepto, inclinação dobrada).",
    "Iguale cada RMg ao CMg separadamente e ache Q₁ e Q₂.",
    "Ponha cada Q na demanda do próprio mercado para achar P₁ e P₂.",
    "Lucro = P₁Q₁ + P₂Q₂ − C(Q₁ + Q₂). Não esqueça o custo fixo."], numerado=True)

AH3("Receita com CMg crescente (tipo Q18, c = q²)")
P("Agora o CMg depende do total produzido, CMg(Q₁ + Q₂). Não dá para resolver cada mercado separado. Faça assim:")
UL(["Iguale RMg₁ = RMg₂ e escreva Q₂ em função de Q₁.",
    "Substitua em RMg₁ = CMg(Q₁ + Q₂) e ache Q₁; depois Q₂.",
    "Preços pelas demandas de cada mercado; lucro = receitas − c(Q₁ + Q₂)."], numerado=True)

AH3("Exemplo resolvido (leia com calma, 6 min)")
P("Mercado 1: P₁ = 40 − Q₁. Mercado 2: P₂ = 24 − Q₂. CMg = 8, sem custo fixo.")
P("<b>a) Com discriminação.</b> RMg₁ = 40 − 2Q₁ = 8 → Q₁ = 16 e P₁ = 24. RMg₂ = 24 − 2Q₂ = 8 → Q₂ = 8 e P₂ = 16. "
  "Lucro = (24 − 8)·16 + (16 − 8)·8 = 256 + 64 = <b>320</b>. Confira a regra: |ε₁| = P/Q = 24/16 = 1,5 (a demanda tem inclinação 1, então |ε| = P/Q) e "
  "|ε₂| = 16/8 = 2. O mercado 1 é menos elástico e paga mais. Lerner₁ = 16/24 = 1/1,5. ✓")
P("<b>b) Sem discriminação (preço único).</b> Some as demandas <b>em quantidade</b>, nunca em preço: escreva "
  "Q₁ = 40 − P e Q₂ = 24 − P.")
UL(["Se P ≥ 24, só o mercado 1 compra: Q = 40 − P.",
    "Se P < 24, os dois compram: Q = 64 − 2P, ou seja, P = 32 − Q/2. A curva tem uma <b>quebra</b> em P = 24.",
    "Use o trecho de baixo: RMg = 32 − Q = 8 → Q = 24 e P = 20. <b>Confira se o preço cai no trecho certo:</b> "
    "20 < 24, ok.",
    "Cada mercado: Q₁ = 40 − 20 = 20 e Q₂ = 24 − 20 = 4. Lucro = (20 − 8)·24 = <b>288</b>."])
P("<b>c) Comparação.</b> A produção total é a mesma (24), mas o lucro cai de 320 para 288. O EC sobe de 160 "
  "(128 + 32) para 208 (200 + 8). Neste exemplo o peso morto <b>sobe</b> com a discriminação (160 contra 144). "
  "Por isso o V ou F “discriminação sempre aumenta a eficiência” é <b>falso</b>: só a de 1º grau elimina o peso morto.")
P("<b>d) Multa para impedir a discriminação:</b> ela tem de ser maior que o ganho de discriminar: "
  "F > 320 − 288 = 32.")
ARMADILHA("você deixou a Q16 e a Q18 em branco e marcou “discriminação de preço” como dúvida. Os três passos acima "
          "(RMg₁ = RMg₂ = CMg; somar demandas em Q; conferir a quebra) resolvem as duas.")

EX("D1", "Lista 2, Q16 (CMg constante, com e sem discriminação)",
   "Um monopolista vende em dois mercados: P₁ = 30 − Q₁ e P₂ = 20 − Q₂. Custo C = 10 + 4(Q₁ + Q₂).",
   [("a", "Com discriminação: Q₁, Q₂, P₁, P₂ e lucro."),
    ("b", "Sem discriminação: some as demandas em Q, ache a quebra, use o trecho certo e dê P, Q₁, Q₂ e lucro."),
    ("c", "Qual mercado paga mais caro na discriminação? Confira com |ε| = P/Q."),
    ("d", "Em qual situação o EC total é maior?")], 11)
EX("D2", "Lista 2, Q18 (CMg crescente, c = q², e a multa)",
   "Custo c(Q) = Q², com Q = q₁ + q₂. Demandas: p₁ = 90 − q₁ e p₂ = 120 − q₂.",
   [("a", "Com discriminação: q₁, q₂, p₁, p₂ e lucro. (Dica: RMg₁ = RMg₂ dá q₂ = q₁ + 15.)"),
    ("b", "Sem discriminação: preço único, quantidade em cada mercado e lucro."),
    ("c", "Compare o EC total nos dois casos."),
    ("d", "Qual o menor valor de multa F que faz o produtor desistir de discriminar?")], 11)

# ---------------------------------------------------------------- bloco 2
AH("Bloco 2 · Imposto por unidade no monopólio (8 min)")
REGRA("Com imposto t por unidade, o custo marginal vira CMg + t. O monopolista faz <b>RMg = CMg + t</b>.<br/>"
      "• <b>Demanda linear</b> (P = a − bQ) e CMg constante: o preço sobe <b>t/2</b>, metade do imposto.<br/>"
      "• <b>Elasticidade constante</b>: P = (CMg + t)/(1 − 1/|ε|). O preço sobe <b>t/(1 − 1/|ε|)</b>, "
      "<b>mais</b> que o imposto. Com |ε| = 3, sobe 1,5·t; com |ε| = 2, sobe 2·t.")
P("Por que sobe mais que t na elasticidade constante: o preço é um múltiplo fixo do custo (o markup). Se o custo "
  "sobe t, o preço sobe t vezes esse múltiplo.")
ARMADILHA("Q12, Q13 e Q14 em branco. Elas são exatamente as duas linhas da regra acima, com t = 6.")
EX("I1", "Lista 2, Q12 (demanda linear)",
   "Monopolista com P = 120 − 2Q e CMg = 20. O governo cria um imposto de R$ 10 por unidade.",
   [("a", "P e Q antes e depois do imposto."),
    ("b", "Quanto o preço subiu? Confira com a regra t/2.")], 5)
EX("I2", "Lista 2, Q13 e Q14 (elasticidade constante)",
   "Monopolista com CMg constante.",
   [("a", "|ε| = 4, CMg = 30 e imposto de R$ 6: preço antes, preço depois e aumento."),
    ("b", "|ε| = 2, CMg = 10 e imposto de R$ 5: aumento do preço."),
    ("c", "Em uma linha: por que o aumento é maior que o imposto?")], 5)

# ---------------------------------------------------------------- bloco 3
AH("Bloco 3 · Elasticidade, markup e Lerner (5 min)")
REGRA("Quando a questão dá a elasticidade num monopólio, use a fórmula, <b>não</b> ε = ΔQ/ΔP:<br/>"
      "<b>CMg = P(1 − 1/|ε|)</b>, ou seja, <b>P = CMg/(1 − 1/|ε|)</b>.<br/>"
      "• Índice de Lerner: (P − CMg)/P = 1/|ε|.<br/>"
      "• Markup sobre o CMg: (P − CMg)/CMg. Com |ε| = 2, P = 2·CMg: markup de 100% e Lerner de 50%.<br/>"
      "• Lucro com custo médio: π = (P − CMe)·Q. O custo fixo já está dentro do CMe.")
ARMADILHA("na Q9 você usou ε = ΔQ/ΔP e mudou o preço para 39,5. O preço já era dado (40): CMg = 40·(1 − 1/2) = 20.")
EX("M1", "Lista 2, Q9 (os três itens)",
   "Um monopolista vende 500 unidades a R$ 60. A elasticidade da demanda é −3.",
   [("a", "Custo marginal da última unidade."),
    ("b", "Índice de Lerner e markup sobre o CMg, em %."),
    ("c", "O custo médio é R$ 35 e o custo fixo é R$ 4.000. Qual o lucro?"),
    ("d", "Outro monopolista tem CMg = 18 e |ε| = 1,5. Que preço ele cobra?")], 5)

# ---------------------------------------------------------------- bloco 4
AH("Bloco 4 · Excedentes, peso morto e preço máximo (17 min)")
P("<b>Excedente é ganho, medido em dinheiro.</b> Toda troca gera um ganho para quem compra e outro para quem vende. "
  "O peso morto é o ganho que deixou de existir porque algumas trocas não aconteceram.")
T([["Conceito", "O que é", "Como calcular (curvas retas)"],
   ["Excedente do consumidor (EC)", "Quanto o consumidor aceitava pagar menos o que pagou, somado em todas as unidades compradas.",
    "Área <b>abaixo da demanda e acima do preço</b>, até a Q vendida. Triângulo: (intercepto da demanda − P) × Q / 2."],
   ["Excedente do produtor (EP)", "Quanto a firma recebe menos o custo de cada unidade (o CMg), somado.",
    "Área <b>acima do CMg e abaixo do preço</b>, até Q. Atalho que sempre vale: <b>EP = RT − CV</b>."],
   ["Lucro", "EP menos o custo fixo.", "π = EP − CF = RT − CT."],
   ["Excedente total (W)", "Ganho da sociedade.", "W = EC + EP."],
   ["Peso morto (PM)", "O que se perde em relação à concorrência.",
    "W(concorrência) − W(situação). Com retas: triângulo entre a demanda e o CMg, da Q vendida até a Q competitiva."]],
  [3.6 * cm, 5.6 * cm, 7.8 * cm], s=quad)
AH3("Exemplo resolvido (5 min)")
P("Demanda P = 50 − Q; oferta (CMg) = 10 + Q; custo fixo 30.")
UL(["<b>Concorrência:</b> 50 − Q = 10 + Q → Q = 20 e P = 30.",
    "EC = (50 − 30)·20/2 = <b>200</b>. Altura = intercepto (50) − preço (30). Não é o preço!",
    "EP = triângulo entre P = 30 e o CMg, que vai de 10 (em Q = 0) até 30 (em Q = 20): (30 − 10)·20/2 = <b>200</b>. "
    "Conferindo pelo atalho: RT = 600 e CV = 10Q + Q²/2 = 400, então EP = 200. Lucro = 200 − 30 = 170.",
    "W = 200 + 200 = 400, e não há peso morto.",
    "<b>Preço máximo de 20</b> (abaixo dos 30): a firma produz onde 20 = 10 + Q → Q = 10. Nessa quantidade, o "
    "consumidor aceitaria pagar 50 − 10 = 40.",
    "EC = triângulo (50 − 40)·10/2 = 50 <b>+ retângulo</b> (40 − 20)·10 = 200 → <b>250</b>. O retângulo existe "
    "porque quem conseguiu comprar pagou 20 por algo que valia 40 para ele.",
    "EP = (20 − 10)·10/2 = 50. W = 300. Peso morto = 400 − 300 = <b>100</b> = (40 − 20)·(20 − 10)/2."])
REGRA("<b>Nos três casos que caem:</b> monopólio (Q menor que a competitiva), preço máximo e discriminação, faça sempre "
      "a mesma coisa: ache a Q vendida, o preço pago e o preço que o consumidor aceitaria pagar nessa Q. Depois desenhe: "
      "o EC fica entre a demanda e o preço, o EP entre o preço e o CMg, e o peso morto é o triângulo que sobra até a Q "
      "competitiva. Na discriminação perfeita, o EC é zero e tudo vira EP.")
EX("X1", "Lista 2, Q15a e 15b (altura do EC), Q3c (peso morto), Q15e (retângulo do teto) e Lista 1, Q13c (EP)",
   "Demanda P = 60 − 2Q e CMg = 2Q (sem custo fixo). Para cada caso, dê Q, P, EC, EP e peso morto:",
   [("a", "Concorrência perfeita."),
    ("b", "Preço máximo de 20 imposto a esse mercado competitivo."),
    ("c", "Um monopolista com esse mesmo CMg."),
    ("d", "Esse monopolista com discriminação perfeita (1º grau).")], 11)
AH3("Agora o preço máximo no monopólio")
REGRA("• <b>EC</b> = triângulo entre a demanda e o preço: (intercepto da demanda − P) × Q / 2.<br/>"
      "• <b>Peso morto</b> = triângulo entre a demanda e o CMg, da Q do monopólio até a Q competitiva: "
      "(P_mon − CMg(Q_mon)) × (Q_comp − Q_mon) / 2.<br/>"
      "• <b>Lucro</b> = P·Q − C(Q), com o custo total completo.")
P("<b>Preço máximo (teto) no monopólio:</b> o teto vira o preço e a firma só vende onde vale a pena.")
T([["Teto", "O que acontece"],
   ["acima do preço de monopólio", "Não muda nada."],
   ["entre o preço competitivo e o de monopólio", "Q = demanda no teto (a firma quer vender mais, mas o consumidor não compra)."],
   ["igual ao preço competitivo", "Q competitiva: peso morto zero."],
   ["abaixo do preço competitivo", "Q = onde <b>teto = CMg</b> (a oferta). Falta produto e volta o peso morto."]],
  [6.2 * cm, 10.8 * cm], s=quad)
ARMADILHA("na 15a e 15b a altura do triângulo do EC ficou errada (usou o preço, não 55 − P). Na 15c, o peso morto "
          "precisa do CMg na quantidade do monopólio. Na 15d o teto (27) estava abaixo dos 35 e mudava tudo. Na 15e e "
          "15f você usou a demanda (teto = demanda) onde era a oferta (teto = CMg).")
EX("E1", "Lista 2, Q15 inteira",
   "Monopolista com C = 100 + Q² (CMg = 2Q) e demanda P = 96 − 2Q.",
   [("a", "Monopólio: Q, P, lucro e EC."),
    ("b", "Concorrência (P = CMg): Q, P, lucro e EC."),
    ("c", "Peso morto do monopólio."),
    ("d", "Preço máximo de 56: Q, lucro, EC e peso morto."),
    ("e", "Preço máximo de 40: Q, lucro, EC e peso morto. (Cuidado: aqui o EC tem um retângulo além do triângulo.)")], 12)

# ---------------------------------------------------------------- bloco 5
AH("Bloco 5 · Oferta da firma, lucro, indústria e gráfico (13 min)")
REGRA("• Oferta da firma competitiva: P = CMg, <b>escrita como y em função de p</b>, valendo só acima do mínimo do CVMe.<br/>"
      "• <b>Preço de encerramento</b> = mínimo do CVMe. <b>Preço de longo prazo</b> = mínimo do CMe.<br/>"
      "• Oferta da indústria com n firmas iguais: S(p) = n·y(p). Depois iguale à demanda.<br/>"
      "• Lucro: π = p·y − C(y). <b>O menos troca o sinal de todos os termos do custo.</b><br/>"
      "• Excedente do produtor = receita − custo variável (não tira o custo fixo).<br/>"
      "• Gráfico: CMe e CVMe têm formato de U; o CMg corta os dois no ponto mínimo.")
ARMADILHA("na Q7 você parou em p = 16y + 20 (faltou y = (p − 20)/16 e o encerramento em 20), trocou os sinais ao "
          "subtrair o custo e somou 80 + 20 + 80 = 160. Na Q13 multiplicou mal o 4·(12,5)². Na Q14 não somou as "
          "100 ofertas.")
EX("O1", "Lista 1, Q7, Q13 e Q14",
   "Firma competitiva com C(y) = 2y² + 8y + 50.",
   [("a", "Curva de oferta y(p) e preço de encerramento."),
    ("b", "Com p = 40: quantidade, lucro e excedente do produtor."),
    ("c", "Preço mínimo de longo prazo."),
    ("d", "Há 50 firmas iguais e a demanda é D(p) = 800 − 10p. Ache o preço de equilíbrio. Vão entrar ou sair firmas? "
          "Para que preço o mercado tende?"),
    ("e", "Treino de sinal: simplifique π = 30y − (y² + 6y + 20).")], 11)
EX("O2", "Lista 1, Q14 (expoente geral, indústria e F) e Q13a (gráfico em U)",
   "Cada firma tem C(y) = y^a + F, com a > 1.",
   [("a", "Escreva a oferta y(p) da firma para um a qualquer. Depois faça para a = 3."),
    ("b", "Com a = 2, há 20 firmas iguais e a demanda é D(p) = 66 − p. Ache o preço e a quantidade de cada firma."),
    ("c", "Qual F faz o lucro de cada firma ser zero nesse equilíbrio?"),
    ("d", "Com esse F, desenhe CMg, CVMe e CMe de uma firma. Marque o mínimo do CMe. O que ele tem a ver com o item b?")], 11)

AH("Checklist para levar na cabeça")
UL(["Discriminação: RMg₁ = RMg₂ = CMg; preço pela demanda de cada mercado; o menos elástico paga mais.",
    "Preço único: somar demandas em Q, achar a quebra e conferir se o preço está no trecho certo.",
    "Imposto: linear sobe t/2; elasticidade constante sobe t/(1 − 1/|ε|).",
    "Com elasticidade: CMg = P(1 − 1/|ε|). Lerner = 1/|ε|.",
    "EC: altura = intercepto − P (com teto e escassez, + retângulo). EP = RT − CV. Peso morto: entre demanda e CMg.",
    "Teto abaixo do preço competitivo: teto = CMg.",
    "Oferta: isole y. Encerramento = mín CVMe. Longo prazo = mín CMe. Indústria = n·y(p).",
    "Ao subtrair o custo, troque o sinal de tudo."])


def rodape(c, d):
    c.setFont("DV", 8); c.setFillGray(0.5)
    c.drawString(2 * cm, 1.0 * cm, "Revisão dos erros do treino · Micro II")
    c.drawRightString(A4[0] - 2 * cm, 1.0 * cm, str(d.page))


SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
                  title="Revisão dos erros do treino: Micro II").build(story, onFirstPage=rodape, onLaterPages=rodape)
print(SAIDA)
