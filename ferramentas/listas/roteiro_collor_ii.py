#!/usr/bin/env python3
"""Roteiro de fala do tópico 8 (Plano Collor II) do seminário de Economia Brasileira I,
seguindo os slides 25 a 27 do PowerPoint do grupo. Uso: python3 ferramentas/listas/roteiro_collor_ii.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base
from base import *  # noqa
from reportlab.platypus import SimpleDocTemplate
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm

SAIDA = "public/arquivos/Roteiro_Seminario_Collor_II.pdf"
story = base.story


def SLIDE(titulo, no_slide, fala, chaves):
    from reportlab.platypus import KeepTogether
    n = len(story)
    AH(titulo)
    P(f"<b>O que está no slide:</b> {no_slide}")
    CALL("<b>Fala sugerida</b><br/>" + fala, fundo="#F4F8EC", borda="#A9C77A")
    bloco = story[n:]
    del story[n:]
    story.append(KeepTogether(bloco))  # o título do slide não fica separado da fala
    P(f"<b>Palavras-chave (se der branco):</b> {chaves}")


P("Seminário · Tópico 8 · Plano Collor II", atit)
P("Roteiro de fala para os slides 25, 26 e 27 · Economia Brasileira I", asub)
CALL("<b>Como usar:</b> leia a fala em voz alta duas vezes com o cronômetro. Na terceira vez, use só as "
     "palavras-chave. Não precisa decorar: fale com as suas palavras, seguindo a ordem. "
     "Em ritmo calmo, apontando para o slide, a fala dá cerca de 7 minutos. Os 3 que sobram dos 10 são folga para "
     "pausas, perguntas do professor ou para explicar com calma um ponto que gerar dúvida.")

T([["Slide", "Assunto", "Tempo"],
   ["25", "Abertura: contexto e novo diagnóstico", "1 min 30"],
   ["26", "Do overnight à TR: as medidas financeiras", "3 min"],
   ["27", "Neogradualismo e resistência no Congresso", "2 min"],
   ["—", "Ponte para o Integrante 9", "30 s"],
   ["", "<b>Total</b>", "<b>≈ 7 min</b> (+ 3 de folga)"]],
  [2 * cm, 10.5 * cm, 4.5 * cm])

SLIDE("Slide 25 · Abertura (≈ 1 min 30)",
      "a frase do tópico: inflação perto de 20% ao mês, plano lançado em 31/01/1991, novo congelamento e reforma "
      "financeira contra a indexação.",
      "“O colega acabou de mostrar que o Collor I errou na concepção: bloqueou o estoque de moeda, mas deixou "
      "funcionando o mecanismo que criava moeda nova. O resultado apareceu rápido. No começo de 1991, a inflação "
      "já estava perto de 20% ao mês, o dobro do que tinha ficado logo depois do Collor I, e o governo tinha cada "
      "vez mais dificuldade para vender os seus títulos.<br/><br/>"
      "Foi nesse cenário que, em 31 de janeiro de 1991, ainda com a equipe da ministra Zélia Cardoso de Mello, "
      "o governo lançou o Plano Collor II.<br/><br/>"
      "O que muda é o diagnóstico. No Collor I, o vilão era a liquidez da moeda indexada, por isso o governo "
      "bloqueou o dinheiro. Agora, o vilão passa a ser a própria indexação: o plano queria acabar com todo tipo "
      "de indexação da economia. Por quê? Porque, numa economia indexada, preços, salários e contratos são "
      "reajustados pela inflação passada. Então a inflação de hoje vira a inflação de amanhã, mesmo sem nenhum "
      "motivo novo. É a chamada inflação inercial. Para quebrar essa inércia, ele teve duas frentes: um novo congelamento de preços e salários e "
      "uma reforma financeira, que é o que eu mostro agora.”",
      "Collor I errou (estoque × fluxo) → inflação ≈ 20% a.m. · governo não vendia títulos · 31/01/1991, equipe "
      "da Zélia · <b>vilão agora = indexação</b> · duas frentes: congelamento + reforma financeira.")

SLIDE("Slide 26 · Do overnight à TR (≈ 3 min)",
      "três caixas: Extintos (overnight, fundos de curto prazo e BTN), FAF (43% em títulos federais e estaduais, "
      "13% em TDE, o resto livre) e TR (média das taxas de mercado). Embaixo: mercado cativo, títulos estaduais e "
      "novo congelamento.",
      "“A reforma financeira teve quatro passos.<br/><br/>"
      "<b>Primeiro</b>, acabou o BTN, o Bônus do Tesouro Nacional, que era o indexador usado para corrigir os "
      "impostos.<br/><br/>"
      "<b>Segundo</b>, acabaram o overnight e os fundos de curto prazo. Ou seja, acabava a “moeda indexada” que o "
      "Integrante 2 explicou: aquele dinheiro aplicado de um dia para o outro, protegido da inflação.<br/><br/>"
      "<b>Terceiro</b>, no lugar desses fundos, o governo criou o FAF, o Fundo de Aplicações Financeiras. A "
      "diferença é que a carteira dele era definida pelo governo: 43% tinham de estar em títulos públicos federais "
      "e estaduais garantidos pelo Banco Central, 13% em Títulos de Desenvolvimento Econômico, e o resto era livre. "
      "Na prática, isso criou um “mercado cativo”: o governo, que estava com dificuldade de vender a sua dívida, "
      "passou a ter compradores garantidos, porque quem aplicava no FAF estava, na verdade, financiando o governo. E os títulos estaduais entraram por pressão dos governadores, que "
      "queriam renegociar as dívidas dos estados.<br/><br/>"
      "<b>Quarto</b>, e essa é a grande novidade, o FAF passou a render a TR, a Taxa Referencial, calculada pela "
      "média das taxas do mercado, como os juros dos títulos e dos CDBs.<br/><br/>"
      "Por que a TR era diferente? A correção monetária antiga olhava para trás: repetia a inflação passada. "
      "Se a inflação do mês anterior foi 20%, o contrato subia 20%, mesmo que todo mundo esperasse uma inflação "
      "menor. É isso que perpetua a inflação, a chamada memória inflacionária. A TR olhava para a frente: como "
      "vinha dos juros de mercado, já embutia a inflação que o mercado esperava. Se as pessoas acreditassem que a "
      "inflação ia cair, a TR cairia junto. Era uma tentativa de apagar essa memória.<br/><br/>"
      "Além disso, como eu disse, houve um novo congelamento de preços e salários.”",
      "4 passos: <b>BTN</b> (corrigia impostos) · <b>overnight</b> e fundos curtos (fim da moeda indexada) · "
      "<b>FAF</b> 43% títulos + 13% TDE → mercado cativo; estaduais = governadores · <b>TR</b> = média dos juros "
      "→ olha para a frente (forward looking) × correção olha para trás (backward looking) · + congelamento.")

SLIDE("Slide 27 · Neogradualismo e Congresso (≈ 2 min)",
      "à esquerda, a ideia de Gustavo Franco; à direita, o que aconteceu na prática (controle de caixa, resistência "
      "do Congresso, questões para acerto posterior, política salarial não aprovada).",
      "“O Gustavo Franco chamou a estratégia do Collor II de neogradualismo. A ideia era um círculo virtuoso: o "
      "governo corta gastos; as pessoas veem o esforço fiscal e passam a esperar uma inflação menor; a inflação cai "
      "um pouco e o governo ganha credibilidade e espaço político; com esse espaço, ele corta mais, e o ciclo se "
      "repete, até a inflação cair devagar. Repare que é o oposto do Collor I: em vez de um choque de uma vez só, "
      "a aposta era ganhar a confiança das pessoas aos poucos, porque, se elas esperam inflação menor, já "
      "reajustam menos os preços.<br/><br/>"
      "Na prática, a austeridade veio pelo controle de caixa do Ministério da Economia: bloqueio do orçamento dos "
      "ministérios, dos investimentos e dos gastos das estatais. O plano também queria acelerar a modernização da "
      "indústria, para aumentar a oferta a custos menores.<br/><br/>"
      "O problema foi político. A Ordem do Progresso destaca que o Congresso resistiu fortemente: o governo teve de "
      "deixar questões fundamentais “para acerto posterior” e nem conseguiu aprovar a sua política salarial. Por "
      "isso, o efeito do congelamento foi especialmente curto. E o Giambiagi resume o ponto central: a estratégia "
      "dependia de credibilidade, e os escândalos políticos acabaram com ela.”",
      "Gustavo Franco · <b>círculo virtuoso</b>: corta → expectativa cai → inflação cai → credibilidade → corta mais · "
      "controle de caixa (ministérios, investimentos, estatais) · modernização da indústria · Congresso resistiu · "
      "“acerto posterior” · política salarial não aprovada · <b>sem credibilidade, não funciona</b>.")

AH("Ponte para o Integrante 9 (≈ 30 s)")
CALL("“Então o Collor II dependia de duas coisas que o governo não tinha: credibilidade e apoio no Congresso. "
     "O Integrante 9 vai mostrar como esse congelamento se desfez em poucos meses e o que veio depois.”",
     fundo="#F4F8EC", borda="#A9C77A")
P("Não entre na saída da Zélia (maio de 1991), no “Plano Nada” nem no impeachment: isso é do Integrante 9.")

AH("Perguntas que podem cair")
UL(["<b>Qual a diferença entre a TR e a correção monetária?</b> A correção repetia a inflação passada e "
    "perpetuava a inércia. A TR vinha dos juros de mercado e embutia a inflação esperada. Se a expectativa "
    "caísse, a indexação cairia junto.",
    "<b>O que diferencia o Collor II do Collor I?</b> O Collor I atacou o estoque de moeda com o confisco. O "
    "Collor II atacou a indexação: acabou com o overnight e o BTN, criou o FAF e a TR, além de um novo "
    "congelamento.",
    "<b>Se o plano queria acabar com a indexação, a TR não era também um indexador?</b> Era, mas de outro tipo. A "
    "ideia não era ficar sem referência, e sim trocar a inflação passada pela esperada, para quebrar a memória "
    "inflacionária.",
    "<b>Para que serviu o FAF?</b> Para substituir o overnight e garantir compradores para a dívida pública (o "
    "mercado cativo), num momento em que o governo tinha dificuldade de vender títulos.",
    "<b>Por que o Collor II fracassou?</b> O neogradualismo dependia de credibilidade e de apoio político. O "
    "Congresso resistiu, a política salarial não passou, o congelamento durou pouco e os escândalos destruíram a "
    "credibilidade.",
    "<b>O plano foi lançado em 31/01 ou em 1º/02/1991?</b> As fontes variam: o Giambiagi cita 1º de fevereiro. O "
    "grupo usa 31 de janeiro."])

AH("Glossário do seu tópico")
T([["Termo", "Em uma frase"],
   ["BTN", "Bônus do Tesouro Nacional, indexador usado para corrigir impostos. Extinto no Collor II."],
   ["Overnight", "Aplicação de um dia para o outro em títulos públicos, com liquidez diária e juros acima da inflação."],
   ["FAF", "Fundo de Aplicações Financeiras, no lugar do overnight, com carteira regulada pelo governo."],
   ["TDE", "Títulos de Desenvolvimento Econômico: 13% da carteira do FAF."],
   ["Mercado cativo", "Compradores garantidos para a dívida pública, por obrigação de carteira."],
   ["TR", "Taxa Referencial, média dos juros de mercado; embute a inflação esperada."],
   ["Backward × forward looking", "Olhar para a inflação passada × olhar para a inflação esperada."],
   ["Neogradualismo", "Nome de Gustavo Franco para a estratégia: cortes graduais que geram credibilidade."]],
  [4.3 * cm, 12.7 * cm], s=quad)
P("Onde conferir: Giambiagi pp. 141–142 e nota 13 · A Ordem do Progresso p. 317 · Vasconcellos p. 458.", cap)


def rodape(c, d):
    c.setFont("DV", 8); c.setFillGray(0.5)
    c.drawString(2 * cm, 1.0 * cm, "Roteiro · Seminário Planos Collor · Tópico 8")
    c.drawRightString(A4[0] - 2 * cm, 1.0 * cm, str(d.page))


SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
                  title="Roteiro do tópico 8: Plano Collor II").build(story, onFirstPage=rodape, onLaterPages=rodape)
print(SAIDA)
