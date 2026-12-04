#!/usr/bin/env python3
"""Simulado diagnóstico da CFG: 30 questões de 4 alternativas, distribuídas pelos 12 módulos na proporção dos pesos.
O PDF (public/arquivos) NÃO tem gabarito. O gabarito fica em ferramentas/gabaritos/Gabarito_Diagnostico_CFG.txt.
Uso (na raiz do repositório): python3 ferramentas/estudos/diagnostico_cfg.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base  # noqa: F401
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4

SAIDA = "public/arquivos/Diagnostico_CFG.pdf"
GAB = "ferramentas/gabaritos/Gabarito_Diagnostico_CFG.txt"
NAVY = colors.HexColor("#14213D"); FUNDO = colors.HexColor("#F3F5F9"); TRILHO = colors.HexColor("#E3E7EE")
h1 = ParagraphStyle("h1", fontName="DVB", fontSize=18, leading=23, textColor=NAVY, spaceAfter=3)
sm = ParagraphStyle("sm", fontName="DV", fontSize=8.8, leading=12, textColor=colors.HexColor("#5B6475"))
tx = ParagraphStyle("tx", fontName="DV", fontSize=10, leading=14.3, spaceAfter=3)
qs = ParagraphStyle("qs", parent=tx, fontName="DV", spaceBefore=9, spaceAfter=3)
al = ParagraphStyle("al", parent=tx, leftIndent=22, firstLineIndent=-16, spaceAfter=1.5)

# (módulo, enunciado, [A, B, C, D], resposta, explicação curta)
Q = [
 ("01", "Uma aplicação rende 1% ao mês em juros compostos. A taxa anual equivalente é, aproximadamente:",
  ["12,00%", "12,68%", "13,00%", "11,36%"], "B", "(1,01)^12 − 1 = 12,68%. 12% seria juros simples (taxa proporcional)."),
 ("02", "O órgão normativo máximo do Sistema Financeiro Nacional, responsável por fixar as diretrizes das políticas "
  "monetária, de crédito e cambial, é o:",
  ["Banco Central do Brasil", "Comissão de Valores Mobiliários", "Conselho Monetário Nacional", "Comitê de Política Monetária"],
  "C", "O CMN é o órgão normativo; o BC e a CVM são supervisores/executores; o Copom define a meta da Selic."),
 ("05", "A Letra do Tesouro Nacional (LTN) é um título:",
  ["prefixado, sem cupom, que paga R$ 1.000 no vencimento", "pós-fixado à Selic, sem cupom",
   "atrelado ao IPCA, com cupons semestrais", "prefixado, com cupons semestrais de 10% a.a."],
  "A", "LTN = prefixado sem cupom. LFT = Selic; NTN-B = IPCA + cupom; NTN-F = prefixado com cupom de 10% a.a."),
 ("06", "Pelo CAPM, se a taxa livre de risco é 10% a.a., o retorno esperado do mercado é 15% a.a. e o beta da ação é "
  "1,2, o retorno exigido da ação é:",
  ["16% a.a.", "18% a.a.", "15% a.a.", "12% a.a."], "A", "10% + 1,2 × (15% − 10%) = 16%."),
 ("09", "Uma estratégia de gestão passiva tem como objetivo principal:",
  ["superar o índice de referência com apostas em ações subavaliadas", "replicar o desempenho de um índice de referência com baixo custo",
   "mudar a alocação conforme as previsões de curto prazo", "zerar o risco de mercado da carteira"],
  "B", "Passiva = replicar o benchmark (tracking error baixo, custo baixo)."),
 ("12", "Usar informação relevante ainda não divulgada ao mercado, da qual se tenha conhecimento, para obter vantagem "
  "negociando valores mobiliários, configura:",
  ["manipulação de mercado", "exercício irregular de cargo", "uso indevido de informação privilegiada (insider trading)", "front running"],
  "C", "Lei 6.385/76, art. 27-D. Front running é se antecipar às ordens de clientes."),
 ("11", "A estrutura conhecida como TCFD orienta as empresas a divulgar principalmente:",
  ["indicadores de diversidade no conselho", "riscos e oportunidades financeiras relacionados ao clima",
   "a política de dividendos", "dados sobre lavagem de dinheiro"],
  "B", "TCFD = Task Force on Climate-related Financial Disclosures."),
 ("05", "Em uma oferta pública com regime de garantia firme, o coordenador:",
  ["só distribui as ações que conseguir vender, sem compromisso", "se obriga a subscrever as ações que não forem vendidas ao mercado",
   "define o preço por leilão holandês, obrigatoriamente", "pode cancelar a oferta se a demanda for baixa, sem custo"],
  "B", "Garantia firme: a instituição fica com o saldo não colocado. Melhores esforços: sem esse compromisso."),
 ("01", "Um título paga R$ 1.200 por ano para sempre. Com taxa de desconto de 8% a.a., o seu valor presente é:",
  ["R$ 9.600", "R$ 12.000", "R$ 15.000", "R$ 16.200"], "C", "Perpetuidade: 1.200 / 0,08 = 15.000."),
 ("09", "A alocação estratégica de ativos se diferencia da tática porque a estratégica:",
  ["define os pesos de longo prazo das classes de ativos, conforme os objetivos e restrições do investidor",
   "faz desvios de curto prazo para aproveitar oportunidades de mercado", "é usada só em fundos de ações",
   "não considera o perfil de risco do investidor"],
  "A", "Estratégica = pesos-alvo de longo prazo (vem do IPS). Tática = desvios temporários em torno deles."),
 ("04", "Um projeto exige investimento de R$ 1.000 hoje e gera um único fluxo de R$ 1.210 daqui a 2 anos. Com custo "
  "de capital de 10% a.a., o VPL do projeto é:",
  ["−R$ 10", "R$ 0", "R$ 100", "R$ 210"], "B", "1.210 / 1,1² = 1.000 → VPL = 0 (a TIR é exatamente 10%)."),
 ("06", "O risco que pode ser reduzido ou eliminado pela diversificação da carteira é o:",
  ["risco de mercado", "risco sistemático", "risco medido pelo beta", "risco não sistemático (específico)"],
  "D", "Diversificação elimina o risco específico; o sistemático (beta, mercado) permanece."),
 ("07", "Um investidor vende rapidamente as ações que subiram e mantém por muito tempo as que caíram, esperando "
  "recuperar o prejuízo. Esse comportamento é chamado de:",
  ["ancoragem", "excesso de confiança", "efeito disposição", "viés de disponibilidade"],
  "C", "Efeito disposição, ligado à aversão à perda da teoria do prospecto."),
 ("08", "Na política de investimento (IPS) de um investidor individual, NÃO é uma restrição:",
  ["a necessidade de liquidez", "o horizonte de tempo", "a tributação", "o objetivo de retorno"],
  "D", "Objetivos = retorno e risco. Restrições = horizonte, liquidez, aspectos legais, tributos e circunstâncias especiais."),
 ("05", "Quando as taxas de juros de mercado sobem, o preço de um título prefixado já emitido:",
  ["sobe, porque o cupom passa a valer mais", "não muda até o vencimento", "cai, porque o fluxo é descontado a uma taxa maior",
   "sobe, se o título não tiver cupom"],
  "C", "Preço e taxa andam em sentidos opostos: taxa maior → valor presente menor."),
 ("12", "Segundo a Resolução CVM 30, a pessoa física é considerada investidor qualificado quando atesta, por escrito, "
  "possuir investimentos financeiros superiores a:",
  ["R$ 300 mil", "R$ 1 milhão", "R$ 5 milhões", "R$ 10 milhões"],
  "B", "Qualificado: acima de R$ 1 milhão. Profissional: acima de R$ 10 milhões."),
 ("03", "Uma empresa tem ativo circulante de R$ 500 mil (dos quais R$ 100 mil em estoques) e passivo circulante de "
  "R$ 400 mil. A sua liquidez corrente é:",
  ["1,00", "1,25", "0,80", "2,25"], "B", "AC / PC = 500 / 400 = 1,25. (Liquidez seca seria (500 − 100) / 400 = 1,00.)"),
 ("02", "A taxa calculada pela média das operações de um dia entre instituições financeiras, registradas na B3, que "
  "serve de referência para o CDB pós-fixado, é a:",
  ["Taxa DI", "Selic meta", "TR", "TLP"],
  "A", "Taxa DI (CDI): operações interbancárias de um dia. A Selic over vem das compromissadas com títulos públicos."),
 ("09", "No investimento ESG, a estratégia de excluir da carteira setores ou empresas por critérios como armas, tabaco "
  "ou carvão é chamada de:",
  ["filtro positivo (best-in-class)", "filtro negativo (negative screening)", "investimento de impacto", "engajamento"],
  "B", "Filtro negativo = exclusão. Best-in-class escolhe os melhores de cada setor."),
 ("05", "Uma empresa listada no Novo Mercado da B3:",
  ["pode emitir ações ordinárias e preferenciais", "só pode ter ações ordinárias (com direito a voto)",
   "está dispensada de ter conselheiros independentes", "não precisa divulgar demonstrações em inglês nem em português"],
  "B", "Novo Mercado: capital formado só por ações ON. O Nível 2 permite PN."),
 ("06", "Uma ação deve pagar dividendo de R$ 2,00 no próximo ano, com crescimento constante de 4% a.a. para sempre. "
  "Com retorno exigido de 12% a.a., o valor justo pelo modelo de Gordon é:",
  ["R$ 16,67", "R$ 25,00", "R$ 50,00", "R$ 18,00"], "B", "P = D1 / (k − g) = 2 / (0,12 − 0,04) = 25."),
 ("11", "Os Princípios para o Investimento Responsável (PRI) são:",
  ["uma lei brasileira que obriga os fundos a investir em ESG", "uma iniciativa de investidores apoiada pela ONU, de adesão voluntária",
   "um índice de ações da B3", "uma norma da CVM sobre o Formulário de Referência"],
  "B", "O PRI é uma rede de investidores apoiada pela ONU; a adesão é voluntária."),
 ("08", "Para quem faz a declaração completa do Imposto de Renda, o plano de previdência que permite deduzir as "
  "contribuições da base de cálculo, até 12% da renda bruta tributável, é o:",
  ["VGBL", "PGBL", "Tesouro Direto", "FGTS"],
  "B", "PGBL: deduz até 12%, mas o IR incide sobre todo o valor resgatado. VGBL: IR só sobre os rendimentos."),
 ("01", "Uma carteira tem 50% em um ativo com desvio-padrão de 10% e 50% em outro com desvio-padrão de 20%. Se a "
  "correlação entre eles é −1, o desvio-padrão da carteira é:",
  ["0%", "5%", "15%", "11,2%"], "B", "Com ρ = −1: σ = |0,5 × 10% − 0,5 × 20%| = 5%."),
 ("10", "O sandbox regulatório é:",
  ["um ambiente em que empresas testam produtos inovadores por prazo determinado, com regras flexibilizadas e supervisão do regulador",
   "um sistema de liquidação de títulos públicos", "uma moeda digital emitida pelo Banco Central",
   "um algoritmo de negociação de alta frequência"],
  "A", "Sandbox = ambiente experimental supervisionado e temporário."),
 ("05", "Um investidor compra uma opção de compra (call) com preço de exercício de R$ 20, pagando prêmio de R$ 2. No "
  "vencimento, a ação vale R$ 25. O lucro por ação, desconsiderando custos, é:",
  ["R$ 5", "R$ 3", "R$ 2", "−R$ 2"], "B", "Payoff = 25 − 20 = 5; lucro = 5 − 2 = 3."),
 ("11", "Diante de um conflito de interesses com um cliente, a conduta esperada do profissional de investimentos é:",
  ["ignorar o conflito se o ganho para o cliente for positivo", "identificar, mitigar e informar o conflito, priorizando o interesse do investidor",
   "resolver o conflito a favor da instituição", "recusar todos os clientes com perfil parecido"],
  "B", "Princípio geral dos códigos ANBIMA: transparência e prioridade ao interesse do investidor."),
 ("04", "Uma companhia faz um desdobramento (split) de 1 para 2. Para o acionista:",
  ["a quantidade de ações dobra, o preço tende a cair pela metade e o valor total investido não muda",
   "a quantidade dobra e o valor investido dobra", "recebe dividendos extras equivalentes ao split",
   "a quantidade cai pela metade e o preço dobra"],
  "A", "Split só divide as ações; o patrimônio do acionista não muda. O contrário é o grupamento (inplit)."),
 ("12", "No Brasil, as comunicações de operações suspeitas de lavagem de dinheiro (Lei 9.613/98) são enviadas ao:",
  ["Banco Central", "COAF (Conselho de Controle de Atividades Financeiras)", "CVM", "Receita Federal"],
  "B", "As pessoas obrigadas comunicam ao COAF."),
 ("09", "A gestão semi-ativa (indexação aprimorada) busca:",
  ["superar levemente o índice, mantendo baixo o desvio em relação a ele (tracking error)",
   "replicar o índice exatamente, sem nenhum desvio", "maximizar o retorno sem olhar para o índice",
   "investir só em ativos livres de risco"],
  "A", "Semi-ativa = ficar perto do índice, com pequenos desvios para tentar superá-lo."),
]
assert len(Q) == 30
# Equilibra as letras corretas: troca a alternativa certa de lugar para seguir um padrão sem sequência óbvia.
ALVO = "CADBBDACDBACBDCADBACDBCADBACDB"
Q2 = []
for (m, enun, alts, r, ex), alvo in zip(Q, ALVO):
    alts = list(alts); i, j = "ABCD".index(r), "ABCD".index(alvo)
    alts[i], alts[j] = alts[j], alts[i]
    Q2.append((m, enun, alts, alvo, ex))
Q = Q2

story = []
story.append(Paragraph("Simulado diagnóstico · CFG ANBIMA", h1))
story.append(Paragraph("30 questões de todos os 12 módulos, na proporção dos pesos da prova · 75 minutos "
                       "(o mesmo ritmo da prova real: 2,5 min por questão)", sm))
story.append(Spacer(1, 0.3 * cm))
inst = Table([[Paragraph("<b>Como fazer:</b> sem consultar e sem pressa de acertar: o objetivo é medir de onde você parte. "
                         "Use só uma calculadora simples na tela e o mínimo de rascunho, como na prova. "
                         "<b>Não chute em silêncio:</b> na folha de respostas, marque <b>X</b> na coluna “Chutei” sempre "
                         "que não souber. Isso mostra o que você sabe de verdade. "
                         "Anote início e término. No fim, me mande as letras (ex.: 1B 2C 3A…) e os chutes.", tx)]],
             colWidths=[A4[0] - 3.6 * cm])
inst.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), FUNDO), ("BOX", (0, 0), (-1, -1), 0.6, TRILHO),
                          ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                          ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
story.append(inst)
story.append(Paragraph("Início: ______ h ______    Término: ______ h ______", tx))

for i, (m, enun, alts, r, ex) in enumerate(Q, 1):
    bloco = [Paragraph(f"<b>{i}.</b> {enun}", qs)]
    bloco += [Paragraph(f"<b>{l})</b> {a}", al) for l, a in zip("ABCD", alts)]
    story.append(KeepTogether(bloco))

story.append(PageBreak())
story.append(Paragraph("Folha de respostas", ParagraphStyle("fr", parent=h1, fontSize=14)))
cel = ParagraphStyle("c", fontName="DV", fontSize=9.5, leading=12, alignment=1)
celb = ParagraphStyle("cb", parent=cel, fontName="DVB", textColor=colors.white)
def coluna(ini):
    rows = [[Paragraph(x, celb) for x in ("Nº", "Resposta", "Chutei")]]
    rows += [[Paragraph(str(n), cel), Paragraph("A  B  C  D", cel), Paragraph("", cel)] for n in range(ini, ini + 15)]
    t = Table(rows, colWidths=[1.2 * cm, 4.2 * cm, 2.0 * cm], rowHeights=[0.7 * cm] * 16)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("GRID", (0, 0), (-1, -1), 0.5, TRILHO),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    return t
story.append(Table([[coluna(1), coluna(16)]], colWidths=[8.3 * cm, 8.3 * cm]))
story.append(Spacer(1, 0.4 * cm))
story.append(Paragraph("Na correção, eu separo os acertos por módulo e por “sabia × chutou”, para ajustar as horas do "
                       "cronograma às suas lacunas reais.", sm))


def rodape(c, d):
    c.setFont("DV", 7.5); c.setFillColor(colors.HexColor("#5B6475"))
    c.drawString(1.8 * cm, 1.0 * cm, "Simulado diagnóstico · CFG ANBIMA · questões no estilo da prova")
    c.drawRightString(A4[0] - 1.8 * cm, 1.0 * cm, str(d.page))


SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.5 * cm,
                  bottomMargin=1.6 * cm, title="Simulado diagnóstico: CFG").build(story, onFirstPage=rodape, onLaterPages=rodape)

with open(GAB, "w") as f:
    f.write("GABARITO do Simulado diagnóstico da CFG (feito pelo Claude em 03/12/2026). NÃO publicar no site.\n\n")
    for i, (m, enun, alts, r, ex) in enumerate(Q, 1):
        f.write(f"{i:2d}. {r}  (módulo {m})  {ex}\n")
    from collections import Counter
    f.write("\nQuestões por módulo: " + ", ".join(f"{k}: {v}" for k, v in sorted(Counter(q[0] for q in Q).items())) + "\n")
    f.write("Letras: " + ", ".join(f"{k}: {v}" for k, v in sorted(Counter(q[3] for q in Q).items())) + "\n")
print(SAIDA); print(GAB)
