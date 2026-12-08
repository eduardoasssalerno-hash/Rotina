#!/usr/bin/env python3
"""Cartões de revisão espaçada da CFG (tabela public.flashcards, migração 019).

- CARTOES_AULA: frente e verso de cada aula, tirados do "cartão de revisão" da aula. Entram sem data: o app libera
  quando a tarefa da aula é marcada como feita (1º retorno no dia seguinte).
- ERROS: questões erradas nas correções (múltipla escolha, com as alternativas na ordem do PDF). O 1º simulado
  (diagnóstico TORO 01) fica de fora, a pedido do Eduardo.

Uso: python3 ferramentas/estudos/flashcards_cfg.py [A11 ...]  → imprime o SQL de insert (só das aulas pedidas, ou de tudo).
Toda aula nova: acrescentar os cartões aqui e rodar o SQL. Todo erro corrigido: acrescentar em ERROS."""
import json, sys

CARTOES_AULA = {
 "A01": [
  ("Quem fixa a meta de inflação? E quem fixa a meta da Selic?", "CMN fixa a meta de inflação (IPCA). Copom fixa a meta da Selic."),
  ("Quem são os 3 membros do CMN e quem preside?", "Ministro da Fazenda (preside), ministra do Planejamento e Orçamento e presidente do BC."),
  ("Quem emite a moeda no Brasil?", "O Banco Central (o CMN autoriza; a Casa da Moeda só fabrica por encomenda do BC)."),
  ("CVM: o que regula e como pune?", "Valores mobiliários (ações, debêntures, cotas de fundos, derivativos). Pune só administrativamente."),
  ("Susep × Previc", "Susep: seguros, previdência aberta (PGBL e VGBL) e capitalização. Previc: previdência fechada (fundos de pensão)."),
  ("Banco de investimento capta depósito à vista?", "Não. Quem capta depósito à vista e \"cria moeda\" é o banco comercial."),
  ("FGC: quanto garante?", "R$ 250 mil por CPF por instituição, teto de R$ 1 milhão a cada 4 anos. Não cobre debênture, CRI, CRA nem fundo."),
 ],
 "A02": [
  ("Meta de inflação: índice, centro, tolerância e quando descumpre", "IPCA, 3% ± 1,5 ponto (1,5% a 4,5%). Descumpre com 6 meses seguidos fora do intervalo."),
  ("IPCA × INPC: quem calcula e para quem", "Os dois são do IBGE. IPCA: famílias de 1 a 40 salários mínimos (meta). INPC: 1 a 5 salários mínimos (reajuste salarial)."),
  ("Composição do IGP-M e quem calcula", "FGV: 60% IPA (atacado) + 30% IPC (consumidor) + 10% INCC (construção). Coleta do dia 21 ao dia 20."),
  ("Selic over × taxa DI", "Selic over: compromissadas de 1 dia com títulos públicos (no Selic). DI: operações de 1 dia entre bancos (B3)."),
  ("O que a TR corrige? E a TLP?", "TR: poupança e FGTS. TLP: IPCA + juro real da NTN-B de 5 anos, nos financiamentos do BNDES."),
  ("Regra da poupança", "Selic acima de 8,5% a.a.: 0,5% ao mês + TR. Selic de 8,5% ou menos: 70% da Selic + TR."),
  ("Juro real (fórmula de Fisher)", "(1 + nominal) = (1 + real) × (1 + inflação). Ex.: 1,12 ÷ 1,05 − 1 = 6,67% (não é 12 − 5)."),
  ("Política monetária contracionista: o que o BC faz?", "Sobe a Selic, vende títulos, sobe o compulsório e o redesconto."),
 ],
 "A03": [
  ("O dólar sobe de R$ 5,00 para R$ 5,50: o que aconteceu com o real?", "Depreciou. Bom para exportar, ruim para importar e para a inflação."),
  ("O que entra em transações correntes? E na conta financeira?", "Transações correntes: balança comercial, serviços e rendas. Conta financeira: investimento direto, em carteira e derivativos."),
  ("Paridade coberta de juros", "Dólar futuro = à vista × (1 + juro no Brasil) ÷ (1 + juro em dólar). Ex.: 5 × 1,10 ÷ 1,04 = 5,29."),
  ("Cupom cambial", "(1 + DI) ÷ (1 + variação do dólar) − 1. Ex.: 1,10 ÷ 1,05 − 1 = 4,76%."),
  ("Resultado primário × nominal", "Primário = receitas − despesas, sem juros. Nominal = primário − juros da dívida."),
  ("Swap cambial tradicional: o que o BC paga e recebe?", "Paga a variação do dólar e recebe DI. Protege contra a alta do dólar sem gastar reservas. (Reverso: o contrário.)"),
  ("Crowding out e curva de Laffer", "Crowding out: gasto público ↑ → juros ↑ → investimento privado ↓. Laffer: acima de certa alíquota, subir imposto reduz a arrecadação."),
 ],
 "A04": [
  ("Juros compostos: VF e VP", "VF = VP × (1 + i)ⁿ. VP = VF ÷ (1 + i)ⁿ."),
  ("Taxa equivalente anual de 1% ao mês", "(1,01)¹² − 1 = 12,68% a.a. Nunca multiplique por 12 (isso é taxa proporcional, de juros simples)."),
  ("24% a.a. nominal com capitalização mensal: qual a efetiva?", "24 ÷ 12 = 2% ao mês → (1,02)¹² − 1 = 26,82% a.a."),
  ("Fator em dias úteis", "(1 + i)^(du/252). Ex.: 12% a.a. por 126 du = 1,12^0,5 − 1 = 5,83%."),
  ("Capitalização contínua", "Fator = e^(r × t). 10% a.a. contínua = e^0,1 − 1 = 10,52%."),
 ],
 "A05": [
  ("VP de uma anuidade postecipada", "VP = PMT × [1 − (1 + i)⁻ⁿ] ÷ i (1ª parcela no fim do 1º período)."),
  ("Anuidade antecipada × postecipada", "Antecipada = postecipada × (1 + i): a 1ª parcela é hoje, vale mais."),
  ("Perpetuidade simples e crescente", "Simples: PMT ÷ i. Crescente: PMT₁ ÷ (i − g), com PMT₁ = fluxo do próximo período (exige i > g)."),
  ("Parcela de um financiamento (Price)", "PMT = VP × i ÷ [1 − (1 + i)⁻ⁿ]."),
  ("Erro clássico nas séries", "Taxa e prazo em unidades diferentes: parcelas mensais pedem taxa mensal."),
 ],
 "A06": [
  ("Normal: quanto cabe em ±1σ, ±2σ e ±3σ?", "68%, 95% (exato: ±1,96σ) e 99,7%. z = (x − média) ÷ σ."),
  ("Correlação e covariância", "ρ = Cov ÷ (σA × σB). Cov = ρ × σA × σB. ρ = −1 permite zerar o risco."),
  ("Variância de uma carteira de 2 ativos", "σp² = wA²σA² + wB²σB² + 2 × wA × wB × Cov(A,B)."),
  ("Média geométrica × aritmética", "Para vários períodos, use a geométrica: +50% e −50% → −13,4% (a aritmética daria 0%)."),
  ("Assimetria positiva e curtose alta", "Assimetria +: cauda à direita, média > mediana. Leptocúrtica: caudas grossas (mais extremos)."),
  ("Distribuição dos preços de ativos", "Lognormal (não fica negativa, assimetria positiva). Amostra pequena: t de Student."),
 ],
 "A07": [
  ("Erro padrão e intervalo de confiança", "Erro padrão = σ ÷ √n. IC = média ± z × σ ÷ √n."),
  ("Quando rejeitar H₀?", "Quando o p-valor < α. Ex.: p = 0,03 a 5% → rejeita; p = 0,08 → não rejeita."),
  ("Erro tipo I × tipo II", "Tipo I: rejeitar H₀ verdadeira (probabilidade α). Tipo II: não rejeitar H₀ falsa (β)."),
  ("O que dizem β e R² numa regressão?", "β: quanto Y muda para cada 1 de X. R²: % da variação de Y explicada pelo modelo."),
  ("Teste t × teste F", "t: cada coeficiente. F (ANOVA): o modelo todo (todos os β = 0?)."),
  ("Amostragem estratificada × por conglomerados", "Estratificada: sorteia dentro de cada grupo. Conglomerados: sorteia grupos inteiros."),
 ],
 "A08": [
  ("Mercado primário × secundário", "Primário: emissão, o dinheiro vai para a empresa. Secundário: liquidez, o dinheiro vai para quem vende."),
  ("Bolsa × balcão organizado", "Bolsa: pregão e contraparte central (ações). Balcão organizado: registro na B3, sem pregão (debêntures, CDB, CRI, CRA)."),
  ("Ordem a mercado × limitada", "A mercado: executa já, garante a execução. Limitada: garante o preço (pode não executar)."),
  ("Ordem administrada × discricionária", "Administrada: o intermediário escolhe momento e preço. Discricionária: o gestor divide depois entre os clientes."),
  ("Stop e ordem casada", "Stop: vira ordem quando o preço toca o gatilho. Casada: compra e venda só executadas juntas."),
  ("Liquidação das ações à vista", "D+2, com a B3 como contraparte central."),
 ],
 "A09": [
  ("Oferta primária × secundária: para onde vai o dinheiro?", "Primária: para a empresa (ações novas, dilui). Secundária: para os acionistas vendedores."),
  ("IPO × follow-on", "IPO: a primeira oferta de ações. Follow-on: oferta de quem já é listada. Os dois podem ser primários ou secundários."),
  ("Garantia firme × melhores esforços × stand-by", "Garantia firme: o coordenador compra a sobra. Melhores esforços: só tenta vender. Stand-by: fica com a sobra e revende."),
  ("Bookbuilding", "Coleta de intenções dentro de uma faixa de preço; o preço sai da demanda."),
  ("Lote suplementar (greenshoe)", "Até 15% da quantidade inicial, nas mesmas condições, para estabilizar o preço."),
  ("Resolução CVM 160: quais ritos?", "Ordinário (com análise prévia da CVM) e automático (sem análise prévia, nas hipóteses da norma)."),
 ],
 "A10": [
  ("Venda a descoberto", "Aluga a ação e vende; ganha se cair. Perda teoricamente ilimitada se subir."),
  ("Aluguel de ações: o doador perde os proventos?", "Não. O doador recebe a taxa e mantém o direito aos proventos (o tomador reembolsa)."),
  ("Conta margem e chamada de margem", "Conta margem: compra com dinheiro emprestado (alavanca). Chamada de margem: pedido de mais garantias."),
  ("Novo Mercado: ações e tag along", "Só ações ON, tag along de 100%, conselho com no mínimo 3 membros (2 ou 20% independentes)."),
  ("Nível 2 × Nível 1", "Nível 2: ON e PN, tag along 100% para todas, conselho ≥ 5 (20% indep.). Nível 1: free float de 25% e mais transparência."),
  ("Tag along da Lei das S.A.", "80% do preço pago ao controlador, só para ações ordinárias."),
 ],
}

