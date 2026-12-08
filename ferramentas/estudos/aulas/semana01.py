#!/usr/bin/env python3
"""Aulas A02 a A10 da CFG (semana 1 do plano: 07 a 12/12/2026). Uso: python3 ferramentas/estudos/aulas/semana01.py [A02 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from aula_base import *  # noqa
from diagramas import (SwapCambial, TempoJuros, SeriesPagamento, CurvaNormal, TesteHipotese,  # noqa: E402
                       CaminhoOrdem, OfertaPublica, DescobertoSegmentos)

AULAS = {}

# ============================================================== A02
AULAS["A02"] = dict(
 cod="A02", arquivo="Aula_CFG_A02_Taxas_Indices", titulo="Taxas de juros e índices de inflação do Brasil",
 meta="Módulo 02 · Economia (5%) · itens 2.2.1 e 2.2.4 · teoria com contas curtas · ≈ 50 min",
 cards=[("Meta de inflação", "3%", "contínua, ± 1,5 p.p."), ("Índice da meta", "IPCA", "medido pelo IBGE"),
        ("Poupança com Selic > 8,5%", "0,5% a.m.", "+ TR"), ("Ano da taxa DI e Selic", "252", "dias úteis")],
 ideia="o Brasil tem várias taxas e vários índices, cada um com um uso. A prova pergunta <b>quem calcula, o que mede e "
       "para que serve</b> cada um, e como o BC usa a Selic para levar a inflação à meta.",
 secoes=[
  ("As taxas de juros", ("tabela", [
    ["Taxa", "O que é", "Para que serve"],
    ["<b>Selic meta</b>", "Definida pelo Copom 8 vezes por ano.", "Principal instrumento da política monetária."],
    ["<b>Selic over</b> (efetiva)", "Média das compromissadas de 1 dia com títulos públicos, no sistema Selic.",
     "Remunera a LFT e as compromissadas; fica muito perto da meta."],
    ["<b>Taxa DI</b> (CDI)", "Média das operações de 1 dia entre instituições financeiras, apurada pela B3.",
     "Referência dos CDBs pós-fixados e dos fundos DI. Anda colada na Selic."],
    ["<b>TR</b>", "Taxa Referencial, calculada pelo BC (a partir da TBF, com um redutor).", "Corrige a poupança e o FGTS."],
    ["<b>TBF</b>", "Taxa Básica Financeira, calculada pelo BC a partir de taxas de CDB.", "Base de cálculo da TR."],
    ["<b>TLP</b>", "Taxa de Longo Prazo: IPCA + juro real da NTN-B de 5 anos. Substituiu a TJLP em 2018.",
     "Empréstimos do BNDES."]], [0.2, 0.42, 0.38])),
  ("Os índices de inflação", ("tabela", [
    ["Índice", "Quem calcula", "O que mede / uso"],
    ["<b>IPCA</b>", "IBGE", "Consumo de famílias com renda de 1 a 40 salários mínimos. <b>Índice oficial da meta</b>; "
     "corrige a NTN-B."],
    ["<b>INPC</b>", "IBGE", "Famílias de 1 a 5 salários mínimos. Usado em reajustes salariais e do salário mínimo."],
    ["<b>IGP-M</b>", "FGV", "60% IPA (atacado) + 30% IPC (consumidor) + 10% INCC (construção). Corrige aluguéis e tarifas. "
     "Coleta do dia 21 do mês anterior ao 20 do mês de referência."],
    ["<b>IGP-DI</b>", "FGV", "Mesmos pesos do IGP-M, mas no mês cheio (do dia 1 ao último dia)."],
    ["<b>IPC-Fipe</b>", "Fipe", "Consumo na cidade de São Paulo."]], [0.16, 0.16, 0.68])),
  ("Política monetária e regime de metas", ("texto", [
    "• <b>Meta contínua de 3%</b>, com tolerância de 1,5 ponto para cima ou para baixo, fixada pelo CMN. O BC descumpre a "
    "meta se a inflação em 12 meses ficar fora do intervalo por <b>6 meses seguidos</b>; aí explica o motivo em carta ao "
    "ministro da Fazenda.",
    "• <b>Instrumentos do BC:</b> mercado aberto (comprar ou vender títulos públicos), depósito compulsório e redesconto.",
    "• <b>Contracionista</b> (contra inflação): subir a Selic, vender títulos, aumentar o compulsório, encarecer o redesconto. "
    "<b>Expansionista:</b> o contrário.",
    "• <b>Juro real (Fisher):</b> (1 + nominal) = (1 + real) × (1 + inflação). Atalho aproximado: real ≈ nominal − inflação.",
    "• <b>Poupança:</b> se a Selic estiver acima de 8,5% a.a., rende 0,5% ao mês + TR. Se estiver em 8,5% ou abaixo, rende "
    "70% da Selic + TR."])),
 ],
 conta=[("Juro real", "Nominal 12%, inflação 5%: 1,12 / 1,05 = 1,0667 → real = 6,67% (o atalho daria 7%)."),
        ("Poupança", "Selic de 6% a.a.: 0,70 × 6% = 4,2% a.a. + TR. Selic de 10%: 0,5% a.m. → 1,005¹² − 1 = 6,17% a.a. + TR."),
        ("Taxa de um período", "DI de 11% a.a. em 63 dias úteis: 1,11^(63/252) = 1,11^0,25 ≈ 1,0264 → 2,64% no período.")],
 barras=[("Qual índice serve para quê (IPCA × IGP-M × INPC)", "≈ 1 por prova", 9), ("Selic × DI × TR × TLP", "frequente", 8),
         ("Instrumentos de política monetária", "às vezes", 6), ("Juro real (Fisher) e poupança", "às vezes", 5),
         ("Regras da meta de inflação", "raro", 3)],
 pegadinhas=[("“O IGP-M é o índice oficial da meta de inflação.”", "O índice da meta é o <b>IPCA</b>, do IBGE."),
             ("“O IPCA é calculado pela FGV.”", "IPCA e INPC são do <b>IBGE</b>; IGP-M e IGP-DI são da <b>FGV</b>."),
             ("“A Taxa DI vem das compromissadas com títulos públicos.”", "Essa é a <b>Selic over</b>. O DI vem das "
              "operações entre instituições."),
             ("“Vender títulos no mercado aberto é expansionista.”", "Vender títulos <b>retira</b> dinheiro da economia: "
              "é <b>contracionista</b>."),
             ("“Juro real = nominal − inflação, exatamente.”", "O exato é a divisão dos fatores; a subtração é só "
              "aproximação."),
             ("“A TLP é fixada pelo CMN, como a antiga TJLP.”", "A TLP segue o mercado: <b>IPCA + juro real da NTN-B "
              "de 5 anos</b>.")],
 questoes=[
  ("O índice de preços usado como referência oficial para o regime de metas de inflação no Brasil é o:",
   ["IGP-M", "INPC", "IPCA", "IGP-DI"], "C", "IPCA, do IBGE."),
  ("O IGP-M, calculado pela FGV, é composto pelos índices:",
   ["IPA (60%), IPC (30%) e INCC (10%)", "IPCA (50%) e INPC (50%)", "IPC (60%), IPA (30%) e INCC (10%)", "IPA (100%)"],
   "A", "60% atacado, 30% consumidor, 10% construção."),
  ("O índice calculado pelo IBGE para famílias com renda de 1 a 5 salários mínimos, muito usado em reajustes salariais, é o:",
   ["IPCA", "INPC", "IGP-DI", "IPC-Fipe"], "B", "INPC."),
  ("Com a meta da Selic em 6% ao ano, a caderneta de poupança passa a render:",
   ["0,5% ao mês + TR", "70% da Selic + TR, ou seja, 4,2% ao ano + TR", "100% do CDI", "6% ao ano + TR"], "B",
   "Selic ≤ 8,5% → 70% da Selic + TR."),
  ("Um título rendeu 12% no ano, com inflação de 5%. O juro real foi de aproximadamente:",
   ["7,00%", "17,60%", "6,67%", "5,00%"], "C", "1,12/1,05 − 1 = 6,67%."),
  ("Entre as medidas abaixo, a que caracteriza uma política monetária contracionista é:",
   ["o BC comprar títulos públicos no mercado aberto", "a redução do depósito compulsório",
    "a redução da taxa de redesconto", "o BC vender títulos públicos no mercado aberto"], "D",
   "Vender títulos enxuga a liquidez."),
  ("A TLP, usada nos financiamentos do BNDES, é formada por:",
   ["IPCA + juro real da NTN-B de 5 anos", "TJLP + spread do BNDES", "Selic + 1% ao ano", "TR + 6% ao ano"], "A",
   "Substituiu a TJLP em 2018."),
  ("A taxa média das operações de um dia realizadas entre instituições financeiras, que serve de referência para os CDBs "
   "pós-fixados, é a:", ["Selic meta", "Taxa DI", "TR", "TBF"], "B", "Taxa DI (CDI), apurada pela B3."),
  ("No regime de meta contínua, considera-se que o Banco Central descumpriu a meta quando a inflação acumulada em 12 meses:",
   ["fica acima de 3% em qualquer mês", "fica fora do intervalo de tolerância por 6 meses consecutivos",
    "fecha o ano-calendário fora do intervalo", "supera a Selic"], "B", "6 meses seguidos fora do intervalo."),
  ("A TR, calculada pelo Banco Central, é usada para corrigir:",
   ["a caderneta de poupança e o FGTS", "os títulos NTN-B", "os empréstimos do BNDES", "os aluguéis residenciais"], "A",
   "Poupança e FGTS."),
 ],
 cartao=["Meta: <b>CMN</b> fixa, IPCA, 3% ± 1,5 p.p.; descumpre com 6 meses seguidos fora", "IPCA e INPC = IBGE · IGP-M e "
         "IGP-DI = FGV (60% IPA + 30% IPC + 10% INCC)", "Selic over = compromissadas com títulos públicos · DI = entre bancos",
         "TR corrige poupança e FGTS · TLP = IPCA + NTN-B 5 anos (BNDES)", "Poupança: Selic > 8,5% → 0,5% a.m. + TR; senão "
         "70% da Selic + TR", "Contracionista: sobe Selic, vende títulos, sobe compulsório e redesconto"],
 proxima="<b>A03 · Câmbio, setor externo e política fiscal</b> (mesmo dia, terça).",
)

# ============================================================== A03
AULAS["A03"] = dict(
 cod="A03", arquivo="Aula_CFG_A03_Cambio_Fiscal", titulo="Câmbio, setor externo e política fiscal",
 meta="Módulo 02 · Economia (5%) · itens 2.1, 2.2.3 e 2.2.5 · teoria com contas curtas · ≈ 50 min",
 cards=[("Dólar sobe de R$ 5 para R$ 5,50", "Real ↓", "depreciação: ajuda exportação"),
        ("Paridade coberta", "F = S × (1+i)/(1+i*)", "juro aqui ÷ juro lá"),
        ("Resultado primário", "sem juros", "nominal = primário − juros"),
        ("Swap cambial do BC", "hedge", "equivale a vender dólar")],
 ideia="o setor externo e as contas do governo mexem no câmbio, nos juros e na inflação. A prova cobra as <b>definições</b> "
       "(balanço de pagamentos, resultado primário e nominal) e as <b>contas de paridade e cupom cambial</b>.",
 secoes=[
  ("Balanço de pagamentos", ("tabela", [
    ["Conta", "O que entra nela"],
    ["<b>Transações correntes</b>", "Balança comercial (exportações − importações de bens), serviços (fretes, viagens, "
     "aluguéis), renda primária (juros, lucros e dividendos) e renda secundária (transferências sem contrapartida)."],
    ["<b>Conta capital</b>", "Transferências de capital e ativos não financeiros (marcas, patentes)."],
    ["<b>Conta financeira</b>", "Investimento direto, investimento em carteira (ações e títulos), derivativos e outros "
     "investimentos. Variação das reservas internacionais."]], [0.26, 0.74])),
  ("Câmbio", ("texto", [
    "• <b>Cotação R$/US$ sobe</b> (de 5,00 para 5,50): o real <b>se deprecia</b>. Exportar fica mais vantajoso, importar fica "
    "mais caro e a inflação tende a subir. Cotação cai: o real <b>se aprecia</b>.",
    "• <b>Regimes:</b> fixo (BC garante a cotação), flutuante (mercado define) e flutuação suja (flutuante com intervenções do "
    "BC). O Brasil usa câmbio flutuante com intervenções.",
    "• <b>Swap cambial tradicional vendido pelo BC:</b> o BC paga a variação do dólar e recebe juros (DI). Dá proteção ao "
    "mercado contra a alta do dólar sem gastar reservas: equivale a vender dólar no futuro.",
    "• <b>Paridade coberta de juros:</b> câmbio futuro = câmbio à vista × (1 + juro no Brasil) / (1 + juro em dólar).",
    "• <b>Cupom cambial:</b> juro em dólar pago no Brasil = (1 + DI) / (1 + variação cambial) − 1."])),
  ("Swap cambial do BC, desenhado", ("flow", SwapCambial())),
  ("Política fiscal", ("texto", [
    "• <b>Resultado primário</b> = receitas − despesas, <b>sem os juros</b>. <b>Resultado nominal</b> = primário − juros da "
    "dívida.",
    "• <b>Expansionista:</b> gastar mais ou cobrar menos imposto. Pode causar <b>crowding out</b>: o governo toma mais "
    "empréstimo, os juros sobem e o investimento privado cai.",
    "• <b>Curva de Laffer:</b> acima de certa alíquota, subir imposto <b>reduz</b> a arrecadação.",
    "• <b>Micro rápida:</b> demanda inelástica (|ε| &lt; 1) → subir o preço aumenta a receita. Concorrência perfeita: "
    "tomadora de preço, P = CMg. Monopólio: RMg = CMg e P &gt; CMg."])),
 ],
 conta=[("Paridade coberta", "Dólar à vista R$ 5,00, juro no Brasil 10%, nos EUA 4% (1 ano): 5,00 × 1,10 / 1,04 = R$ 5,29."),
        ("Cupom cambial", "DI de 10% e variação do dólar de 5% no período: 1,10 / 1,05 − 1 = 4,76%."),
        ("Variação cambial", "Dólar de R$ 5,00 para R$ 5,50: 5,50/5,00 − 1 = +10% (o real perdeu valor).")],
 barras=[("Apreciação × depreciação e efeitos", "frequente", 8), ("Primário × nominal; crowding out; Laffer", "frequente", 7),
         ("Paridade de juros e cupom cambial", "às vezes", 6), ("Contas do balanço de pagamentos", "às vezes", 5),
         ("Micro (elasticidade, estruturas)", "às vezes", 4)],
 pegadinhas=[("“Dólar subir significa que o real se valorizou.”", "Dólar mais caro em reais = real <b>desvalorizado</b>."),
             ("“O resultado primário inclui os juros da dívida.”", "Primário é <b>sem</b> juros; o nominal inclui."),
             ("“Lucros e dividendos remetidos entram na conta financeira.”", "Lucros e dividendos são <b>renda primária</b>, "
              "dentro das transações correntes."),
             ("“O swap cambial do BC vende dólares das reservas.”", "O swap é um derivativo liquidado em reais: dá hedge "
              "<b>sem</b> usar as reservas."),
             ("“Subir imposto sempre aumenta a arrecadação.”", "Pela curva de Laffer, acima de certo ponto a arrecadação "
              "<b>cai</b>.")],
 questoes=[
  ("A cotação do dólar passou de R$ 5,00 para R$ 5,50. É correto afirmar que:",
   ["o real se apreciou, o que favorece as importações", "o real se depreciou, o que tende a favorecer as exportações",
    "o real se depreciou, o que reduz a inflação", "não houve mudança no poder de compra do real"], "B",
   "Mais reais por dólar = real depreciado."),
  ("A balança comercial faz parte da conta:", ["financeira", "capital", "de transações correntes", "de reservas"], "C",
   "Transações correntes."),
  ("O dólar à vista vale R$ 5,00, o juro no Brasil é de 10% ao ano e o juro em dólar é de 4% ao ano. Pela paridade coberta "
   "de juros, o dólar futuro para 1 ano deve valer aproximadamente:", ["R$ 5,29", "R$ 5,50", "R$ 4,73", "R$ 5,20"], "A",
   "5 × 1,10/1,04."),
  ("Em um período, o DI foi de 10% e o dólar subiu 5%. O cupom cambial do período foi de aproximadamente:",
   ["5,00%", "15,00%", "4,76%", "10,50%"], "C", "1,10/1,05 − 1."),
  ("O resultado primário do governo é:",
   ["a diferença entre receitas e despesas, incluindo os juros da dívida", "a diferença entre receitas e despesas, excluindo "
    "os juros da dívida", "o total da dívida bruta", "a variação das reservas internacionais"], "B", "Sem juros."),
  ("O efeito crowding out (deslocamento) ocorre quando:",
   ["o aumento dos gastos públicos eleva os juros e reduz o investimento privado", "o BC compra títulos e reduz os juros",
    "as exportações superam as importações", "o governo reduz impostos e a arrecadação sobe"], "A", "Gasto público ↑ → juros ↑ → "
   "investimento privado ↓."),
  ("Quando o Banco Central oferta swap cambial tradicional, ele:",
   ["vende dólares das reservas no mercado à vista", "assume a ponta que paga a variação cambial e recebe juros, oferecendo "
    "proteção contra a alta do dólar", "compra dólares no mercado futuro", "fixa a taxa de câmbio"], "B", "Paga variação "
   "cambial, recebe DI."),
  ("Para um bem com demanda inelástica, um aumento de preço tende a:",
   ["reduzir a receita total", "aumentar a receita total", "não alterar a quantidade demandada", "zerar a demanda"], "B",
   "|ε| < 1: a quantidade cai menos que o preço sobe."),
 ],
 cartao=["Dólar ↑ = real depreciado = bom para exportar, ruim para a inflação", "Transações correntes = balança + serviços + "
         "rendas · conta financeira = investimentos", "Paridade: F = S × (1 + i BR)/(1 + i US) · cupom = (1 + DI)/(1 + Δcâmbio) − 1",
         "Primário = sem juros · nominal = primário − juros", "Crowding out: gasto público ↑ → juros ↑ → investimento ↓ · Laffer",
         "Swap cambial do BC = hedge sem usar reservas"],
 proxima="<b>A04 · Valor do dinheiro no tempo</b> (mesmo dia, terça).",
)

# ============================================================== A04
AULAS["A04"] = dict(
 cod="A04", arquivo="Aula_CFG_A04_Juros", titulo="Valor do dinheiro no tempo",
 meta="Módulo 01 · Métodos Quantitativos (10%) · itens 1.1.1 a 1.1.3 · cálculo · ≈ 50 min",
 cards=[("Juros compostos", "VF = VP(1+i)ⁿ", "regra do mercado"), ("Equivalência", "(1+ia) = (1+im)¹²", "nunca multiplique por 12"),
        ("Ano de juros", "252", "dias úteis (DI, Selic)"), ("Contínua", "e^(r·t)", "limite da capitalização")],
 ideia="dinheiro hoje vale mais que dinheiro amanhã. Quase toda conta da prova é <b>levar um valor no tempo</b> com juros "
       "compostos, e o erro clássico é confundir taxa <b>proporcional</b> com <b>equivalente</b> e nominal com efetiva.",
 secoes=[
  ("Os conceitos", ("tabela", [
    ["Conceito", "Fórmula / regra", "Exemplo"],
    ["Juros simples", "VF = VP × (1 + i × n)", "10.000 a 2% a.m. por 6 meses = 11.200"],
    ["Juros compostos", "VF = VP × (1 + i)ⁿ", "10.000 a 2% a.m. por 6 meses = 11.261,62"],
    ["Valor presente", "VP = VF / (1 + i)ⁿ", "11.000 daqui a 1 ano a 10% = 10.000"],
    ["Taxa proporcional", "i anual = i mensal × 12 (só em juros simples)", "1% a.m. → 12% a.a."],
    ["Taxa equivalente", "(1 + i anual) = (1 + i mensal)¹²", "1% a.m. → 12,68% a.a."],
    ["Nominal × efetiva", "Nominal é “de fachada”: divida pelo nº de capitalizações e componha", "24% a.a. cap. mensal → "
     "2% a.m. → 26,82% a.a. efetiva"],
    ["Dias úteis", "fator = (1 + i)^(du/252)", "12% a.a. por 126 du → 1,12^0,5 = 5,83%"],
    ["Contínua", "fator = e^(r × t)", "10% a.a. contínua → e^0,1 − 1 = 10,52%"]], [0.2, 0.4, 0.4])),
  ("Desenhando: capitalizar, descontar e taxa efetiva", ("flow", TempoJuros())),
 ],
 conta=[("Taxa equivalente", "1,5% a.m. → anual: 1,015 × 1,015… (12 vezes) = 1,1956 → 19,56%. Na calculadora: 1,015, "
         "depois “×=” onze vezes (ou x^y se houver)."),
        ("Mensal a partir da anual", "26,82% a.a. → 1,2682^(1/12) = 1,02 → 2% a.m."),
        ("Nominal → efetiva", "50% a.a. capitalizada por trimestre: 50/4 = 12,5% ao trimestre → 1,125⁴ = 1,6018 → 60,2% "
         "(o erro do diagnóstico)."),
        ("Dias úteis", "CDB de 12% a.a. por 63 du: 1,12^(63/252) = 1,12^0,25 = 1,0287 → 2,87% no período.")],
 barras=[("Taxa equivalente e nominal × efetiva", "≈ 1 por prova", 9), ("VP e VF com juros compostos", "frequente", 8),
         ("Convenção de dias úteis (252)", "frequente", 6), ("Juros simples × compostos", "às vezes", 4),
         ("Capitalização contínua", "raro", 3)],
 pegadinhas=[("“1% ao mês é igual a 12% ao ano.”", "Em compostos, 1% a.m. = <b>12,68%</b> a.a. 12% é a taxa proporcional."),
             ("“Taxa nominal e efetiva são a mesma coisa.”", "Só quando há uma capitalização por período. Com mais, a efetiva "
              "é <b>maior</b>."),
             ("“Para 3/4 do ano, use t = 0,75.”", "Em DI, Selic e títulos, use <b>du/252</b> (ex.: 270/252)."),
             ("“Juros simples rendem mais que compostos.”", "Só em prazo <b>menor</b> que 1 período. Acima disso, os compostos "
              "rendem mais.")],
 questoes=[
  ("Um capital de R$ 10.000 aplicado a juros compostos de 2% ao mês por 6 meses resulta em aproximadamente:",
   ["R$ 11.200,00", "R$ 11.261,62", "R$ 12.000,00", "R$ 11.040,81"], "B", "10.000 × 1,02⁶."),
  ("A taxa anual equivalente a 1,5% ao mês, em juros compostos, é de aproximadamente:",
   ["18,00%", "19,56%", "16,50%", "20,40%"], "B", "1,015¹² − 1."),
  ("Uma taxa de 24% ao ano com capitalização mensal corresponde a uma taxa efetiva anual de aproximadamente:",
   ["24,00%", "26,82%", "25,34%", "28,00%"], "B", "2% a.m. → 1,02¹² − 1."),
  ("A taxa mensal equivalente a 26,82% ao ano é de aproximadamente:", ["2,24%", "1,82%", "2,00%", "2,68%"], "C", "1,2682^(1/12) − 1."),
  ("Um CDB paga 12% ao ano (base 252 dias úteis). Em 126 dias úteis, o rendimento bruto será de aproximadamente:",
   ["6,00%", "5,83%", "6,18%", "5,50%"], "B", "1,12^0,5 − 1."),
  ("Uma taxa de 10% ao ano com capitalização contínua equivale a uma taxa efetiva anual de aproximadamente:",
   ["10,00%", "10,52%", "9,53%", "11,00%"], "B", "e^0,1 − 1."),
  ("O valor presente de R$ 12.100 a receber em 2 anos, à taxa de 10% ao ano, é de:",
   ["R$ 10.000", "R$ 10.890", "R$ 11.000", "R$ 9.917"], "A", "12.100/1,21."),
  ("Sobre taxas de juros, é correto afirmar que:",
   ["em juros compostos, taxas proporcionais são equivalentes", "a taxa efetiva é sempre menor que a nominal",
    "em juros compostos, a taxa efetiva é maior que a nominal quando há mais de uma capitalização por período",
    "a capitalização contínua resulta em taxa efetiva menor que a capitalização mensal"], "C", "Mais capitalizações → "
   "efetiva maior."),
 ],
 cartao=["Compostos: VF = VP(1 + i)ⁿ · VP = VF/(1 + i)ⁿ", "Equivalente: (1 + ia) = (1 + im)¹² — nunca × 12",
         "Nominal → divida pelo nº de capitalizações e componha", "Dias úteis: (1 + i)^(du/252)", "Contínua: e^(r·t)",
         "Erro do diagnóstico: 50% a.a. cap. trimestral = 60,2% efetiva"],
 proxima="<b>A05 · Anuidades e perpetuidades</b> (quarta).",
)

# ============================================================== A05
AULAS["A05"] = dict(
 cod="A05", arquivo="Aula_CFG_A05_Anuidades", titulo="Anuidades e perpetuidades",
 meta="Módulo 01 · Métodos Quantitativos (10%) · item 1.1.4 · cálculo · ≈ 50 min",
 cards=[("Perpetuidade", "VP = PMT / i", "fluxo constante para sempre"), ("Com crescimento", "VP = PMT₁/(i − g)", "Gordon"),
        ("Anuidade", "PMT × [1 − (1+i)⁻ⁿ]/i", "parcelas iguais"), ("Antecipada", "× (1 + i)", "1ª parcela hoje")],
 ideia="uma série de pagamentos iguais vale a <b>soma dos valores presentes</b> de cada parcela. As fórmulas só fazem essa "
       "soma de uma vez. A perpetuidade é a mesma ideia com prazo infinito, e é a base do valuation (Aula A25).",
 secoes=[
  ("As fórmulas", ("tabela", [
    ["Série", "Valor presente", "Observação"],
    ["Anuidade postecipada", "VP = PMT × [1 − (1 + i)⁻ⁿ] / i", "1ª parcela no fim do 1º período (padrão)."],
    ["Anuidade antecipada", "VP = PMT × [1 − (1 + i)⁻ⁿ] / i × (1 + i)", "1ª parcela hoje: vale mais."],
    ["Valor futuro da anuidade", "VF = PMT × [(1 + i)ⁿ − 1] / i", "Ex.: depósitos mensais iguais."],
    ["Parcela (PMT)", "PMT = VP × i / [1 − (1 + i)⁻ⁿ]", "Tabela Price: parcelas iguais."],
    ["Perpetuidade", "VP = PMT / i", "Taxa sobe → valor cai."],
    ["Perpetuidade crescente", "VP = PMT₁ / (i − g)", "PMT₁ = fluxo do próximo período; exige i > g."]], [0.26, 0.42, 0.32])),
  ("Para lembrar", ("texto", [
    "• Taxa e prazo precisam estar na <b>mesma unidade</b>: parcelas mensais → taxa mensal.",
    "• <b>Sem calculadora financeira</b>: calcule (1 + i)ⁿ multiplicando, depois aplique a fórmula. Para prazos curtos, some os "
    "valores presentes um a um, que é mais rápido.",
    "• Na perpetuidade crescente, use o fluxo do <b>próximo</b> período. Se a questão der o fluxo de hoje, multiplique por (1 + g)."])),
  ("Desenhando: quando cai cada parcela", ("flow", SeriesPagamento())),
 ],
 conta=[("Anuidade de 3 anos", "3 parcelas de 1.000 a 10%: 1.000/1,1 + 1.000/1,21 + 1.000/1,331 = 909,09 + 826,45 + 751,31 = 2.486,85."),
        ("Mesma, antecipada", "2.486,85 × 1,10 = 2.735,54."),
        ("Parcela de financiamento", "10.000 em 2 parcelas anuais a 10%: 1 − 1,1⁻² = 0,17355 → PMT = 10.000 × 0,10 / 0,17355 = 5.761,90."),
        ("Perpetuidade crescente", "Próximo fluxo 1.000, g = 3%, i = 8%: 1.000 / 0,05 = 20.000.")],
 barras=[("Perpetuidade simples e crescente", "frequente", 8), ("VP de anuidade (postecipada)", "frequente", 7),
         ("Parcela de financiamento (Price)", "às vezes", 5), ("Antecipada × postecipada", "às vezes", 4),
         ("VF de depósitos", "raro", 3)],
 pegadinhas=[("“Na perpetuidade crescente, use o fluxo de hoje.”", "Use o fluxo do <b>próximo</b> período: D₁ = D₀ × (1 + g)."),
             ("“A anuidade antecipada vale menos que a postecipada.”", "Vale <b>mais</b>: cada parcela é descontada um período a "
              "menos."),
             ("“Parcelas mensais com taxa anual direto na fórmula.”", "Converta para a taxa <b>mensal equivalente</b> antes."),
             ("“Se a taxa sobe, a perpetuidade vale mais.”", "Taxa no denominador: taxa ↑ → valor <b>↓</b>.")],
 questoes=[
  ("Uma renda perpétua de R$ 500 por mês, descontada a 1% ao mês, vale hoje:", ["R$ 5.000", "R$ 50.000", "R$ 6.000", "R$ 500.000"],
   "B", "500/0,01."),
  ("Um ativo pagará R$ 1.000 no próximo ano, valor que crescerá 3% ao ano para sempre. Com taxa de desconto de 8% ao ano, o "
   "valor presente é:", ["R$ 12.500", "R$ 20.000", "R$ 20.600", "R$ 9.090"], "B", "1.000/(0,08 − 0,03)."),
  ("O valor presente de 3 parcelas anuais de R$ 1.000, a primeira daqui a 1 ano, à taxa de 10% ao ano, é de aproximadamente:",
   ["R$ 3.000,00", "R$ 2.735,54", "R$ 2.486,85", "R$ 2.250,00"], "C", "Soma dos VPs."),
  ("Se as mesmas 3 parcelas de R$ 1.000 forem antecipadas (a primeira hoje), o valor presente será de aproximadamente:",
   ["R$ 2.486,85", "R$ 2.735,54", "R$ 3.310,00", "R$ 2.260,77"], "B", "2.486,85 × 1,1."),
  ("Um financiamento de R$ 10.000 será pago em 2 parcelas anuais iguais, a juros de 10% ao ano. Cada parcela será de "
   "aproximadamente:", ["R$ 5.000,00", "R$ 5.500,00", "R$ 5.761,90", "R$ 6.050,00"], "C", "Price."),
  ("Depósitos de R$ 100 no fim de cada mês, durante 12 meses, a 1% ao mês, acumulam aproximadamente:",
   ["R$ 1.200,00", "R$ 1.268,25", "R$ 1.352,10", "R$ 1.126,83"], "B", "100 × (1,01¹² − 1)/0,01."),
  ("Mantidos os fluxos, um aumento da taxa de desconto faz o valor de uma perpetuidade:",
   ["aumentar", "não mudar", "diminuir", "dobrar"], "C", "Taxa no denominador."),
  ("O último dividendo pago por uma ação foi R$ 2,00, com crescimento esperado de 5% ao ano para sempre. Com retorno exigido de "
   "15%, o valor da ação é:", ["R$ 20,00", "R$ 21,00", "R$ 13,33", "R$ 14,00"], "B", "D₁ = 2,10 → 2,10/0,10."),
 ],
 cartao=["Perpetuidade = PMT/i · crescente = PMT₁/(i − g), com PMT₁ = PMT₀(1 + g)", "Anuidade = PMT × [1 − (1 + i)⁻ⁿ]/i",
         "Antecipada = postecipada × (1 + i)", "Parcela = VP × i/[1 − (1 + i)⁻ⁿ]", "Mesma unidade de taxa e prazo",
         "Prazo curto: some os VPs um a um"],
 proxima="<b>A06 · Estatística aplicada a carteiras</b> (mesmo dia, quarta).",
)

# ============================================================== A06
AULAS["A06"] = dict(
 cod="A06", arquivo="Aula_CFG_A06_Estatistica", titulo="Estatística aplicada a carteiras",
 meta="Módulo 01 · Métodos Quantitativos (10%) · itens 1.2 e 1.3 · cálculo · ≈ 50 min",
 cards=[("Normal: ± 1 desvio", "≈ 68%", "± 2 desvios ≈ 95%"), ("Correlação", "ρ = Cov/(σA·σB)", "de −1 a +1"),
        ("Variância amostral", "÷ (n − 1)", "populacional ÷ n"), ("z de 95% (bicaudal)", "1,96", "99% bicaudal: 2,58")],
 ideia="risco em finanças é <b>dispersão</b>. Com média, desvio-padrão e correlação você calcula o retorno e o risco de "
       "qualquer carteira, e usa a curva normal para dizer a probabilidade de um resultado.",
 secoes=[
  ("Medidas que caem", ("tabela", [
    ["Medida", "Como calcular / ler", "Pegada da prova"],
    ["Média aritmética", "Soma ÷ n", "Retorno médio de um período."],
    ["Média geométrica", "[(1 + r₁)(1 + r₂)…]^(1/n) − 1", "Retorno de vários períodos: +50% e −50% → −13,4% (a aritmética "
     "daria 0%)."],
    ["Mediana", "Valor do meio dos dados ordenados", "Não muda quando só os extremos mudam."],
    ["Desvio-padrão (σ)", "Raiz da variância", "Medida de risco total."],
    ["Coeficiente de variação", "σ ÷ média", "Risco por unidade de retorno: menor é melhor."],
    ["Covariância", "Cov = ρ × σA × σB", "Sinal mostra se andam juntos."],
    ["Correlação (ρ)", "Cov ÷ (σA × σB), entre −1 e +1", "ρ = −1 permite zerar o risco com os pesos certos."],
    ["Assimetria", "Positiva: cauda à direita, média > mediana", "Negativa: média < mediana."],
    ["Curtose", "Leptocúrtica: caudas grossas", "Mais eventos extremos que a normal."]], [0.22, 0.4, 0.38])),
  ("Distribuições", ("texto", [
    "• <b>Normal:</b> simétrica. ±1σ ≈ 68%, ±2σ ≈ 95% (exatos: ±1,96σ), ±3σ ≈ 99,7%. z = (x − média)/σ.",
    "• <b>z mais usados:</b> 1,645 (90% bicaudal ou 95% unicaudal), 1,96 (95% bicaudal), 2,33 (99% unicaudal), 2,58 "
    "(99% bicaudal).",
    "• <b>Lognormal:</b> não admite valores negativos e tem assimetria positiva: modela <b>preços</b> de ativos.",
    "• <b>t de Student:</b> parecida com a normal, com caudas mais grossas; usada com amostras pequenas.",
    "• <b>Carteira de 2 ativos:</b> E(Rp) = wA·RA + wB·RB · σp² = wA²σA² + wB²σB² + 2·wA·wB·Cov(A,B)."])),
  ("Desenhando: a curva normal", ("flow", CurvaNormal())),
 ],
 conta=[("Covariância", "ρ = −0,65, σA = 5%, σB = 8%: Cov = −0,65 × 0,05 × 0,08 = −0,0026 (o erro do diagnóstico)."),
        ("Risco da carteira", "60% em A (σ 20%) e 40% em B (σ 10%), ρ = 0: σ² = 0,36 × 0,04 + 0,16 × 0,01 = 0,016 → σ = 12,65%."),
        ("Probabilidade", "Média 0,5%, σ 0,02%: 0,6% está a (0,6 − 0,5)/0,02 = 5σ → probabilidade ≈ 0."),
        ("Média geométrica", "+50% e −50%: √(1,5 × 0,5) = √0,75 = 0,866 → −13,4% por período.")],
 barras=[("Correlação, covariância e risco de carteira", "≈ 1 por prova", 9), ("Normal: intervalos e probabilidade", "frequente", 8),
         ("Média, mediana, moda e assimetria", "às vezes", 5), ("Média geométrica", "às vezes", 4), ("Curtose e lognormal", "raro", 3)],
 pegadinhas=[("“Correlação −1 faz o risco somar zero em qualquer peso.”", "Só zera com os <b>pesos certos</b>; com 50/50 de "
              "σ 10% e 20% sobra 5%."),
             ("“Com assimetria positiva, a média é menor que a mediana.”", "Assimetria positiva puxa a <b>média para cima</b>."),
             ("“A média aritmética mede o retorno acumulado.”", "Para vários períodos, use a <b>geométrica</b>."),
             ("“Preço de ação segue a normal.”", "Preço não fica negativo: <b>lognormal</b>. Retornos é que se aproximam da normal.")],
 questoes=[
  ("Um ativo rendeu +50% em um ano e −50% no ano seguinte. A média geométrica anual dos retornos foi de aproximadamente:",
   ["0%", "−13,4%", "−25,0%", "+13,4%"], "B", "√0,75 − 1."),
  ("Os retornos de um ativo seguem distribuição normal, com média de 10% e desvio-padrão de 5%. A probabilidade de o retorno "
   "ficar entre 0% e 20% é de aproximadamente:", ["68%", "95%", "99,7%", "50%"], "B", "±2σ."),
  ("A covariância entre dois ativos é 0,006 e os desvios-padrão são 10% e 20%. A correlação entre eles é:",
   ["0,03", "0,30", "0,60", "0,12"], "B", "0,006/(0,1 × 0,2)."),
  ("Uma carteira tem 60% no ativo A (σ = 20%) e 40% no B (σ = 10%), com correlação zero. O risco da carteira é de aproximadamente:",
   ["16,0%", "12,65%", "14,0%", "10,0%"], "B", "√0,016."),
  ("Em uma distribuição com assimetria positiva, normalmente:",
   ["média < mediana", "média = mediana = moda", "média > mediana", "não existe moda"], "C", "Cauda à direita."),
  ("O ativo A tem retorno médio de 10% e desvio-padrão de 5%; o B, 20% e 8%. Pelo coeficiente de variação:",
   ["A tem menor risco por unidade de retorno", "B tem menor risco por unidade de retorno", "os dois são iguais",
    "não é possível comparar"], "B", "CV A = 0,5; CV B = 0,4."),
  ("A distribuição mais adequada para modelar o preço de um ativo, que não pode ser negativo, é a:",
   ["normal", "t de Student", "lognormal", "uniforme"], "C", "Lognormal."),
  ("Uma distribuição leptocúrtica, em comparação com a normal, apresenta:",
   ["caudas mais finas", "caudas mais grossas, com mais eventos extremos", "média sempre maior", "assimetria negativa"], "B",
   "Curtose alta."),
 ],
 cartao=["Normal: 68% (±1σ) · 95% (±1,96σ) · 99,7% (±3σ) · z = (x − média)/σ", "ρ = Cov/(σA·σB) · Cov = ρ·σA·σB",
         "σp² = wA²σA² + wB²σB² + 2wAwB·Cov", "Geométrica para vários períodos", "Assimetria + → média > mediana · leptocúrtica = "
         "caudas grossas", "Preço = lognormal · amostra pequena = t de Student"],
 proxima="<b>A07 · Inferência e regressão</b> (quinta).",
)

# ============================================================== A07
AULAS["A07"] = dict(
 cod="A07", arquivo="Aula_CFG_A07_Inferencia_Regressao", titulo="Inferência e regressão",
 meta="Módulo 01 · Métodos Quantitativos (10%) · itens 1.4 e 1.5 · cálculo · ≈ 40 min (você já viu em Econometria)",
 cards=[("Erro padrão da média", "σ / √n", "cai com amostra maior"), ("Rejeita H₀ quando", "p-valor < α", "ex.: 0,03 < 0,05"),
        ("R²", "% explicado", "de 0 a 1"), ("Erro tipo I", "rejeitar H₀ verdadeira", "probabilidade = α")],
 ideia="é a sua Econometria com o vocabulário da ANBIMA. A prova quer <b>interpretação</b>: o que significa o β, o R², o "
       "p-valor e o intervalo de confiança.",
 secoes=[
  ("Amostragem e intervalos", ("texto", [
    "• <b>Aleatória simples</b> (todos com a mesma chance) · <b>sistemática</b> (de k em k) · <b>estratificada</b> (divide em "
    "grupos homogêneos e sorteia em cada um) · <b>por conglomerados</b> (sorteia grupos inteiros).",
    "• <b>Teorema central do limite:</b> com n grande (≥ 30), a média amostral tem distribuição aproximadamente normal, qualquer "
    "que seja a população.",
    "• <b>Intervalo de confiança</b> = média ± z × σ/√n. Amostra maior ou confiança menor → intervalo mais estreito."])),
  ("Testes e regressão", ("tabela", [
    ["Item", "Como ler"],
    ["H₀ e H₁", "H₀ é a hipótese testada (ex.: β = 0). Rejeitar H₀ = achar evidência de efeito."],
    ["Erro tipo I / II", "Tipo I: rejeitar H₀ verdadeira (probabilidade α). Tipo II: não rejeitar H₀ falsa."],
    ["p-valor", "Se p-valor < α, rejeita H₀. Ex.: 0,03 a 5% → rejeita; 0,08 a 5% → não rejeita."],
    ["β (inclinação)", "Variação de Y para cada 1 unidade de X. Cuidado com a direção: é X que explica Y."],
    ["R²", "Parcela da variação de Y explicada pelo modelo. R² = 0,9 explica mais que 0,7."],
    ["Teste t", "Significância de cada coeficiente."],
    ["Teste F / ANOVA", "Significância conjunta do modelo (todos os β = 0?)."]], [0.22, 0.78])),
  ("Desenhando: o teste de hipótese", ("flow", TesteHipotese())),
 ],
 conta=[("Erro padrão", "σ = 20, n = 100: 20/√100 = 2."),
        ("Intervalo de 95%", "Média 50, σ = 10, n = 25: erro padrão = 10/5 = 2 → 50 ± 1,96 × 2 = [46,08; 53,92]."),
        ("Interpretar β", "Ŷ = 2 + 0,25X: se X sobe 1, Y sobe 0,25 (não o contrário).")],
 barras=[("Interpretar β e R²", "frequente", 8), ("Intervalo de confiança", "às vezes", 6), ("p-valor e erros tipo I/II", "às vezes", 5),
         ("Tipos de amostragem", "às vezes", 4), ("Teste F e ANOVA", "raro", 3)],
 pegadinhas=[("“β = 0,25 significa que, se Y sobe 1, X sobe 0,25.”", "É o contrário: <b>X</b> sobe 1 → Y varia 0,25."),
             ("“p-valor alto rejeita H₀.”", "Rejeita com p-valor <b>abaixo</b> de α."),
             ("“Erro tipo I é aceitar H₀ falsa.”", "Isso é o tipo <b>II</b>. Tipo I é rejeitar H₀ verdadeira."),
             ("“Aumentar a amostra alarga o intervalo.”", "n maior → erro padrão menor → intervalo <b>mais estreito</b>.")],
 questoes=[
  ("O erro do tipo I em um teste de hipóteses consiste em:",
   ["não rejeitar H₀ quando ela é falsa", "rejeitar H₀ quando ela é verdadeira", "rejeitar H₁ quando ela é falsa",
    "usar amostra pequena"], "B", "Probabilidade α."),
  ("Em um teste com nível de significância de 5%, o p-valor obtido foi 0,03. A conclusão é:",
   ["não rejeitar H₀", "rejeitar H₀", "aumentar o nível de significância", "o teste é inconclusivo"], "B", "0,03 < 0,05."),
  ("Uma população tem desvio-padrão 20. Em uma amostra de 100 observações, o erro padrão da média é:", ["0,2", "2", "20", "200"],
   "B", "20/10."),
  ("Média amostral 50, desvio-padrão 10, amostra de 25. O intervalo de 95% de confiança (z = 1,96) é aproximadamente:",
   ["[30,4; 69,6]", "[46,08; 53,92]", "[48,04; 51,96]", "[40,0; 60,0]"], "B", "50 ± 1,96 × 2."),
  ("Em uma regressão, o R² é 0,80. Isso indica que:",
   ["80% das observações estão corretas", "80% da variação da variável dependente é explicada pelo modelo",
    "a inclinação é 0,80", "a correlação é 0,64"], "B", "Poder de explicação."),
  ("Na regressão Ŷ = 2 + 0,25X, é correto afirmar que:",
   ["Y aumenta 0,25 para cada aumento de 1 unidade em X", "X aumenta 0,25 para cada aumento de 1 unidade em Y",
    "Y aumenta 2 para cada unidade de X", "o R² é 0,25"], "A", "β = efeito de X em Y."),
  ("A amostragem em que a população é dividida em grupos homogêneos e se sorteiam elementos de cada grupo é a:",
   ["aleatória simples", "sistemática", "estratificada", "por conglomerados"], "C", "Estratificada."),
  ("Mantidos os demais fatores, aumentar o tamanho da amostra faz o intervalo de confiança:",
   ["ficar mais largo", "ficar mais estreito", "não mudar", "deslocar-se para a direita"], "B", "Erro padrão cai."),
 ],
 cartao=["Erro padrão = σ/√n · IC = média ± z·σ/√n", "p-valor < α → rejeita H₀", "Tipo I = rejeitar H₀ verdadeira · tipo II = "
         "não rejeitar H₀ falsa", "β = efeito de X sobre Y · R² = % explicado", "t = cada coeficiente · F = modelo todo",
         "Estratificada = sorteia dentro de grupos · conglomerados = sorteia grupos"],
 proxima="<b>A08 · Mercados, bolsa e balcão</b> (mesmo dia, quinta).",
)

# ============================================================== A08
AULAS["A08"] = dict(
 cod="A08", arquivo="Aula_CFG_A08_Mercados_Ordens", titulo="Mercado primário e secundário, bolsa, balcão e ordens",
 meta="Módulo 05 · Mercados e Instrumentos (15%) · itens 5.1.1 a 5.1.5 · teoria · ≈ 50 min",
 cards=[("Liquidação de ações", "D+2", "dois dias úteis"), ("Mercado primário", "emissão", "dinheiro vai à empresa"),
        ("Mercado secundário", "liquidez", "troca entre investidores"), ("Contraparte central", "B3", "garante a liquidação")],
 ideia="no <b>primário</b> a empresa vende papéis novos e recebe o dinheiro; no <b>secundário</b> os investidores trocam "
       "esses papéis entre si, e isso dá liquidez. A prova pergunta onde cada coisa é negociada e como funciona cada tipo de ordem.",
 secoes=[
  ("Onde se negocia", ("tabela", [
    ["Ambiente", "Como funciona", "Exemplos"],
    ["<b>Bolsa</b>", "Mercado organizado, com pregão eletrônico, regras de negociação, transparência de preços e contraparte "
     "central.", "Ações, BDRs, fundos listados, opções e futuros."],
    ["<b>Balcão organizado</b>", "Registro e negociação em sistema de entidade autorizada (B3), com regras, mas sem pregão.",
     "Debêntures, CDB, CRI, CRA, swaps."],
    ["<b>Balcão não organizado</b>", "Negociação direta entre as partes, sem sistema de negociação.", "Operações bilaterais."],
    ["<b>Formador de mercado</b>", "Instituição que mantém ofertas firmes de compra e de venda, com spread máximo.",
     "Aumenta a liquidez e reduz o spread."]], [0.22, 0.5, 0.28])),
  ("Tipos de ordem", ("tabela", [
    ["Ordem", "O que o cliente pede"],
    ["A mercado", "Executar já, ao melhor preço disponível."],
    ["Limitada", "Executar só a preço igual ou melhor que o indicado (máximo na compra, mínimo na venda)."],
    ["Administrada", "Quantidade definida; o momento e o preço ficam a critério do intermediário."],
    ["Discricionária", "Dada por quem administra várias carteiras; o gestor define depois como dividir entre os clientes."],
    ["Stop (stop loss / stop gain)", "Vira ordem quando o preço atinge um gatilho: limita a perda ou realiza o ganho."],
    ["Casada", "Compra de um ativo e venda de outro, só executadas juntas."],
    ["De financiamento", "Compra (ou venda) em um mercado e operação inversa em outro, com prazos diferentes."]], [0.3, 0.7])),
  ("Liquidação", ("texto", [
    "• Ações à vista liquidam em <b>D+2</b>: o dinheiro e as ações trocam de mão dois dias úteis depois do negócio.",
    "• A B3 é <b>contraparte central</b>: se um lado não paga, a câmara garante a liquidação ao outro (com as garantias "
    "depositadas pelos participantes).",
    "• Custos: corretagem (da corretora), emolumentos e taxa de liquidação (da B3)."])),
  ("Desenhando: o caminho de uma ordem", ("flow", CaminhoOrdem())),
 ],
 barras=[("Tipos de ordem", "≈ 1 por prova", 8), ("Primário × secundário", "frequente", 7), ("Bolsa × balcão", "frequente", 6),
         ("Formador de mercado", "às vezes", 5), ("Liquidação e contraparte central", "às vezes", 4)],
 pegadinhas=[("“No mercado secundário a empresa recebe o dinheiro.”", "No secundário o dinheiro vai para <b>quem vende</b>. A "
              "empresa só recebe no primário."),
             ("“Ordem limitada garante a execução.”", "Garante o <b>preço</b>, não a execução. A ordem a mercado garante a "
              "execução, não o preço."),
             ("“Debêntures são negociadas só em bolsa.”", "A maioria é registrada e negociada no <b>balcão organizado</b>."),
             ("“Ordem administrada: o cliente define o preço.”", "Na administrada o <b>intermediário</b> escolhe o momento e o preço.")],
 questoes=[
  ("No mercado primário de ações:",
   ["os investidores negociam entre si ações já existentes", "a companhia emite novas ações e recebe os recursos",
    "só investidores profissionais podem atuar", "não há participação de intermediários"], "B", "Emissão."),
  ("A principal função do mercado secundário é:",
   ["financiar diretamente as empresas", "dar liquidez aos títulos já emitidos", "definir a taxa Selic",
    "garantir rentabilidade aos investidores"], "B", "Liquidez."),
  ("A ordem em que o investidor determina o preço máximo de compra (ou mínimo de venda) é a ordem:",
   ["a mercado", "limitada", "administrada", "casada"], "B", "Limitada."),
  ("Um investidor quer vender uma ação automaticamente se o preço cair a R$ 18, para limitar a perda. Ele deve usar uma ordem:",
   ["de financiamento", "casada", "stop loss", "discricionária"], "C", "Stop loss."),
  ("O formador de mercado (market maker):",
   ["garante a rentabilidade do ativo", "mantém ofertas firmes de compra e venda, aumentando a liquidez",
    "define o preço das ofertas públicas", "é o órgão que fiscaliza a bolsa"], "B", "Liquidez."),
  ("A liquidação das operações com ações no mercado à vista da B3 ocorre em:", ["D+0", "D+1", "D+2", "D+3"], "C", "D+2."),
  ("Debêntures e CDBs são, em geral, registrados e negociados no:",
   ["pregão da bolsa", "mercado de balcão organizado", "mercado futuro", "sistema Selic"], "B", "Balcão organizado."),
  ("Na ordem administrada, o investidor:",
   ["define só a quantidade, e o intermediário escolhe o momento e o preço", "define o preço máximo",
    "vincula a compra de um ativo à venda de outro", "pede execução imediata ao melhor preço"], "A", "Administrada."),
 ],
 cartao=["Primário = emissão (dinheiro à empresa) · secundário = liquidez (dinheiro a quem vende)", "Bolsa = pregão e contraparte "
         "central · balcão organizado = debêntures, CDB, CRI, CRA", "A mercado = executa já · limitada = garante o preço",
         "Administrada = intermediário escolhe · discricionária = gestor divide depois", "Stop = gatilho · casada = compra + venda juntas",
         "Ações à vista: D+2"],
 proxima="<b>A09 · Ofertas públicas</b> (sexta).",
)

# ============================================================== A09
AULAS["A09"] = dict(
 cod="A09", arquivo="Aula_CFG_A09_Ofertas", titulo="Ofertas públicas de ações e títulos",
 meta="Módulo 05 · Mercados e Instrumentos (15%) · itens 5.1.6 e 5.1.7 · teoria com uma conta · ≈ 50 min",
 cards=[("Lote suplementar", "até 15%", "greenshoe, com estabilização"), ("Ritos (RCVM 160)", "2", "ordinário e automático"),
        ("Garantia firme", "sobra fica", "com o coordenador"), ("Primária", "diluição", "ações novas")],
 ideia="uma oferta pública é a venda de valores mobiliários ao público com o trabalho de um intermediário (o coordenador). A "
       "prova pergunta <b>quem recebe o dinheiro</b>, <b>quem fica com a sobra</b> e <b>como se forma o preço</b>.",
 secoes=[
  ("Tipos de oferta", ("tabela", [
    ["Tipo", "O que acontece", "Para onde vai o dinheiro"],
    ["<b>IPO</b>", "Primeira oferta de ações da empresa na bolsa.", "Depende: primária ou secundária."],
    ["<b>Follow-on</b>", "Nova oferta de uma empresa que já é listada.", "Depende: primária ou secundária."],
    ["<b>Primária</b>", "Emissão de ações novas: aumenta o capital e dilui quem não comprar.", "Para a <b>empresa</b>."],
    ["<b>Secundária</b>", "Acionistas atuais vendem as suas ações.", "Para os <b>acionistas vendedores</b>."]], [0.18, 0.52, 0.3])),
  ("Regimes de colocação", ("tabela", [
    ["Regime", "Compromisso do coordenador"],
    ["<b>Garantia firme</b>", "Se compromete a comprar o que o mercado não comprar: a sobra fica com ele."],
    ["<b>Melhores esforços</b>", "Só se compromete a tentar vender; a sobra fica com a empresa (a oferta pode não sair inteira)."],
    ["<b>Stand-by</b>", "Fica com a sobra para revender depois no mercado."]], [0.24, 0.76])),
  ("Como se forma o preço e o que mais cai", ("texto", [
    "• <b>Bookbuilding:</b> o coordenador coleta intenções de investimento dentro de uma faixa indicativa de preço e fixa o "
    "preço pela demanda.",
    "• <b>Roadshow:</b> apresentações da oferta a investidores. <b>Período de silêncio:</b> a empresa e os participantes "
    "evitam falar da oferta fora dos documentos oficiais.",
    "• <b>Lote suplementar (greenshoe):</b> até 15% da quantidade inicial, nas mesmas condições, usado para estabilizar o "
    "preço depois da estreia. <b>Lote adicional:</b> aumenta a oferta, sem relação com a estabilização.",
    "• <b>Resolução CVM 160</b> (vale desde 2023): todas as ofertas públicas são registradas na CVM, por dois ritos: "
    "<b>ordinário</b> (com análise prévia da CVM) e <b>automático</b> (registro sem análise prévia, em hipóteses previstas). "
    "Os detalhes da norma ficam para a Aula A39.",
    "• <b>Preço depois de um follow-on primário:</b> (valor de mercado antigo + dinheiro novo) ÷ total de ações."])),
  ("Desenhando: a oferta pública", ("flow", OfertaPublica())),
 ],
 conta=[("Preço depois do follow-on", "1 milhão de ações a R$ 50 + 500 mil novas a R$ 40: (50 milhões + 20 milhões) / 1,5 "
         "milhão = R$ 46,67."), ("Diluição", "Quem tinha 10% e não comprou na oferta: 100 mil / 1,5 milhão = 6,67%.")],
 barras=[("Garantia firme × melhores esforços × stand-by", "≈ 1 por prova", 9), ("Primária × secundária; IPO × follow-on",
         "frequente", 8), ("Bookbuilding e lote suplementar", "às vezes", 6), ("Ritos da RCVM 160", "às vezes", 5),
         ("Preço depois da emissão", "raro", 3)],
 pegadinhas=[("“Na oferta secundária, a empresa recebe os recursos.”", "Na secundária quem recebe são os <b>acionistas "
              "vendedores</b>."),
             ("“IPO é sempre oferta primária.”", "IPO é a <b>primeira</b> oferta; pode ser primária, secundária ou as duas."),
             ("“Na melhores esforços, o coordenador fica com a sobra.”", "Isso é a <b>garantia firme</b>."),
             ("“O lote suplementar não tem limite.”", "Até <b>15%</b> da quantidade inicial, ligado à estabilização.")],
 questoes=[
  ("Em uma oferta secundária de ações:",
   ["a companhia recebe os recursos e emite novas ações", "os acionistas vendedores recebem os recursos",
    "o capital social da companhia aumenta", "os atuais acionistas são diluídos"], "B", "Secundária."),
  ("No regime de garantia firme, a instituição coordenadora:",
   ["só se compromete a tentar vender os papéis", "subscreve os papéis que não forem vendidos ao mercado",
    "define o preço por leilão na bolsa", "dispensa o registro na CVM"], "B", "Sobra fica com o coordenador."),
  ("No regime de melhores esforços:",
   ["o coordenador assume o risco da sobra", "a emissão pode não ser colocada integralmente, sem obrigação do coordenador de "
    "comprar a sobra", "a oferta é exclusiva para investidores profissionais", "o preço é fixado pelo Copom"], "B",
   "Sem garantia."),
  ("O processo de coleta de intenções de investimento para definir o preço de uma oferta é chamado de:",
   ["roadshow", "bookbuilding", "greenshoe", "stand-by"], "B", "Bookbuilding."),
  ("O lote suplementar (greenshoe):",
   ["é limitado a 15% da quantidade inicial e está ligado à estabilização do preço", "não tem limite de quantidade",
    "é obrigatório em toda oferta", "é vendido a preço diferente do da oferta"], "A", "Até 15%."),
  ("Uma empresa tem 1 milhão de ações cotadas a R$ 50 e faz um follow-on primário de 500 mil ações a R$ 40. O preço teórico "
   "depois da oferta é:", ["R$ 45,00", "R$ 50,00", "R$ 46,67", "R$ 40,00"], "C", "70 milhões / 1,5 milhão."),
  ("Pela Resolução CVM 160, os ritos de registro de oferta pública são:",
   ["restrito e amplo", "ordinário e automático", "primário e secundário", "com e sem garantia firme"], "B", "Dois ritos."),
  ("Follow-on é:",
   ["a primeira oferta pública de ações de uma empresa", "uma nova oferta de ações de uma empresa que já é listada",
    "a oferta de títulos públicos pelo Tesouro", "a recompra de ações pela empresa"], "B", "Oferta subsequente."),
 ],
 cartao=["Primária = dinheiro à empresa (diluição) · secundária = dinheiro a quem vende", "IPO = primeira oferta · follow-on = "
         "oferta seguinte", "Garantia firme = sobra com o coordenador · melhores esforços = sem garantia · stand-by = revende a sobra",
         "Bookbuilding = preço pela demanda · roadshow · período de silêncio", "Greenshoe ≤ 15%, para estabilizar",
         "RCVM 160: rito ordinário e automático · preço pós-oferta = (valor antigo + dinheiro novo)/total de ações"],
 proxima="<b>A10 · Operações na B3 e segmentos de listagem</b> (sábado).",
)

# ============================================================== A10
AULAS["A10"] = dict(
 cod="A10", arquivo="Aula_CFG_A10_B3_Segmentos", titulo="Operações na B3 e segmentos de listagem",
 meta="Módulo 05 · Mercados e Instrumentos (15%) · item 5.1.8 · teoria · ≈ 50 min",
 cards=[("Tag along legal (ON)", "80%", "Lei das S.A."), ("Tag along Novo Mercado", "100%", "só ações ON"),
        ("Conselho no Nível 2", "≥ 5", "20% independentes"), ("Conselho no Novo Mercado", "≥ 3", "2 ou 20% independentes")],
 ideia="a B3 permite apostar na queda (venda a descoberto com aluguel) e operar alavancado (conta margem). Os <b>segmentos de "
       "listagem</b> são “selos” de governança: quanto mais alto, mais direitos para o minoritário.",
 secoes=[
  ("Operações", ("tabela", [
    ["Operação", "Como funciona", "Risco / detalhe"],
    ["<b>Venda a descoberto</b>", "Vende uma ação que não tem, alugando-a, para recomprar mais barato depois.",
     "Ganha com a queda. Perda teoricamente <b>ilimitada</b> se a ação subir."],
    ["<b>Aluguel de ações</b>", "O doador empresta as ações e recebe uma taxa; o tomador paga a taxa e deixa garantias.",
     "O doador continua com direito aos proventos (o tomador os reembolsa)."],
    ["<b>Conta margem</b>", "Compra com dinheiro emprestado pela corretora, dando ativos em garantia.", "Alavanca ganhos e perdas."],
    ["<b>Chamada de margem</b>", "Pedido de mais garantias quando a posição perde valor.", "Se não atender, a posição é "
     "liquidada."],
    ["<b>Day trade</b>", "Compra e venda no mesmo dia.", "Tributação própria (Aula A40)."]], [0.22, 0.46, 0.32])),
  ("Segmentos de listagem", ("tabela", [
    ["Segmento", "Ações", "Principais exigências"],
    ["<b>Novo Mercado</b>", "Só <b>ON</b>", "Tag along de 100%; conselho com no mínimo 3 membros, sendo 2 ou 20% (o que for maior) "
     "independentes, mandato unificado de até 2 anos; free float mínimo; câmara de arbitragem."],
    ["<b>Nível 2</b>", "ON e PN", "Tag along de 100% para ON e PN; conselho com no mínimo 5 membros, 20% independentes, mandato "
     "unificado de até 2 anos; câmara de arbitragem."],
    ["<b>Nível 1</b>", "ON e PN", "Free float mínimo de 25%; mais transparência (calendário de eventos, divulgação)."],
    ["<b>Básico</b>", "ON e PN", "Só as regras da lei e da CVM."],
    ["<b>Bovespa Mais</b>", "ON (Mais) / ON e PN (Mais Nível 2)", "Para empresas menores que querem acessar o mercado aos poucos."]],
   [0.18, 0.17, 0.65])),
  ("Tag along", ("texto", [
    "• <b>Tag along</b> é o direito do minoritário de vender as suas ações junto com o controlador, quando o controle é vendido.",
    "• Pela Lei das S.A., é de <b>80%</b> do preço pago ao controlador, só para ações <b>ordinárias</b>.",
    "• Novo Mercado e Nível 2 elevam para <b>100%</b> (no Nível 2, também para as preferenciais)."])),
  ("Desenhando: venda a descoberto e segmentos", ("flow", DescobertoSegmentos())),
 ],
 barras=[("Novo Mercado × Nível 2 × Nível 1", "≈ 1 por prova", 9), ("Venda a descoberto e aluguel", "frequente", 7),
         ("Tag along (80% × 100%)", "frequente", 6), ("Conta margem e chamada de margem", "às vezes", 4),
         ("Bovespa Mais", "raro", 2)],
 pegadinhas=[("“No Novo Mercado a empresa pode ter ações PN.”", "Novo Mercado é <b>só ON</b>. Quem permite PN é o Nível 2."),
             ("“O conselho do Novo Mercado tem no mínimo 5 membros.”", "No Novo Mercado são <b>3</b>; os 5 com 20% "
              "independentes são do <b>Nível 2</b>."),
             ("“O tag along da Lei das S.A. é de 100%.”", "Na lei é <b>80%</b> e só para ON."),
             ("“Na venda a descoberto a perda máxima é o valor vendido.”", "A ação pode subir sem limite: a perda é "
              "teoricamente <b>ilimitada</b>."),
             ("“Quem empresta a ação perde os dividendos.”", "O doador mantém o direito aos proventos.")],
 questoes=[
  ("Um investidor que acredita na queda de uma ação, mas não a possui, pode:",
   ["comprar a ação a termo", "alugar a ação e vendê-la a descoberto", "comprar uma opção de compra", "fazer uma ordem casada"],
   "B", "Venda a descoberto com aluguel."),
  ("No aluguel de ações, o doador:",
   ["perde o direito aos proventos", "recebe uma taxa e mantém o direito aos proventos", "paga a taxa ao tomador",
    "assume o risco de a ação cair a zero no lugar do tomador"], "B", "Doador recebe a taxa."),
  ("O risco máximo de uma venda a descoberto é:",
   ["limitado ao valor vendido", "limitado à taxa de aluguel", "teoricamente ilimitado", "zero, pois há garantias"], "C",
   "A ação pode subir sem limite."),
  ("Uma empresa listada no Novo Mercado:",
   ["pode emitir ações preferenciais sem limite", "só pode ter ações ordinárias", "não precisa ter conselheiros independentes",
    "tem tag along de 80%"], "B", "Só ON."),
  ("Pela Lei das S.A., o tag along garantido aos acionistas minoritários com ações ordinárias, na alienação do controle, é de:",
   ["50%", "80%", "100%", "não há tag along na lei"], "B", "80%."),
  ("O segmento que permite ações preferenciais e exige conselho com no mínimo 5 membros, sendo 20% independentes, é o:",
   ["Novo Mercado", "Nível 2", "Nível 1", "Bovespa Mais"], "B", "Nível 2."),
  ("Na conta margem, a chamada de margem ocorre quando:",
   ["o investidor lucra acima do esperado", "as garantias ficam insuficientes porque a posição perdeu valor",
    "a corretora quer aumentar a corretagem", "a ação paga dividendos"], "B", "Garantias insuficientes."),
  ("O tag along previsto no Novo Mercado é de:", ["80% para ON", "100%", "70%", "não há"], "B", "100%."),
 ],
 cartao=["Venda a descoberto = aluga e vende · ganha na queda · perda ilimitada", "Aluguel: doador recebe taxa e mantém proventos",
         "Conta margem = compra alavancada · chamada de margem = repor garantia", "Novo Mercado: só ON, tag along 100%, conselho ≥ 3 "
         "(2 ou 20% indep.)", "Nível 2: ON e PN, tag along 100%, conselho ≥ 5 (20% indep.) · Nível 1: free float 25%",
         "Tag along da lei = 80%, só ON"],
 proxima="sábado também tem a revisão do Simulado 01 (questões 2, 4, 6, 16 e 22). Semana que vem: <b>A11 · Índices de mercado</b>.",
)

if __name__ == "__main__":
    escolhidas = sys.argv[1:] or list(AULAS)
    for k in escolhidas:
        gerar(AULAS[k])
