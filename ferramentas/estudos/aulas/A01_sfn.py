#!/usr/bin/env python3
"""Aula A01 da CFG · Sistema Financeiro Nacional (programa 2.2.2). Uso: python3 ferramentas/estudos/aulas/A01_sfn.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from aula_base import *  # noqa

SAIDA = "public/arquivos/Aula_CFG_A01_SFN.pdf"
GAB = "ferramentas/gabaritos/Gabarito_Aula_CFG_A01.txt"


class Organograma(Flowable):
    """Três colunas do SFN: normativo → supervisor → operadores."""
    def __init__(self): super().__init__(); self.h = 7.4 * cm
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv
        cols = [("Moeda, crédito, capitais e câmbio", "CMN", ["BC", "CVM"],
                 "Bancos, cooperativas, financeiras, corretoras e distribuidoras, B3, fundos de investimento"),
                ("Seguros e previdência aberta", "CNSP", ["Susep"],
                 "Seguradoras, entidades abertas de previdência (PGBL e VGBL), capitalização, resseguradores"),
                ("Previdência fechada", "CNPC", ["Previc"], "Fundos de pensão (EFPC)")]
        rotulos = [("NORMATIVO", "cria as regras"), ("SUPERVISOR", "fiscaliza e regula"), ("OPERADORES", "fazem o mercado")]
        xl = 3.0 * cm; gap = 0.3 * cm; cw = (self.w - xl - 2 * gap) / 3
        ys = [self.h - 1.75 * cm, self.h - 4.0 * cm, 0.1 * cm]; hs = [1.0 * cm, 1.0 * cm, 1.75 * cm]
        for k, (r1, r2) in enumerate(rotulos):
            c.setFillColor(NAVY); c.setFont("DVB", 8); c.drawString(0, ys[k] + hs[k] / 2 + 0.05 * cm, r1)
            c.setFillColor(TXT2); c.setFont("DV", 7); c.drawString(0, ys[k] + hs[k] / 2 - 0.35 * cm, r2)
        for i, (tit, norm, sups, ops) in enumerate(cols):
            x = xl + i * (cw + gap)
            c.setFillColor(TXT2); c.setFont("DVB", 7.2); c.drawCentredString(x + cw / 2, self.h - 0.35 * cm, tit)
            # normativo
            c.setFillColor(NAVY); c.roundRect(x, ys[0], cw, hs[0], 6, fill=1, stroke=0)
            c.setFillColor(colors.white); c.setFont("DVB", 13); c.drawCentredString(x + cw / 2, ys[0] + 0.33 * cm, norm)
            # supervisores
            n = len(sups); sw = (cw - 0.2 * cm * (n - 1)) / n
            for j, sname in enumerate(sups):
                sx = x + j * (sw + 0.2 * cm)
                c.setFillColor(colors.HexColor("#DCE8F6")); c.roundRect(sx, ys[1], sw, hs[1], 6, fill=1, stroke=0)
                c.setFillColor(NAVY); c.setFont("DVB", 10); c.drawCentredString(sx + sw / 2, ys[1] + 0.36 * cm, sname)
                c.setStrokeColor(CINZA); c.setLineWidth(1); c.line(sx + sw / 2, ys[1] + hs[1], sx + sw / 2, ys[0])
                c.line(sx + sw / 2, ys[1], sx + sw / 2, ys[2] + hs[2])
            # operadores
            c.setFillColor(FUNDO); c.setStrokeColor(TRILHO); c.roundRect(x, ys[2], cw, hs[2], 6, fill=1, stroke=1)
            c.setFillColor(NAVY); c.setFont("DV", 7.4)
            palavras, linha, linhas = ops.split(), "", []
            for p_ in palavras:
                t = (linha + " " + p_).strip()
                if stringWidth(t, "DV", 7.4) < cw - 0.4 * cm: linha = t
                else: linhas.append(linha); linha = p_
            linhas.append(linha)
            y0 = ys[2] + hs[2] / 2 + (len(linhas) - 1) * 0.2 * cm - 0.1 * cm
            for k, l in enumerate(linhas): c.drawCentredString(x + cw / 2, y0 - k * 0.38 * cm, l)


# ------------------------------------------------------------------ capa
P("Aula A01 · Sistema Financeiro Nacional", h1)
P("Módulo 02 · Economia (5% da prova, ≈ 3 questões) · item 2.2.2 do Programa Detalhado · tipo: teoria · ≈ 50 min", sm)
ESP(0.3)
story.append(Cards([("Membros do CMN", "3", "Fazenda, Planejamento e BC"),
                    ("Reuniões do Copom", "8 por ano", "definem a meta da Selic"),
                    ("Garantia do FGC", "R$ 250 mil", "por CPF, por instituição"),
                    ("Lei que criou a CVM", "6.385/76", "valores mobiliários")]))
ESP(0.3)
story.append(caixa("<b>A ideia em uma frase:</b> o SFN tem três andares. Em cima, um <b>conselho que cria as regras</b> "
                   "(normativo); no meio, um <b>órgão que fiscaliza</b> (supervisor); embaixo, as <b>instituições que fazem "
                   "o mercado</b> (operadores). A prova quase sempre pergunta “quem faz o quê”."))

# ------------------------------------------------------------------ 1. quadro
H("1. Quem faz o quê")
story.append(tabela([
    ["Órgão", "O que é", "O que faz (o que mais cai)"],
    ["<b>CMN</b><br/>Conselho Monetário Nacional", "Órgão normativo máximo do SFN. Membros: ministro da Fazenda "
     "(preside), ministro do Planejamento e Orçamento e presidente do BC.", "Fixa as diretrizes das políticas monetária, "
     "de crédito e cambial e <b>define a meta de inflação</b>. Não executa nada: só normatiza. Reúne-se uma vez por mês."],
    ["<b>BC</b><br/>Banco Central do Brasil", "Autarquia com autonomia (LC 179/2021): diretoria com mandato fixo, que não "
     "coincide com o do presidente da República.", "<b>Executa</b> a política monetária, emite moeda, é o banco dos bancos, "
     "guarda as reservas internacionais, fiscaliza as instituições financeiras, controla o câmbio e opera o Selic e o STR."],
    ["<b>Copom</b><br/>Comitê de Política Monetária", "Comitê dentro do BC (diretoria + presidente).",
     "<b>Define a meta da taxa Selic</b>, 8 vezes por ano, para levar a inflação à meta do CMN."],
    ["<b>CVM</b><br/>Comissão de Valores Mobiliários", "Autarquia criada pela Lei 6.385/76, vinculada ao Ministério da "
     "Fazenda.", "Regula e fiscaliza o mercado de <b>valores mobiliários</b>: ações, debêntures, cotas de fundos, derivativos, "
     "ofertas públicas e companhias abertas. Pune na esfera administrativa (multa, inabilitação); crime vai para a Justiça."],
    ["<b>CNSP → Susep</b>", "Conselho e supervisor de seguros privados.", "Seguros, resseguros, capitalização e "
     "<b>previdência aberta (PGBL e VGBL)</b>."],
    ["<b>CNPC → Previc</b>", "Conselho e supervisor da previdência fechada.", "<b>Fundos de pensão</b> (EFPC), que só "
     "atendem funcionários de uma empresa ou associados de uma entidade."],
], [3.4 * cm, 5.6 * cm, W - 9.0 * cm]))

# ------------------------------------------------------------------ 2. gráfico
H("2. O mapa do SFN")
story.append(Organograma())
P("Cada coluna é um “mercado”. Para saber quem fiscaliza um produto, ache a coluna dele: CDB e câmbio → BC; ação, debênture "
  "e fundo → CVM; PGBL e VGBL → Susep; fundo de pensão → Previc.", sm)

# ------------------------------------------------------------------ 3. operadores e infraestrutura
H("3. Instituições e infraestrutura que caem junto")
story.append(tabela([
    ["Item", "O que precisa saber"],
    ["Banco comercial", "Capta <b>depósito à vista</b> (conta corrente) e, por isso, cria moeda (multiplicador bancário)."],
    ["Banco de investimento", "<b>Não</b> capta depósito à vista. Faz ofertas de ações e debêntures (underwriting) e "
     "financia empresas a médio e longo prazos."],
    ["Banco múltiplo", "Reúne pelo menos 2 carteiras, sendo uma delas comercial ou de investimento."],
    ["BNDES", "Banco de desenvolvimento federal: crédito de longo prazo para investimento."],
    ["Corretoras e distribuidoras", "Intermediam a compra e venda de títulos e valores mobiliários para os investidores."],
    ["Selic (sistema)", "Sistema Especial de Liquidação e de Custódia, do BC: registra e liquida os <b>títulos públicos "
     "federais</b>."],
    ["Taxa Selic", "Taxa média das operações compromissadas de um dia lastreadas em títulos públicos e registradas no Selic. "
     "O Copom define a <b>meta</b>; a taxa efetiva (“Selic over”) fica perto dela."],
    ["STR", "Sistema de Transferência de Reservas, do BC: liquida em tempo real, operação por operação (LBTR)."],
    ["B3", "Bolsa e balcão do Brasil: negocia ações e derivativos, registra títulos privados (CDB, debêntures) e é câmara "
     "de compensação e depositária central."],
    ["FGC", "Fundo privado que garante até <b>R$ 250 mil por CPF por instituição</b> (teto de R$ 1 milhão a cada 4 anos) em "
     "depósitos, poupança, CDB, LCI, LCA e LC. <b>Não</b> cobre debêntures, CRI, CRA, fundos nem ações."],
], [4.0 * cm, W - 4.0 * cm]))

# ------------------------------------------------------------------ 4. como cai
H("4. Como cai na prova")
story.append(Barras([("Quem faz o quê: CMN × BC × Copom × CVM", "≈ 1 questão por prova", 10, VERDE),
                     ("Quem fiscaliza qual produto (BC, CVM, Susep, Previc)", "frequente", 8, VERDE),
                     ("Selic: sistema × taxa; meta × over", "às vezes", 5, AZUL),
                     ("Tipos de banco e FGC", "às vezes", 5, AZUL),
                     ("STR e B3 como infraestrutura", "raro", 2, CINZA)], 10))
ESP(0.25)
H3("Pegadinhas")
pegadinhas([
    ("“O Banco Central define a meta de inflação.”", "Quem define a meta de inflação é o <b>CMN</b>. O BC persegue a meta."),
    ("“O CMN define a meta da taxa Selic.”", "Quem define a meta da Selic é o <b>Copom</b>, dentro do BC."),
    ("“A CVM fiscaliza o CDB e a poupança.”", "CDB e poupança são produtos bancários: <b>BC</b>. A CVM cuida de valores "
     "mobiliários."),
    ("“A CVM condena por crime de insider trading.”", "A CVM pune <b>administrativamente</b>; crime é com o Ministério "
     "Público e a Justiça."),
    ("“PGBL é fiscalizado pela Previc.”", "PGBL e VGBL são previdência <b>aberta</b>: <b>Susep</b>. Previc é a previdência "
     "fechada (fundos de pensão)."),
    ("“Banco de investimento capta depósito à vista.”", "Só o <b>comercial</b> (ou o múltiplo com carteira comercial) capta "
     "depósito à vista."),
    ("“O FGC cobre debêntures e fundos.”", "O FGC cobre depósitos e títulos bancários (CDB, LCI, LCA, LC, poupança)."),
])

# ------------------------------------------------------------------ 5. questões
story.append(PageBreak())
H("5. Questões estilo ANBIMA")
P("Faça sem olhar a aula. Me mande as letras (ex.: 1B 2C 3A…) e marque com ? as que chutou: eu corrijo e explico cada erro.", sm)
Q = [
 ("O órgão responsável por fixar a meta de inflação que o Banco Central deve perseguir é o:",
  ["Comitê de Política Monetária (Copom)", "Banco Central do Brasil", "Conselho Monetário Nacional (CMN)", "Ministério da Fazenda"],
  "C", "O CMN fixa a meta de inflação; o BC (via Copom) usa a Selic para persegui-la."),
 ("A meta para a taxa Selic é definida pelo:",
  ["Copom, que se reúne oito vezes por ano", "CMN, em suas reuniões mensais", "Tesouro Nacional, nos leilões de títulos",
   "Senado Federal"], "A", "Meta da Selic = Copom, 8 reuniões por ano."),
 ("Fazem parte do Conselho Monetário Nacional:",
  ["o presidente da República, o ministro da Fazenda e o presidente do BC",
   "o ministro da Fazenda, o ministro do Planejamento e Orçamento e o presidente do BC",
   "o presidente do BC, o presidente da CVM e o ministro da Fazenda",
   "os diretores do Banco Central e o ministro da Fazenda"], "B", "Fazenda (preside), Planejamento e Orçamento e presidente do BC."),
 ("Um investidor quer reclamar de irregularidades em uma oferta pública de debêntures e em um fundo de investimento. O "
  "órgão que regula e fiscaliza esses produtos é a(o):",
  ["Banco Central do Brasil", "Susep", "Comissão de Valores Mobiliários (CVM)", "Previc"], "C",
  "Debêntures e cotas de fundos são valores mobiliários: CVM."),
 ("Os planos de previdência PGBL e VGBL são fiscalizados pela(o):",
  ["Previc", "CVM", "Susep", "Banco Central"], "C", "Previdência aberta = Susep. Previc é a fechada."),
 ("Sobre os bancos de investimento, é correto afirmar que:",
  ["captam depósitos à vista e, por isso, criam moeda", "não captam depósitos à vista e atuam em operações como a "
   "distribuição de ações e debêntures", "são os únicos autorizados a operar câmbio", "são supervisionados pela CVM e não "
   "pelo Banco Central"], "B", "Sem depósito à vista; fazem underwriting e financiamento de médio e longo prazos."),
 ("A taxa Selic efetiva (“Selic over”) é a taxa média das operações:",
  ["de um dia entre bancos, lastreadas em CDI, registradas na B3",
   "compromissadas de um dia, lastreadas em títulos públicos federais, registradas no Selic",
   "de crédito pessoal dos cinco maiores bancos", "de redesconto do Banco Central"], "B",
  "Compromissadas de 1 dia com títulos públicos no Selic. A “a” descreve a taxa DI."),
 ("Entre os produtos abaixo, NÃO está sob a competência de fiscalização da CVM o(a):",
  ["ação de companhia aberta", "debênture", "cota de fundo de investimento", "Certificado de Depósito Bancário (CDB)"],
  "D", "CDB é produto bancário: Banco Central."),
 ("O Sistema de Transferência de Reservas (STR), operado pelo Banco Central, caracteriza-se por:",
  ["liquidar as operações em lotes, no fim do dia", "liquidar em tempo real, operação por operação (LBTR)",
   "registrar apenas operações com ações", "ser operado pela B3"], "B", "STR = liquidação bruta em tempo real."),
 ("Um investidor tem R$ 300 mil em CDB e R$ 100 mil em debêntures de um mesmo banco, que quebrou. Pelo FGC, ele terá "
  "garantido, no máximo:",
  ["R$ 400 mil", "R$ 300 mil", "R$ 250 mil", "R$ 100 mil"], "C",
  "O FGC cobre o CDB até R$ 250 mil por CPF por instituição; debênture não tem cobertura."),
]
questoes(Q, GAB)

# ------------------------------------------------------------------ 6. cartão
ESP(0.3)
H("6. Cartão de revisão (para os flashcards)")
story.append(caixa("• <b>CMN</b> normatiza e fixa a meta de inflação · <b>Copom</b> fixa a meta da Selic · <b>BC</b> executa "
                   "e fiscaliza os bancos<br/>"
                   "• <b>CVM</b> = valores mobiliários (ações, debêntures, fundos, derivativos) · pune só administrativamente<br/>"
                   "• <b>Susep</b> = seguros e previdência aberta (PGBL, VGBL) · <b>Previc</b> = fundos de pensão<br/>"
                   "• Banco de investimento <b>não</b> capta depósito à vista<br/>"
                   "• Taxa Selic = compromissadas de 1 dia com títulos públicos · Taxa DI = operações entre bancos<br/>"
                   "• FGC: R$ 250 mil por CPF por instituição (R$ 1 milhão a cada 4 anos); não cobre debênture, CRI, CRA nem fundo",
                   cor=VERDE, fundo=colors.HexColor("#EAF6EE")))
ESP(0.2)
P("Próxima aula: <b>A02 · Taxas e índices do Brasil</b> (Selic, DI, TR, TLP, IPCA, IGP-M e os instrumentos do Copom).", sm)

montar(SAIDA, "Aula A01 · CFG · Sistema Financeiro Nacional", "Aula A01 da CFG: Sistema Financeiro Nacional")