# Questões erradas (ou em branco) nas correções. data = dia da correção; a 1ª revisão é no dia seguinte.
ERROS = [
 dict(aula="A02", fonte="Aula A02, questão 4 (ficou em branco)", data="2026-12-07",
      frente="Com a meta da Selic em 6% ao ano, a caderneta de poupança passa a render:",
      alternativas=["0,5% ao mês + TR", "70% da Selic + TR, ou seja, 4,2% ao ano + TR", "100% do CDI", "6% ao ano + TR"], correta=1,
      explicacao="Selic de 8,5% ou menos → 70% da Selic + TR: 70% × 6% = 4,2% ao ano + TR. Com Selic acima de 8,5%, seria 0,5% ao mês + TR."),
 dict(aula="A03", fonte="Aula A03, questão 7", data="2026-12-08",
      frente="Quando o Banco Central oferta swap cambial tradicional, ele:",
      alternativas=["vende dólares das reservas no mercado à vista", "fixa a taxa de câmbio", "compra dólares no mercado futuro",
                    "assume a ponta que paga a variação cambial e recebe juros, oferecendo proteção contra a alta do dólar"], correta=3,
      explicacao="O BC paga a variação do dólar e recebe DI: protege o mercado contra a alta sem gastar reservas. Você marcou C (comprar dólar no futuro)."),
]


