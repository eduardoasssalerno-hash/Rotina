#!/usr/bin/env python3
"""Plano de estudo para a CFG (ANBIMA) — análise do edital e do Programa Detalhado (vigente desde 30/07/2026),
divisão em 43 aulas e cronograma de 04/12/2026 até a prova (alvo 04/02/2027). Versão 2: prova no começo de fevereiro e acordar às 8h.
Uso (na raiz do repositório): python3 ferramentas/estudos/plano_cfg.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base  # noqa: F401  (registra as fontes DejaVu)
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Flowable, KeepTogether,
                                PageBreak, CondPageBreak)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4

SAIDA = "public/arquivos/Plano_Estudo_CFG.pdf"
W = A4[0] - 3.6 * cm

NAVY = colors.HexColor("#14213D")
VERDE = colors.HexColor("#1E8449")
AZUL = colors.HexColor("#3E82C4")
CINZA = colors.HexColor("#A0A8B8")
FUNDO = colors.HexColor("#F3F5F9")
TRILHO = colors.HexColor("#E3E7EE")
TXT2 = colors.HexColor("#5B6475")
AMBAR = colors.HexColor("#B9770E")

h1 = ParagraphStyle("h1", fontName="DVB", fontSize=20, leading=25, textColor=NAVY, spaceAfter=4)
h2 = ParagraphStyle("h2", fontName="DVB", fontSize=14.5, leading=19, textColor=NAVY, spaceBefore=14, spaceAfter=7, keepWithNext=1)
h3 = ParagraphStyle("h3", fontName="DVB", fontSize=11, leading=15, textColor=NAVY, spaceBefore=8, spaceAfter=3, keepWithNext=1)
tx = ParagraphStyle("tx", fontName="DV", fontSize=9.8, leading=14.2, spaceAfter=4)
sm = ParagraphStyle("sm", parent=tx, fontSize=8.6, leading=11.6, textColor=TXT2)
bl = ParagraphStyle("bl", parent=tx, leftIndent=14, firstLineIndent=-10, spaceAfter=2.5)
tc = ParagraphStyle("tc", fontName="DV", fontSize=8.6, leading=11.2)
tcb = ParagraphStyle("tcb", parent=tc, fontName="DVB")
tch = ParagraphStyle("tch", parent=tc, fontName="DVB", textColor=colors.white)


def P(t, s=tx): story.append(Paragraph(t, s))
def B(t): story.append(Paragraph("•&nbsp;&nbsp;" + t, bl))


class Cards(Flowable):
    """Linha de cartões de números (como no modelo que o Eduardo gostou)."""
    def __init__(self, itens, h=2.35 * cm):
        super().__init__(); self.itens, self.h = itens, h

    def wrap(self, aw, ah_):
        self.w = aw; return aw, self.h

    def draw(self):
        c = self.canv; n = len(self.itens); gap = 0.3 * cm
        cw = (self.w - gap * (n - 1)) / n
        for i, (rot, val, nota) in enumerate(self.itens):
            x = i * (cw + gap)
            c.setFillColor(FUNDO); c.setStrokeColor(TRILHO); c.roundRect(x, 0, cw, self.h, 7, fill=1, stroke=1)
            c.setFillColor(TXT2); c.setFont("DV", 8.2); c.drawString(x + 9, self.h - 15, rot)
            c.setFillColor(NAVY); c.setFont("DVB", 19); c.drawString(x + 9, self.h - 40, val)
            if nota:
                c.setFillColor(TXT2); c.setFont("DV", 7.4); c.drawString(x + 9, 8, nota)


class Barras(Flowable):
    """Barras de peso: rótulo à esquerda, valor à direita, barra embaixo."""
    def __init__(self, linhas, maximo):
        super().__init__(); self.linhas, self.maximo = linhas, maximo
        self.lh = 0.92 * cm; self.h = len(linhas) * self.lh + 0.3 * cm

    def wrap(self, aw, ah_):
        self.w = aw; return aw, self.h

    def draw(self):
        c = self.canv
        c.setFillColor(FUNDO); c.setStrokeColor(TRILHO); c.roundRect(0, 0, self.w, self.h, 8, fill=1, stroke=1)
        pad = 0.45 * cm; bw = self.w - 2 * pad
        for i, (rot, valtxt, v, cor) in enumerate(self.linhas):
            y = self.h - 0.15 * cm - (i + 1) * self.lh
            c.setFillColor(NAVY); c.setFont("DV", 8.8); c.drawString(pad, y + 0.42 * cm, rot)
            c.setFont("DV", 8.8); c.drawRightString(self.w - pad, y + 0.42 * cm, valtxt)
            c.setFillColor(TRILHO); c.roundRect(pad, y + 0.12 * cm, bw, 0.19 * cm, 0.095 * cm, fill=1, stroke=0)
            c.setFillColor(cor); c.roundRect(pad, y + 0.12 * cm, bw * v / self.maximo, 0.19 * cm, 0.095 * cm, fill=1, stroke=0)


def tabela(linhas, larguras, cab_cor=NAVY, zebra=True, fs=None):
    rows = []
    c0 = ParagraphStyle("c0", parent=tc, fontSize=fs or tc.fontSize, leading=(fs or tc.fontSize) * 1.3)
    ch = ParagraphStyle("ch", parent=c0, fontName="DVB", textColor=colors.white)
    for i, r in enumerate(linhas):
        st = ch if i == 0 else c0
        rows.append([x if isinstance(x, Flowable) else Paragraph(str(x), st) for x in r])
    t = Table(rows, colWidths=larguras, repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), cab_cor), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
           ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
           ("LINEBELOW", (0, 0), (-1, -1), 0.4, TRILHO)]
    if zebra:
        for i in range(1, len(rows)):
            if i % 2 == 0: sty.append(("BACKGROUND", (0, i), (-1, i), FUNDO))
    t.setStyle(TableStyle(sty))
    return t


def caixa(texto, cor=AZUL, fundo=colors.HexColor("#EAF2FB")):
    t = Table([[Paragraph(texto, tx)]], colWidths=[W])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), fundo), ("BOX", (0, 0), (-1, -1), 0.6, cor),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                           ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    return t


story = []

# ------------------------------------------------------------------ 1. Capa e números
P("Plano de estudo · CFG ANBIMA", h1)
P("Certificação ANBIMA de Fundamentos em Gestão · análise do edital, divisão do conteúdo em aulas e cronograma "
  "de 04/12/2026 até a prova (alvo: <b>quinta, 04/02/2027</b>) · versão 2, com acordar às 8h", sm)
story.append(Spacer(1, 0.35 * cm))
story.append(Cards([("Total de questões", "60", "4 alternativas cada"),
                    ("Mínimo para aprovação", "42 (70%)", "acertos"),
                    ("Tempo de prova", "2h30", "calculadora só a da tela"),
                    ("Taxa de inscrição", "R$ 475", "até 10x sem juros")]))
story.append(Spacer(1, 0.3 * cm))
story.append(Cards([("Aulas no plano", "43", "uma por dia de estudo"),
                    ("Horas planejadas", "≈ 120 h", "≈ 15 h por semana"),
                    ("Simulados completos", "5", "Rafael Toro · + diagnóstico"),
                    ("Semanas até a prova", "9", "dom. sempre livre")]))
story.append(Spacer(1, 0.3 * cm))
P("Fontes: Programa Detalhado da CFG (revisado e vigente desde 30/07/2026), Edital dos Exames de Certificação "
  "Profissional ANBIMA (versão 1.6, setembro de 2026) e página da CFG no ANBIMA Edu (consultados em 03/12/2026). "
  "A página do ANBIMA Edu mostra 3h em um trecho e 2h30 em outro; o edital diz que todos os exames duram 2h30.", sm)

P("O que o edital muda no seu jeito de estudar", h2)
B("<b>Sem papel e sem caneta na prova.</b> Só a calculadora da própria plataforma. Por isso, todo exercício de "
  "cálculo do plano deve ser feito com uma calculadora simples na tela e o mínimo de rascunho: é um treino à parte.")
B("<b>Prazo de 180 dias</b> depois do pagamento para fazer a prova, e o pagamento vence em 7 dias corridos após a "
  "inscrição. Dá para inscrever agora e marcar a data depois.")
B("<b>Remarcação até 3 dias úteis antes.</b> Depois disso a data fica definitiva. Isso permite marcar 04/02 e "
  "antecipar ou adiar conforme os simulados.")
B("<b>Sem corte por módulo no material consultado:</b> vale o total de 42 acertos. Isso permite compensar módulos "
  "fracos com os de peso alto, e é a base da estratégia abaixo.")
B("<b>A legislação cobrada é a vigente.</b> Em temas de norma (Resoluções CVM 175, 160, 21, 30, 50, 62 e códigos "
  "ANBIMA), estude sempre a versão atual, que é a que uso nas aulas.")

# ------------------------------------------------------------------ 2. Distribuição
story.append(PageBreak())
P("1. Distribuição das questões (ordem decrescente)", h2)
P("A ANBIMA dá uma faixa de peso para cada módulo. As questões estimadas usam o meio da faixa. A coluna "
  "<b>Seu ponto de partida</b> é como eu leio a sua base (Economia na UFG, Micro II e Econometria em dia) e define "
  "quanto tempo cada módulo recebe.", tx)
dist = [["Módulo", "Peso oficial", "Questões", "Seu ponto de partida", "Horas"],
        ["05 · Mercados e Instrumentos Financeiros", "13%–17%", "9", "Novo · o maior conteúdo do programa", "26 h"],
        ["09 · Alocação de Ativos", "13%–17%", "9", "Novo · pouco conteúdo, muito peso", "8 h"],
        ["01 · Métodos Quantitativos", "8%–12%", "6", "<b>Forte</b> · falta matemática financeira", "8 h"],
        ["06 · Teoria de Carteiras e Precificação", "8%–12%", "6", "Médio · usa estatística que você sabe", "10 h"],
        ["11 · Ética e Autorregulação", "8%–12%", "6", "Novo · decoreba dos códigos ANBIMA", "8 h"],
        ["12 · Legislação e Regulação", "8%–12%", "6", "Novo · decoreba de normas CVM e CMN", "10 h"],
        ["02 · Economia", "3%–7%", "3", "<b>Forte</b> · falta SFN, taxas e índices", "6 h"],
        ["03 · Análise de Relatórios Financeiros", "3%–7%", "3", "Novo · fórmulas de indicadores", "4 h"],
        ["04 · Finanças Corporativas", "3%–7%", "3", "Médio · VPL e TIR são cálculo", "4 h"],
        ["07 · Finanças Comportamentais", "3%–7%", "3", "Novo · lista de vieses", "2 h"],
        ["08 · Política de Investimento (IPS)", "3%–7%", "3", "Novo · conceitos e previdência", "4 h"],
        ["10 · Novas Tecnologias em Finanças", "3%–7%", "3", "Novo · conceitos curtos", "2 h"],
        ["<b>Total</b>", "<b>100%</b>", "<b>60</b>", "Aulas + questões (sem simulados)", "<b>≈ 92 h</b>"]]
story.append(tabela(dist, [5.6 * cm, 2.0 * cm, 1.8 * cm, 5.2 * cm, 1.8 * cm]))
P("Horas de aula + exercícios de cada módulo. Os simulados, as correções e os dias de reforço somam mais ≈ 28 h.", sm)

P("2. Representação gráfica dos pesos", h2)
pesos = [("Mercados e Instrumentos Financeiros", "15% · 9 questões", 15, VERDE),
         ("Alocação de Ativos", "15% · 9 questões", 15, VERDE),
         ("Métodos Quantitativos", "10% · 6 questões", 10, AZUL),
         ("Teoria Moderna de Carteiras", "10% · 6 questões", 10, AZUL),
         ("Ética e Autorregulação", "10% · 6 questões", 10, AZUL),
         ("Legislação e Regulação", "10% · 6 questões", 10, AZUL),
         ("Economia", "5% · 3 questões", 5, CINZA),
         ("Análise de Relatórios Financeiros", "5% · 3 questões", 5, CINZA),
         ("Finanças Corporativas", "5% · 3 questões", 5, CINZA),
         ("Finanças Comportamentais", "5% · 3 questões", 5, CINZA),
         ("Política de Investimento (IPS)", "5% · 3 questões", 5, CINZA),
         ("Novas Tecnologias em Finanças", "5% · 3 questões", 5, CINZA)]
story.append(Barras(pesos, 15))

# ------------------------------------------------------------------ 3. Prioridade
story.append(PageBreak())
P("3. Prioridade de estudo: peso × o que você já sabe", h2)
P("O modelo do ChatGPT ordena só pelo peso. Para você, faz mais sentido cruzar o peso com a sua base: módulo pesado "
  "que você não conhece é onde estão os acertos mais baratos.", tx)
story.append(Barras([("Foco máximo · módulos 05, 09, 11 e 12 (pesados e novos)", "50% · ≈ 30 questões", 50, VERDE),
                     ("Treino de questões · módulos 01 e 06 (pesados, você tem base)", "20% · ≈ 12 questões", 50 * 20 / 50, AZUL),
                     ("Aula única + questões · 03, 04, 07, 08 e 10 (leves e novos)", "25% · ≈ 15 questões", 25, CINZA),
                     ("Revisão relâmpago · módulo 02 (leve, você é forte)", "5% · ≈ 3 questões", 5, CINZA)], 50))
story.append(Spacer(1, 0.3 * cm))
mat = [["", "Você já tem base", "Conteúdo novo para você"],
       ["<b>Peso alto (8%–17%)</b>", "<b>01 Quantitativos · 06 Carteiras</b><br/>Pouca aula, muita questão. Meta: "
        "acertar ≥ 80% (≈ 10 de 12).", "<b>05 Mercados · 09 Alocação · 11 Ética · 12 Legislação</b><br/>Aula completa, "
        "revisão espaçada e flashcards. Meta: ≥ 70% (≈ 21 de 30)."],
       ["<b>Peso baixo (3%–7%)</b>", "<b>02 Economia</b><br/>Só o que é específico do Brasil (SFN, Selic, DI, "
        "índices). Meta: 3 de 3.", "<b>03 · 04 · 07 · 08 · 10</b><br/>Uma aula objetiva por tema e as fórmulas "
        "num cartão. Meta: ≥ 60% (≈ 9 de 15)."]]
story.append(tabela(mat, [3.2 * cm, 6.8 * cm, 6.8 * cm]))
P("Se as metas baterem: 10 + 21 + 3 + 9 = <b>43 acertos</b>, um acima do mínimo, ainda sem contar a margem que os "
  "simulados vão dar. A meta de segurança nos simulados finais é <b>≥ 46 (≈ 77%)</b>.", tx)

# ------------------------------------------------------------------ 4. Método
P("4. Como o estudo vai funcionar (só simulados e as aulas comigo)", h2)
story.append(tabela([["Bloco", "Quando", "O que fazer"],
                     ["Aula do dia (60 min)", "Seg a sex, 9h30–10h30", "Me pedir a aula do dia pelo código (ex.: “Aula A13 "
                      "da CFG”). Ela vem no formato do modelo da página seguinte."],
                     ["Questões (45 min)", "10h30–11h15", "As 8 a 10 questões no fim da aula, sem consultar. Depois a "
                      "correção comentada, que eu dou quando você mandar as respostas."],
                     ["Revisão espaçada (30 min)", "11h15–11h45", "Refazer os erros das aulas de 1, 3, 7 e 21 dias atrás "
                      "(o caderno de erros) e passar os flashcards de normas."],
                     ["Sábado (3 h)", "9h30–12h30, depois da pliometria", "Uma ou duas aulas + as questões do Simulado 01 (Rafael "
                      "Toro) dos módulos já estudados, ou um simulado completo nas semanas marcadas."],
                     ["Domingo", "—", "Livre, como você prefere."]], [3.4 * cm, 3.4 * cm, 10.0 * cm]))
story.append(Spacer(1, 0.25 * cm))
story.append(caixa("<b>Por que funciona sem livro:</b> a CFG cobra o Programa Detalhado item por item, e cada aula "
                   "abaixo já está amarrada aos números do programa (ex.: 5.4.2.2 marcação na curva). Os simulados "
                   "mostram onde você erra, e é aí que entram os dias de reforço das semanas 7 e 8. O risco é a "
                   "parte de normas (módulos 11 e 12): ali, o texto exato importa. Nas aulas eu cito o artigo e o "
                   "capítulo, e vale abrir a norma original quando uma questão de simulado contradisser a aula."))
story.append(Spacer(1, 0.2 * cm))
P("<b>Horário que considerei:</b> acordar às 8h, férias da faculdade até fevereiro, estágio das 13h às 19h e domingo "
  "livre. A agenda completa do dia está na seção 8.", sm)

# ------------------------------------------------------------------ 5. Modelo de aula
story.append(PageBreak())
P("5. O modelo de cada aula", h2)
P("Toda aula segue o mesmo formato do exemplo do ChatGPT que você gostou: números grandes, tabela, barras e "
  "prioridade. Só acrescentei o que falta nele para passar na prova: pegadinhas e questões.", tx)
story.append(tabela([["Parte", "O que vem", "Exemplo (Aula A14 · títulos públicos)"],
                     ["1 · Números que importam", "Cartões com os 3 ou 4 números/fatos que mais caem.",
                      "LTN: prefixado sem cupom · LFT: Selic · NTN-B: IPCA + cupom de 6% a.a. · NTN-F: prefixado com "
                      "cupom de 10% a.a."],
                     ["2 · Quadro do conteúdo", "Tabela comparando os itens do programa daquele tema.",
                      "Título × indexador × cupom × risco de mercado × para quem serve."],
                     ["3 · Representação gráfica", "Barras, linha do tempo ou fluxo de caixa desenhado.",
                      "Fluxo de uma NTN-F: cupons semestrais + principal no vencimento."],
                     ["4 · Como cai na prova", "Prioridade dos subitens e as pegadinhas mais comuns.",
                      "“LFT tem pouco risco de mercado” (sim, por ser pós-fixada) × “LFT não tem risco” (falso)."],
                     ["5 · Conta guiada", "Nos temas de cálculo, um exemplo passo a passo com a calculadora simples.",
                      "PU de uma LTN: 1.000 / (1 + taxa)^(du/252)."],
                     ["6 · Questões estilo ANBIMA", "8 a 10 questões de 4 alternativas; gabarito só depois que você responder.",
                      "Você manda as letras, eu corrijo e explico cada erro."],
                     ["7 · Cartão de revisão", "5 a 8 linhas para os flashcards e o caderno de erros.",
                      "Volta na revisão espaçada de 1, 3, 7 e 21 dias."]],
                    [3.4 * cm, 5.6 * cm, 7.8 * cm]))
story.append(Spacer(1, 0.25 * cm))
story.append(caixa("<b>Como pedir:</b> “Aula A__ da CFG no formato do plano”. Se quiser a aula em PDF para o app, "
                   "é só dizer “em PDF”. Para o simulado da semana: “Mini-simulado da semana __ da CFG (20 questões)”.",
                   cor=VERDE, fundo=colors.HexColor("#EAF6EE")))

# ------------------------------------------------------------------ 6. Catálogo
P("6. As 43 aulas (divisão do edital)", h2)
P("Os números entre parênteses são os itens do Programa Detalhado. Tipo: <b>C</b> = cálculo, <b>N</b> = norma "
  "(decorar), <b>T</b> = teoria/conceito.", sm)
A = [
 ("A01", "02", "SFN: CMN, BC, CVM; instituições; SPB; B3 e Selic (2.2.2)", "T"),
 ("A02", "02", "Taxas e índices do Brasil: Selic, DI, TR, TLP, TBF; IPCA, IGP-M, INPC; Copom e instrumentos (2.2.1, 2.2.4)", "T"),
 ("A03", "02", "Câmbio e setor externo, cupom cambial, swap cambial; política fiscal (Laffer, crowding out) e revisão de micro (2.1, 2.2.3, 2.2.5)", "T"),
 ("A04", "01", "Valor do dinheiro no tempo: juros, taxas equivalentes, nominal × efetiva, capitalização contínua (1.1.1–1.1.3)", "C"),
 ("A05", "01", "Anuidades e perpetuidades; contas só com a calculadora da tela (1.1.4)", "C"),
 ("A06", "01", "Estatística e probabilidade: médias, desvio, covariância, correlação, normal/lognormal/t; retorno e variância de carteira (1.2–1.3)", "C"),
 ("A07", "01", "Amostragem, IC, testes de hipótese, regressão, R², ANOVA (1.4–1.5) · revisão rápida de Econometria", "C"),
 ("A08", "05", "Mercado primário × secundário; bolsa × balcão; formador de mercado; tipos de ordem; liquidação (5.1.1–5.1.5)", "T"),
 ("A09", "05", "Ofertas públicas: garantia firme, melhores esforços, leilão holandês, bookbuilding, lote suplementar e adicional, roadshow (5.1.6–5.1.7)", "T"),
 ("A10", "05", "Operações na B3: venda a descoberto, aluguel, conta margem, chamada de margem; Nível 1, Nível 2, Novo Mercado (5.1.8)", "T"),
 ("A11", "05", "Índices: Ibovespa, IBrX, IGC, ISE, IFIX, IDIV, SMLL…; família IMA; S&P 500, MSCI, EMBI (5.2)", "N"),
 ("A12", "05", "Ações: ON, PN, units, ADR, BDR; valores nominal, patrimonial, de liquidação e de mercado; ROE e DuPont (5.3)", "C"),
 ("A13", "05", "Renda fixa: prazo, cupom, PU, prêmio e deságio, preço limpo e sujo, marcação na curva × mercado, taxa a termo (5.4.1–5.4.2)", "C"),
 ("A14", "05", "Títulos públicos: LTN, LFT, NTN-B, NTN-F; cálculo de PU (5.4.3.2)", "C"),
 ("A15", "05", "Títulos privados: CDB, LF, debêntures, NP, CCB, CRI, CRA, LCI, LCA, LIG, CPR, CDCA, DPGE, compromissadas; ESG bonds (5.4.3.3–5.4.3.5)", "T"),
 ("A16", "05", "Análise de crédito: 5 Cs, garantias, ratings (Moody's, S&P, Fitch) e seus riscos (5.4.4)", "T"),
 ("A17", "05", "Derivativos 1: termo e futuro, ajuste diário, margem, formação de preço, contratos de DI, dólar e Ibovespa (5.6.1–5.6.2)", "C"),
 ("A18", "05", "Derivativos 2: opções de compra e venda, europeia × americana, moneyness, payoff, lucro e ponto de equilíbrio (5.6.3.1–5.6.3.3)", "C"),
 ("A19", "05", "Derivativos 3: estratégias (trava, straddle, strangle, borboleta, box, collar), barreiras, Black-Scholes e gregas (5.6.3.4–5.6.3.7)", "C"),
 ("A20", "05", "Swaps; investimentos alternativos; best execution, soft dollar, rateio de ordens e erros de operação (5.5, 5.6.4, 5.7)", "T"),
 ("A21", "06", "Utilidade esperada: aversão, neutralidade e propensão ao risco; dominância estocástica (6.1)", "T"),
 ("A22", "06", "Diversificação e fronteira eficiente: carteiras de 2 e 3 ativos, variância mínima, carteira ótima (6.2)", "C"),
 ("A23", "06", "Ativo livre de risco: teorema da separação, CML, alavancagem; risco sistemático × não sistemático; beta e linha característica (6.3–6.5)", "C"),
 ("A24", "06", "CAPM e SML, críticas; modelos de índice, multifatoriais e APT (6.6.1, 6.7–6.8)", "C"),
 ("A25", "06", "Valuation: Gordon e DDM de vários estágios, FCFE, FCFF, múltiplos (P/L, P/VPA, EV/EBITDA, PEG, dividend yield) (6.6.2–6.6.4)", "C"),
 ("A26", "03", "Balanço, DRE, DFC e notas explicativas; EBITDA e NOPAT (3.1, 3.2.1)", "T"),
 ("A27", "03", "Indicadores de liquidez, solvência e rentabilidade; manipulação de receita, caixa e indicadores (3.2.2–3.3)", "C"),
 ("A28", "04", "Orçamento de capital (payback, VPL, TIR); estrutura de capital, Modigliani-Miller, alavancagens, custo de capital e WACC (4.1–4.2)", "C"),
 ("A29", "04", "Proventos (dividendos, JCP, bonificação, subscrição), desdobramento e grupamento, recompra, política de dividendos; reestruturações; governança (4.3–4.5)", "T"),
 ("A30", "07", "Finanças comportamentais: teoria do prospecto, vieses cognitivos e emocionais, anomalias de mercado (7)", "T"),
 ("A31", "08", "Processo de gestão e IPS do investidor individual: perfil, fases da vida, objetivos de retorno e risco, restrições (8.1–8.2)", "T"),
 ("A32", "08", "IPS institucional: fundos de pensão BD, CD e CV, ALM, metas atuariais; PGBL e VGBL; seguradoras (8.3)", "T"),
 ("A33", "09", "Gestão ativa, passiva e semi-ativa; alocação estratégica × tática; dinâmica × estática; processo de alocação (9.1)", "T"),
 ("A34", "09+11+12", "Bloco ESG completo: estratégias ESG e Guias ANBIMA (9.2); conceitos, GRI, SASB, TCFD, PRI, ODS (11.2); normas CMN e CVM de ESG (12.1.11)", "N"),
 ("A35", "10", "Fintechs, blockchain e DLT, HFT, robo-advisors, algoritmos, machine learning, Open Finance, sandbox, RegTech (10)", "T"),
 ("A36", "12", "Lei 6.385/76 e crimes contra o mercado; Resolução CVM 62: manipulação, spoofing, layering, insider, front running, churning (12.1.1, 12.1.10)", "N"),
 ("A37", "12", "Fundos no Código Civil e Resolução CVM 175 (1): condomínio, classes e subclasses, cotas, divulgação, assembleias (12.1.2, 12.1.4.1–12.1.4.4)", "N"),
 ("A38", "12", "Resolução CVM 175 (2): prestadores, taxas, vedações, despesas, PL negativo; Resolução CVM 21: administrador e gestor (12.1.3, 12.1.4.5–12.1.4.9)", "N"),
 ("A39", "12", "Resolução CVM 160 (ofertas), Resolução CVM 30 (investidor qualificado e profissional), CMN 4.994 (EFPC), CMN 5.272, previdência (12.1.5–12.1.9)", "N"),
 ("A40", "12", "Compliance e segregação; lavagem de dinheiro (Lei 9.613 e Resolução CVM 50); tributação de ações e de renda fixa (12.2–12.4)", "N"),
 ("A41", "11", "Princípios éticos; regras e procedimentos de certificação ANBIMA: obtenção, vencimento e renovação (11.1, 11.3)", "N"),
 ("A42", "11", "Código de Ofertas Públicas; Código de Administração e Gestão de Recursos de Terceiros: gestão, crédito privado, private, riscos, precificação (11.4.1–11.4.2)", "N"),
 ("A43", "11", "Regras e procedimentos do Código; anexos de private, carteiras administradas, fundos e FIF; Código de Serviços Qualificados (custódia, controladoria) (11.4.3–11.4.8)", "N"),
]
story.append(tabela([["Aula", "Mód.", "Conteúdo (itens do programa)", "Tipo"]] + [list(a) for a in A],
                    [1.2 * cm, 1.5 * cm, 13.0 * cm, 1.1 * cm]))

# ------------------------------------------------------------------ 7. Cronograma
story.append(PageBreak())
P("7. Cronograma semana a semana (prova em 04/02/2027)", h2)
P("Para antecipar em três semanas, o plano passa a ter <b>2h30 por dia</b> (9h30–12h) e coloca <b>duas aulas</b> nos "
  "dias de assuntos em que você já tem base (Economia e Quant) e nos de conteúdo curto. Nas semanas de Natal e "
  "Ano-Novo, os dias 24, 25 e 31/12 e 01/01 ficam livres. Os simulados completos são os da Rafael Toro.", tx)
S = [
 ["Nº", "Datas", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Foco"],
 ["0", "04–05/12", "—", "—", "—", "—", "Diagnóst.", "Inscrever", "Ver de onde você parte"],
 ["1", "07–12/12", "A01+A02", "A03+A04", "A05+A06", "A07+A08", "A09", "A10 + T01", "Economia, Quant, abre 05"],
 ["2", "14–19/12", "A11", "A12", "A13", "A14", "A15", "A16 + T01", "Ações e renda fixa"],
 ["3", "21–26/12", "A17", "A18", "A19", "Natal", "Natal", "A20 + T01", "Derivativos"],
 ["4", "28/12–02/01", "A21+A22", "A23", "A24", "Folga", "Folga", "A25+A26", "Carteiras e valuation"],
 ["5", "04–09/01", "A27", "A28", "A29", "A30+A31", "A32+A33", "A34 + T01", "Finanças corp., IPS, alocação"],
 ["6", "11–16/01", "A35+A36", "A37", "A38", "A39", "A40", "A41+A42", "Legislação e ética"],
 ["7", "18–23/01", "A43", "T01 (resto)", "Normas", "Normas", "Reforço", "<b>Simul. 02</b>", "Fechar o conteúdo"],
 ["8", "25–30/01", "Corrigir", "Reforço", "<b>Simul. 03</b>", "Corrigir", "Reforço", "<b>Simul. 04</b>", "Erros e normas"],
 ["9", "01–04/02", "<b>Simul. 05</b>", "Corrigir", "Leve", "<b>PROVA</b>", "", "", "Qui, 04/02/2027"],
]
cw = [0.9 * cm, 2.1 * cm] + [1.72 * cm] * 6 + [3.48 * cm]
story.append(tabela(S, cw, fs=7.8))
P("<b>T01</b> = questões do Simulado 01 da Rafael Toro (a versão com espaço para resolução) dos módulos já estudados, em "
  "modo aprendizado: pode consultar a aula, mas escreve a resolução e marca o que consultou.", sm)
story.append(Spacer(1, 0.2 * cm))

P("Simulados e metas", h3)
story.append(tabela([["Simulado", "Data", "Formato", "Meta"],
                     ["Diagnóstico (meu)", "Sex 04/12", "30 questões de todos os módulos, sem estudar", "Só medir"],
                     ["Toro 01 (aprendizado)", "Sábados das semanas 1–5 e ter 19/01", "Por módulo, escrevendo a resolução; pode consultar", "Aprender"],
                     ["Toro 02", "Sáb 23/01", "60 questões, 2h30, sem consulta, calculadora da tela", "≥ 40 (67%)"],
                     ["Toro 03", "Qua 27/01", "60 questões, 2h30", "≥ 42 (70%)"],
                     ["Toro 04", "Sáb 30/01", "60 questões, 2h30", "≥ 44 (73%)"],
                     ["Toro 05", "Seg 01/02", "60 questões, 2h30", "≥ 46 (77%)"],
                     ["Toro 06", "Reserva", "Só se adiar a prova", "—"]],
                    [3.4 * cm, 4.0 * cm, 6.4 * cm, 3.0 * cm]))
story.append(Spacer(1, 0.25 * cm))
story.append(caixa("<b>Regra de decisão da data:</b> se os simulados 03 e 04 passarem de 44 acertos, mantenha 04/02. "
                   "Se ficarem entre 40 e 43, adie uma semana (11/02) e use o Toro 06. Se ficarem abaixo de 40, volte "
                   "para a data do fim de fevereiro. A remarcação vai até 3 dias úteis antes da prova, então decida até "
                   "sexta, 29/01.", cor=AMBAR, fundo=colors.HexColor("#FDF3E1")))

P("8. Agenda geral (acordando às 8h)", h2)
G = [["Horário", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"],
     ["8h00–8h15", "Devocional", "Devocional", "Devocional", "Devocional", "Devocional", "Devocional", "Devocional"],
     ["8h15–9h00", "Treino", "Treino", "Treino", "Treino", "Treino", "Pliometria", "Livre"],
     ["9h00–9h30", "Banho, café", "Banho, café", "Banho, café", "Banho, café", "Banho, café", "Banho, café", ""],
     ["9h30–12h00", "<b>CFG</b>", "<b>CFG</b>", "<b>CFG</b>", "<b>CFG</b>", "<b>CFG</b>", "<b>CFG</b> (até 12h30)", "Perna na academia"],
     ["12h00–12h30", "Almoço", "Almoço", "Almoço", "Almoço", "Almoço", "Almoço", ""],
     ["13h00–19h00", "Estágio", "Estágio", "Estágio", "Estágio", "Estágio", "Livre", "Livre"],
     ["19h30–20h30", "Jantar", "Jantar", "Jantar", "Jantar", "Jantar", "Livre", "Livre"],
     ["20h30–21h30", "TOEFL (opcional)", "TOEFL (opcional)", "TOEFL (opcional)", "TOEFL (opcional)", "Livre", "Livre", "Livre"],
     ["23h30–0h", "Dormir", "Dormir", "Dormir", "Dormir", "Dormir", "Dormir", "Dormir"]]
story.append(tabela(G, [2.3 * cm] + [2.07 * cm] * 7, fs=7.6))
P("O treino de calistenia e a pliometria passam das 6h para as 8h15. Para dormir 8 horas e acordar às 8h, o ideal "
  "é deitar por volta das 23h30–0h. O deslocamento até o estágio sai às 12h30; se o trajeto de casa for maior que 30 "
  "minutos, encurte o bloco de CFG até 11h45 e use o sábado para compensar.", sm)

n0 = len(story)
P("Próximos passos", h3)
B("Hoje: diagnóstico de 30 questões (o PDF já está com você). Me mande as letras e os chutes.")
B("Sábado, 05/12: fazer a inscrição no ANBIMA Edu e marcar a prova para <b>quinta, 04/02/2027</b> (pagar em até 7 dias).")
B("Segunda, 07/12: Aulas A01 e A02 (SFN, taxas e índices).")
B("TOEFL: sem o vôlei e o pilates, as noites de segunda a quinta (20h30–21h30) ficam livres para ele, se você quiser estudar os dois juntos.")
bloco = story[n0:]; del story[n0:]; story.append(KeepTogether(bloco))


def rodape(c, d):
    c.setFont("DV", 7.5); c.setFillColor(TXT2)
    c.drawString(1.8 * cm, 1.0 * cm, "Plano de estudo · CFG ANBIMA · versão 2 (prova em 04/02/2027) · Programa Detalhado vigente desde 30/07/2026")
    c.drawRightString(A4[0] - 1.8 * cm, 1.0 * cm, str(d.page))


SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.5 * cm,
                  bottomMargin=1.6 * cm, title="Plano de estudo: CFG ANBIMA").build(story, onFirstPage=rodape,
                                                                                   onLaterPages=rodape)
print(SAIDA)
