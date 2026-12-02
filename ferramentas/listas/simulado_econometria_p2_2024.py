#!/usr/bin/env python3
"""Simulado: P2 de Econometria (2024/II, noturno), enviada pelo Eduardo em 02/12/2026.
Enunciados redigitados (sem as marcas de correção do original). V ou F com 5 linhas;
cada questão aberta (ou item aberto) com uma folha de quadriculado de 5 mm. Sem gabarito.
Uso (na raiz do repositório): python3 ferramentas/listas/simulado_econometria_p2_2024.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
from base import *  # noqa
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Flowable,
                                KeepTogether, PageBreak, Preformatted)
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("DVM", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"))
SAIDA = "public/arquivos/Simulado_Econometria_P2_2024.pdf"
mono = ParagraphStyle("mono", fontName="DVM", fontSize=8.2, leading=10.4)
enun = ParagraphStyle("en", parent=item, fontSize=10.5, leading=14.5, spaceAfter=4)
qst = ParagraphStyle("qst", parent=qh, spaceBefore=2)


class GradeCheia(Flowable):
    """Quadriculado de 5 mm que ocupa o resto da página."""
    def wrap(self, aw, ah_):
        self.w = aw; self.h = max(ah_ - 0.3 * cm, 2 * cm); return aw, self.h

    def draw(self):
        c = self.canv; p = 0.5 * cm
        n = int(self.w / p); m = int(self.h / p)
        c.setStrokeColor(colors.HexColor("#CCD8E8")); c.setLineWidth(0.35)
        for i in range(n + 1): c.line(i * p, 0, i * p, m * p)
        for j in range(m + 1): c.line(0, j * p, n * p, j * p)


class Linhas(Flowable):
    def __init__(self, n=5):
        super().__init__(); self.n = n; self.h = n * 0.9 * cm + 0.2 * cm

    def wrap(self, aw, ah_):
        self.w = aw; return aw, self.h

    def draw(self):
        c = self.canv; c.setStrokeColor(colors.HexColor("#C8C8C8")); c.setLineWidth(0.5)
        for k in range(self.n):
            y = self.h - (k + 1) * 0.9 * cm
            c.line(0, y, self.w, y)


def tabela_mqo(linhas_coef, linhas_est, extra):
    """Saída do gretl: tabela de coeficientes + estatísticas + teste."""
    st = ParagraphStyle("tc", fontName="DV", fontSize=8.3, leading=10.5)
    stb = ParagraphStyle("tcb", parent=st, fontName="DVB")
    rows = [[Paragraph("", st)] + [Paragraph(f"<i>{h}</i>", st) for h in ("Coeficiente", "Erro padrão", "razão-t", "p-valor")]]
    rows += [[Paragraph(c, st)] + [Paragraph(v, st) for v in vs] for c, *vs in linhas_coef]
    t1 = Table(rows, colWidths=[4.2 * cm, 2.6 * cm, 2.6 * cm, 2.2 * cm, 2.2 * cm])
    t1.setStyle(TableStyle([("ALIGN", (1, 0), (-1, -1), "RIGHT"), ("TOPPADDING", (0, 0), (-1, -1), 1),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    t2 = Table([[Paragraph(a, st), Paragraph(b, st), Paragraph(c, st), Paragraph(d, st)] for a, b, c, d in linhas_est],
               colWidths=[4.2 * cm, 2.6 * cm, 4.2 * cm, 2.6 * cm])
    t2.setStyle(TableStyle([("ALIGN", (1, 0), (1, -1), "RIGHT"), ("ALIGN", (3, 0), (3, -1), "RIGHT"),
                            ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    corpo = [[x] for x in extra[0]] + [[t1], [Spacer(1, 4)], [t2], [Spacer(1, 4)]] + [[Paragraph(x, stb if i == 0 else st)] for i, x in enumerate(extra[1])]
    caixa = Table(corpo, colWidths=[16.6 * cm])
    caixa.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#555555")),
                               ("LEFTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 1),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    return caixa


def vf(letra, pts, texto):
    return KeepTogether([Paragraph(f"<b>{letra})</b> <b>({pts})</b> {texto}", enun),
                         Paragraph("(&nbsp;&nbsp;&nbsp;) V &nbsp;&nbsp;&nbsp; (&nbsp;&nbsp;&nbsp;) F &nbsp;&nbsp; Justificativa:", quad),
                         Linhas(5), Spacer(1, 0.25 * cm)])


def folha(*conteudo):
    """Uma folha: enunciado no topo e quadriculado até o fim da página."""
    s.append(PageBreak())
    for c in conteudo: s.append(c)
    s.append(Spacer(1, 0.15 * cm))
    s.append(GradeCheia())


s = []
s.append(Paragraph("UNIVERSIDADE FEDERAL DE GOIÁS – UFG · FACE", inst))
s.append(Paragraph("Econometria · 2ª prova (2024/II, noturno)", center))
s.append(Paragraph("Simulado: P2 de Econometria", title))
s.append(Paragraph("Total 10 pontos · sem consultar · sem calculadora", sub))
s.append(Paragraph("<b>Instruções da prova original:</b> justifique sempre as suas respostas (resposta sem justificativa vale zero; "
                   "justificativa errada zera o item), inclusive quando marcar Verdadeiro. Use só o espaço de cada questão. "
                   "No fim do simulado estão as <b>dicas</b> que vêm impressas na prova.", quad))
s.append(Paragraph("Início: ______ h ______    Término: ______ h ______", quad))
s.append(Spacer(1, 0.2 * cm))

s.append(Paragraph("<b>1. (Total: 4,0)</b> Responda Verdadeiro ou Falso (justifique suas respostas, inclusive quando marcar "
                   "Verdadeiro):", qst))
VF = [
    ("a", "Com multicolinearidade elevada o estimador de M.Q.O. deixa de ter variância mínima entre todos os estimadores "
          "lineares, uma vez que o problema infla esta variância."),
    ("b", "Uma das consequências da multicolinearidade é a obtenção de altos valores das razões t, que tendem a cair na área "
          "de rejeição da hipótese nula."),
    ("c", "Considerando o modelo de regressão Ŷ = β̂₁ + β̂₂X₂ + β̂₃X₃ + β̂₄X₄, estimado sobre uma base de 30 observações, a "
          "Soma de Quadrado dos Resíduos possui n − 2 graus de liberdade, onde n é a quantidade de observações."),
    ("d", "Seja a série temporal Y<sub>t</sub> expressa pela equação Y<sub>t</sub> = 1 − 0,5Y<sub>t−1</sub> + 0,4Y<sub>t−2</sub> "
          "− 0,2Y<sub>t−3</sub>. Esta série apresenta um comportamento de estacionariedade."),
    ("e", "Os resíduos de um modelo de M.Q.O. permanecem estacionários se temos um problema de multicolinearidade elevada e "
          "imperfeita."),
    ("f", "Considere duas séries temporais Y<sub>t</sub> e X<sub>t</sub>, sendo a primeira estacionária e a segunda com uma "
          "tendência estocástica. O modelo dado por Ŷ<sub>t</sub> = β̂₁ + β̂₂X<sub>t</sub> + β̂₃Time + û<sub>t</sub> pode ser "
          "considerado válido."),
    ("g", "No modelo de regressão Ŷ<sub>i</sub> = β̂₁ + β̂₂X<sub>i</sub> + β̂₃Z<sub>i</sub> + β̂₄W<sub>i</sub> + û<sub>i</sub>, "
          "se existe <u>perfeita</u> colinearidade entre X<sub>i</sub> e W<sub>i</sub>, mas não entre X<sub>i</sub> e "
          "Z<sub>i</sub>, podemos obter os valores dos testes t e F para testar as significâncias."),
    ("h", "Quando os coeficientes de uma regressão por M.Q.O. forem altamente significativos, individualmente, mas a "
          "estatística F e o R² indicarem que o modelo como um todo tem um baixo poder explicativo, pode-se desconfiar da "
          "presença de multicolinearidade."),
]
for l, t in VF:
    s.append(vf(l, "0,50", t))

folha(Paragraph("<b>2. (Total: 0,75)</b> Suponha o modelo de regressão entre duas séries temporais: "
                "Y<sub>t</sub> = α + βX<sub>t</sub> + u<sub>t</sub>. Defina sob quais condições teremos uma regressão de "
                "curto prazo e sob quais condições teremos uma situação de cointegração.", enun))

folha(Paragraph("<b>3. (Total: 0,75)</b> Suponha uma série temporal Y<sub>t</sub> estacionária, com coeficiente de "
                "autocorrelação de primeira ordem igual a 0,60; de segunda ordem igual a −0,55; e de terceira ordem igual a "
                "0,20, e todos os demais estatisticamente iguais a zero. Além disso, suponha que a variância de Y<sub>t</sub> "
                "seja dada por V(Y<sub>t</sub>) = 1 e sua média seja igual a 5. Represente a matriz de autocorrelação para "
                "esta série até a terceira defasagem e explique seu comportamento.", enun))

ADF = """Teste Aumentado de Dickey-Fuller para ipca
testar para baixo a partir de 13 defasagens, critério AIC
tamanho da amostra: 152
hipótese nula de raiz unitária: a = 1

  teste com constante
  incluindo 8 defasagens de (1-L)ipca
  modelo: (1-L)y = b0 + (a-1)*y(-1) + ... + e
  valor estimado de (a - 1): -0,324972
  estatística de teste: tau_c(1) = -4,86697
  p-valor assintótico 3,791e-05
  coeficiente de 1ª ordem para e: 0,034
  diferenças defasadas: F(8, 142) = 4,741 [0,0000]"""
caixa_adf = Table([[Preformatted(ADF, mono)]], colWidths=[16.6 * cm])
caixa_adf.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#555555")), ("LEFTPADDING", (0, 0), (-1, -1), 6)]))
folha(Paragraph("<b>4. (Total: 0,50)</b> O quadro abaixo apresenta o resultado do teste de Dickey-Fuller Aumentado aplicado "
                "sobre uma série mensal de inflação medida pelo IPCA. Interprete e explique o resultado do teste.", enun),
      caixa_adf)

folha(Paragraph("<b>5. (Total: 0,50)</b> Seja o modelo de regressão simples dado por Y<sub>i</sub> = β₁ + β₂X<sub>i</sub> + "
                "u<sub>i</sub>. Suponha um caso de heterocedasticidade do tipo V(u<sub>i</sub>) = E(u<sub>i</sub>²) = "
                "σ²X<sub>i</sub>². Usando como peso X<sub>i</sub>, aplique mínimos quadrados ponderados sobre o modelo e "
                "verifique, passo a passo, se o novo resíduo é homocedástico.", enun))

# Questão 6
q6 = tabela_mqo(
    [("const", "1,010100", "0,0514600", "19,628", "0,0000"),
     ("l_producao_1", "−1,03544", "0,0184000", "−56,27", "0,0001"),
     ("l_cambio", "0,0577356", "0,0517357", "1,116", "0,2673")],
    [("Média var. dependente", "2,899885", "D.P. var. dependente", "0,419567"),
     ("Soma resíd. quadrados", "0,445357", "E.P. da regressão", "0,069201"),
     ("R-quadrado", "0,973369", "R-quadrado ajustado", "0,972797"),
     ("F(2, 93)", "2394,267", "P-valor(F)", "1,04e−80"),
     ("Log da verossimilhança", "121,6968", "Critério de Akaike", "−237,3936"),
     ("Critério de Schwarz", "−229,7005", "Critério Hannan-Quinn", "−234,2839"),
     ("rô", "0,018052", "Durbin-Watson", "1,955771")],
    ([Paragraph("<b>Modelo 1: MQO, usando as observações 1997:08–2005:07 (T = 96)</b>", mono),
      Paragraph("Variável dependente: l_desemprego", mono),
      Paragraph("Erros padrão HAC, largura de banda 3, Núcleo de Bartlett", mono)],
     ["Teste LM para autocorrelação até a ordem 12 –",
      "Hipótese nula: sem autocorrelação",
      "Estatística de teste: LMF = 1,23144",
      "com p-valor = P(F(12, 81) > 1,23144) = 0,276593"]))
enun6 = Paragraph("<b>6. (Total: 1,50)</b> O quadro abaixo mostra a estimativa de um modelo por MQO do logaritmo da taxa de "
                  "desemprego em função do logaritmo do índice de produção industrial, com uma defasagem, e do logaritmo da "
                  "taxa de câmbio (R$/U$), todos com dados mensais. Com base nos resultados apresentados, responda às questões "
                  "abaixo, sempre justificando.", enun)
nota6 = Paragraph("<i>(Na prova original os itens da questão 6 são a, b e d; não existe item c.)</i>", quad)
folha(enun6, q6, Spacer(1, 0.2 * cm), nota6,
      Paragraph("<b>a) (0,50)</b> Existe evidência de autocorrelação residual no modelo estimado?", enun))
folha(Paragraph("<b>6b) (0,50)</b> Explique a diferença entre o teste de Breusch-Godfrey realizado e um teste feito por meio "
                "do correlograma dos resíduos.", enun))
folha(Paragraph("<b>6d) (0,50)</b> Que tipo de resultado seria esperado para a constante caso o modelo fosse estimado em "
                "primeiras diferenças?", enun))

# Questão 7
q7 = tabela_mqo(
    [("const", "63,8413", "1,44548", "44,17", "0,0001"),
     ("renda", "0,150000", "0,036909", "4,064", "0,0001"),
     ("idade", "−0,238997", "0,0387315", "−6,171", "0,0001"),
     ("metropolitana", "0,681895", "0,760463", "0,8967", "0,3699"),
     ("renda*metropolitana", "−0,300000", "0,040252", "−7,453", "0,0001")],
    [("Média var. dependente", "55,06838", "D.P. var. dependente", "24,83491"),
     ("Soma resíd. quadrados", "5373803", "E.P. da regressão", "24,58474"),
     ("R-quadrado", "0,020486", "R-quadrado ajustado", "0,020046"),
     ("F(4, 8891)", "46,48840", "P-valor(F)", "1,00e−38"),
     ("Log da verossimilhança", "−41106,49", "Critério de Akaike", "82222,98"),
     ("Critério de Schwarz", "82258,44", "Critério Hannan-Quinn", "82235,05")],
    ([Paragraph("<b>Modelo 2: MQO, usando as observações 1–8896</b>", mono),
      Paragraph("Variável dependente: pets", mono)],
     ["Teste de White para a heteroscedasticidade –",
      "Hipótese nula: sem heteroscedasticidade",
      "Estatística de teste: LM = 16,1365",
      "com p-valor = P(Qui-quadrado(11) > 16,1365) = 0,13614"]))
enun7 = Paragraph("<b>7. (Total: 2,00)</b> O quadro abaixo apresenta o resultado da estimativa por M.Q.O. da proporção de "
                  "domicílios que possuem animais de estimação em um conjunto de bairros (%), em função do nível de renda per "
                  "capita do bairro (R$), da idade média dos moradores, de uma dummy de valor 1 para bairros de região "
                  "metropolitana e de valor zero em caso contrário, e de uma multiplicativa entre a renda e a região "
                  "metropolitana. Com base nestes resultados, responda às questões abaixo, sempre justificando.", enun)
folha(enun7, q7, Spacer(1, 0.2 * cm), Paragraph("<b>a) (0,50)</b> Explique e interprete o resultado do teste de White.", enun))
folha(Paragraph("<b>7b) (0,50)</b> Interprete o efeito marginal da renda per capita.", enun))
folha(Paragraph("<b>7c) (0,50)</b> Se o modelo tivesse sido estimado com erros padrão robustos de White, podemos dizer que os "
                "valores obtidos para o R-quadrado e o R-quadrado ajustado seriam potencialmente maiores ou menores em "
                "relação ao modelo original apresentado?", enun))
folha(Paragraph("<b>7d) (0,50)</b> Teste a hipótese nula de que todos os coeficientes de inclinação são conjuntamente iguais "
                "a zero, ao nível de 5% de significância.", enun))

# Dicas (como na prova)
s.append(PageBreak())
s.append(Paragraph("Dicas (impressas na prova)", ah))
for d in ["<b>Multicolinearidade:</b> correlação excessiva entre as variáveis explicativas.",
          "<b>Heterocedasticidade:</b> variância inconstante dos resíduos.",
          "<b>Autocorrelação residual:</b> resíduos autocorrelacionados no tempo.",
          "<b>Eficiência:</b> não tendencioso e variância mínima.",
          "<b>Consistência:</b> tende ao parâmetro populacional quando a amostra aumenta.",
          "<b>Série não estacionária:</b> série com tendência."]:
    s.append(Paragraph(d, item))
s.append(Spacer(1, 0.3 * cm))
st = ParagraphStyle("dk", fontName="DV", fontSize=10, leading=13, alignment=1)
tb = Table([[Paragraph("t = β̂ / σ̂<sub>β̂</sub>, com n − k graus de liberdade", st), ""],
            [Paragraph("ΣY = nβ̂₁ + β̂₂ΣX", st), Paragraph("ΣXY = β̂₁ΣX + β̂₂ΣX²", st)]],
           colWidths=[8.5 * cm, 8.5 * cm])
tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#555555")), ("TOPPADDING", (0, 0), (-1, -1), 5),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
s.append(tb)


def rodape(c, d):
    c.setFont("DV", 8); c.setFillGray(0.5)
    c.drawString(2 * cm, 1.0 * cm, "Simulado · Econometria · P2 2024/II (noturno)")
    c.drawRightString(A4[0] - 2 * cm, 1.0 * cm, str(d.page))


SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
                  title="Simulado: P2 de Econometria (2024/II)").build(s, onFirstPage=rodape, onLaterPages=rodape)
print(SAIDA)