def q(t):
    return "null" if t is None else "'" + str(t).replace("'", "''") + "'"


def sql(aulas=None, erros=True):
    user = "(select user_id from public.tarefas where titulo ilike 'CFG%' limit 1)"
    linhas = []
    for cod, cartoes in CARTOES_AULA.items():
        if aulas and cod not in aulas: continue
        for i, (f, v) in enumerate(cartoes):
            linhas.append(f"({user}, {q(cod)}, 'aula', 'frente_verso', {q(f)}, {q(v)}, null, null, null, {q('Aula ' + cod)}, null, {i})")
    if erros:
        for i, e in enumerate(ERROS):
            prox = f"(date '{e['data']}' + 1)"
            linhas.append(f"({user}, {q(e['aula'])}, 'erro', 'multipla', {q(e['frente'])}, null, {q(json.dumps(e['alternativas'], ensure_ascii=False))}::jsonb, "
                          f"{e['correta']}, {q(e['explicacao'])}, {q(e['fonte'])}, {prox}, {i})")
    return ("insert into public.flashcards (user_id, aula, origem, tipo, frente, verso, alternativas, correta, explicacao, fonte, proxima, ordem) values\n"
            + ",\n".join(linhas) + ";")


if __name__ == "__main__":
    pedidas = sys.argv[1:] or None
    print(sql(pedidas, erros=not pedidas))
