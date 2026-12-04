#!/usr/bin/env python3
"""Correção do diagnóstico da CFG (Simulado 01 da Rafael Toro, feito sem estudar em 04/12/2026).
Página 1: relatório (geral, por módulo, cálculo × teoria, gráficos). Depois: questão por questão.
Uso (na raiz do repositório): python3 ferramentas/estudos/correcao_diagnostico_cfg.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "correcao"))
import base  # noqa: F401
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Flowable, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth

SAIDA = "public/arquivos/Correcao_Diagnostico_CFG.pdf"
NAVY = colors.HexColor("#14213D"); TXT2 = colors.HexColor("#5B6475"); FUNDO = colors.HexColor("#F3F5F9")
TRILHO = colors.HexColor("#E3E7EE"); VERDE = colors.HexColor("#2C7A4B"); VERM = colors.HexColor("#C0392B")
CINZA = colors.HexColor("#A0A8B8"); AZUL = colors.HexColor("#2F5FA8"); AMBAR = colors.HexColor("#B07A12")

GAB = "C D C A A B C D C B A B A A B D C B D A C C C A A A B B B A D D A B A B A A C A D A A C D A B D C C D D B A B B D D D C".split()
SUA = {1: "A", 2: "A", 3: "C", 4: "D", 5: "A", 8: "D", 9: "C", 10: "B", 11: "A", 12: "A", 13: "D", 14: "A", 15: "D", 16: "C",
       17: "C", 20: "D", 21: "C", 23: "D", 25: "B", 26: "A", 28: "B", 29: "A", 30: "B", 31: "A", 32: "B", 33: "A", 34: "C",
       35: "B", 36: "B", 37: "A", 38: "D", 40: "A", 41: "D", 43: "B", 44: "D", 45: "D", 46: "C", 47: "A", 48: "B", 49: "B",
       50: "C", 52: "A", 53: "A", 57: "C", 60: "A"}
DUVIDA = {9, 12, 52, 53}  # alternativa circulada em vez de preenchida
CALC = {1, 2, 3, 4, 6, 7, 12, 13, 14, 17, 18, 19, 24, 26, 27, 28, 30, 33, 58, 59}
MOD = {}
for m, qs in {"01": [2, 3, 4, 5, 6, 8], "02": [9, 10, 11], "03": [12, 13, 15], "04": [14, 17, 20],
              "05": [1, 7, 16, 18, 19, 21, 22, 23, 24, 25], "06": [26, 27, 28, 29], "07": [30, 31, 32],
              "08": [33, 34, 36, 59], "09": [35, 37, 38, 39, 40, 41, 42, 43, 44, 45], "10": [46, 47, 48],
              "11": [49, 50, 51, 52, 53, 54], "12": [55, 56, 57, 58, 60]}.items():
    for q in qs: MOD[q] = m
NOME = {"01": "Métodos Quantitativos", "02": "Economia", "03": "Relatórios Financeiros", "04": "Finanças Corporativas",
        "05": "Mercados e Instrumentos", "06": "Teoria de Carteiras", "07": "Finanças Comportamentais",
        "08": "Política de Investimento", "09": "Alocação de Ativos", "10": "Novas Tecnologias", "11": "Ética e Autorregulação",
        "12": "Legislação e Regulação"}
AULA = {"01": "A04–A07", "02": "A01–A03", "03": "A26–A27", "04": "A28–A29", "05": "A08–A20", "06": "A21–A25",
        "07": "A30", "08": "A31–A32", "09": "A33–A34", "10": "A35", "11": "A41–A43 e A34", "12": "A36–A40"}

EXP = {
 1: "CDI conta em dias úteis/252 (270/252, não 3/4 de ano), a taxa é 110% do CDI mais o spread, e o resgate líquido "
    "desconta o IR da tabela regressiva pelos dias corridos (390 dias → 17,5% sobre o ganho). Você usou 3/4 de ano e esqueceu o IR.",
 2: "50% ao ano capitalizada por trimestre = 50%/4 = 12,5% ao trimestre (taxa proporcional). A efetiva anual é "
    "1,125⁴ − 1 = 60,2%. Você tratou os 50% como efetiva e fez o caminho inverso.",
 4: "0,6% está (0,6 − 0,5)/0,02 = 5 desvios-padrão acima da média. Na normal, isso tem probabilidade praticamente zero.",
 6: "Cov = ρ × σA × σB = −0,65 × 0,05 × 0,08 = −0,0026. O beta da tabela é distrator.",
 7: "Taxa a termo: (1,1284)^(708/252) = (1,1123)^(204/252) × (1 + f)^(504/252) → f ≈ 13,5% a.a. Não se subtraem as taxas: "
    "compõem-se os fatores, sempre com dias úteis/252.",
 12: "Operacional: venda de mercadoria 80 − compra 40 = +40 (a baixa de estoque é contábil, não é caixa). Investimento: venda de "
     "móveis 220 − compra 40 = +180. Os dois são entradas (positivos).",
 13: "No método indireto: +50 (imposto diferido não sai do caixa) − 30 (pagou salários) − 40 (comprou estoque) + 20 (recebeu "
     "clientes) = 0.",
 15: "Caixa vira estoque: o ativo circulante total não muda, então a corrente fica igual. A seca = (AC − estoques)/PC cai porque "
     "o numerador diminui.",
 16: "A B3 aceita como margem dinheiro, títulos públicos federais e ações admitidas à negociação: I, II e III.",
 18: "Payoff da call = 25 − 21 = 4; lucro = 4 − 1,10 de prêmio = 2,90 por opção.",
 19: "A 71, só a call de 68 vale: (71 − 68) × 100 = 300. Prêmios: −600 + 400 − 100 = −300. Resultado: 0.",
 20: "Bonificação distribui ações novas sem sair dinheiro (preserva o caixa). Não muda a riqueza do acionista nem o endividamento: "
     "só passa reservas para o capital social.",
 22: "Novo Mercado: conselho com no mínimo 3 membros, sendo pelo menos 2 ou 20% (o que for maior) independentes, mandato unificado "
     "de até 2 anos.",
 23: "Só a III. I: na marcação a mercado o resgate antecipado paga o valor de mercado, não a taxa da emissão. II: queda de juros "
     "valoriza a cota. III: taxa de mercado acima da emissão derruba o preço e pode dar rentabilidade negativa.",
 24: "(25 − 21 − 1,10) × 5.000 = 2,90 × 5.000 = R$ 14.500.",
 25: "PJ que investe em CRA é tributada pela tabela regressiva (PF é isenta). O CRA é emitido por securitizadora, não por banco; a "
     "LCA é que é de instituição financeira; a CPR não tem prazo máximo de 12 meses.",
 27: "14 = 5 + β(10 − 5) → β = 1,8. Novo: 5 + 1,8 × (12 − 5) = 17,6%.",
 29: "A diversificação reduz o risco não sistemático (específico). O sistemático, de mercado, fica. Você inverteu.",
 30: "Aversão a perdas: A compara com R$ 50 e vê ganho, então tende a vender (realizar o lucro). B compara com R$ 100 e vê "
     "perda, então não vende. Você inverteu os dois.",
 31: "O ponto central das finanças comportamentais é a aversão a perdas: perder dói mais do que ganhar o mesmo valor. Elas dizem "
     "o contrário da “a”: o investidor separa a carteira em contas mentais.",
 32: "Viés do arrependimento: o investidor evita realizar o prejuízo para não admitir o erro. Por isso, não vende.",
 34: "O IPS define a exposição ao risco sistemático (de mercado), que é o que se remunera. O não sistemático é diversificável e "
     "não entra como critério.",
 35: "Ativos estrangeiros têm correlação imperfeita com os nacionais: a dispersão (risco) diminui. Não há garantia de retorno maior.",
 38: "A base de longo prazo é a alocação estratégica. As compras pontuais por dividend yield, sem mudar o benchmark, são táticas: "
     "estratégica e tática juntas.",
 39: "II e III. A I é falsa: o estilo value conversa com as finanças comportamentais (o mercado exagera e a ação fica barata).",
 42: "A tendência do Guia ASG II é garantir que o que o fundo promete bate com o que ele faz (consistência). Ele não prescreve "
     "metodologias, nem usa percentual isolado ou só o filtro negativo.",
 43: "I e II. A III descreve best-in-class (escolher os melhores do setor). Integração ASG é incluir os fatores ASG na análise de "
     "todos os ativos.",
 44: "Usar a participação acionária para influenciar a empresa é engajamento (stewardship). Integração é colocar ASG na análise.",
 46: "Exceção: “melhoria na regulação e na supervisão” não é vantagem do Open Banking. Competição, inclusão e transparência são.",
 47: "Comparadores de taxas e serviços de gestão financeira são inovações. O acesso aos dados depende da autorização do cliente, "
     "não do Banco Central; ninguém fiscaliza fintechs por API; previdência é Open Insurance.",
 48: "Pede a incorreta. A blockchain é transparente: dá para ver o que cada participante registrou. “Fácil auditoria” (sua "
     "resposta) é verdadeira.",
 49: "Greenwashing é divulgar informação falsa, omissa ou exagerada sobre o perfil ASG, mesmo sem intenção. A “b” descreve o "
     "filtro negativo.",
 51: "As três estão corretas: o Código Amec de Stewardship complementa o dever fiduciário, define princípios para o investidor "
     "e foi lançado pela Amec com apoio da CFA Society Brazil.",
 52: "Pelo gabarito, as três estão corretas: classificar terceiros por risco, reavaliar quando houver fato novo e descrever a "
     "supervisão de cada nível com periodicidade máxima. Vale decorar esse prazo na Aula A43.",
 53: "O Código de Administração e Gestão não se aplica a clubes de investimento nem a gestores pessoa física. FIP está coberto.",
 54: "Conflito de interesse: informar o gestor e seguir a política de investimentos pessoais da empresa, que pode exigir a venda.",
 55: "Spoofing: ordens de compra e venda que não se pretende executar, para criar oferta e demanda artificiais.",
 56: "A Resolução CVM 160 permite sondar o interesse de investidores profissionais de forma sigilosa antes do protocolo do "
     "pedido de registro.",
 57: "A Resolução CVM 50 (PLD-FT) vale para administradores de carteira, custodiantes e auditores independentes: I, II e III.",
 58: "Day trade em ações: 20% sobre o ganho (com 1% retido na fonte, o “dedo-duro”).",
 59: "Precisa de 250 mil por ano sobre 5,5 milhões (6 − 0,5 da casa) = 4,55% real; com inflação: 1,0455 × 1,04 − 1 = 8,73% "
     "líquido; antes do IR de 20%: 8,73/0,8 = 10,91%.",
 60: "A isenção de R$ 20 mil por mês olha o total de vendas no mês, não o ganho.",
}

res = {}
for q in range(1, 61):
    g = GAB[q - 1]; s = SUA.get(q)
    res[q] = "branco" if s is None else ("certo" if s == g else "errado")
cert = sum(r == "certo" for r in res.values()); bran = sum(r == "branco" for r in res.values())
erro = 60 - cert - bran; resp = 60 - bran
chute_ok = sum(1 for q in DUVIDA if res[q] == "certo"); firme = cert - chute_ok
esper = bran * 0.25  # esperança de acerto chutando os brancos (1 em 4 alternativas)
total_esp = cert + esper
fmt = lambda v: f"{v:.2f}".replace(".", ",").rstrip("0").rstrip(",")

h1 = ParagraphStyle("h1", fontName="DVB", fontSize=17, leading=21, textColor=NAVY)
h2 = ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=15, textColor=NAVY, spaceBefore=8, spaceAfter=4)
sm = ParagraphStyle("sm", fontName="DV", fontSize=8.4, leading=11.3, textColor=TXT2)
tx = ParagraphStyle("tx", fontName="DV", fontSize=9.2, leading=12.8)
tc = ParagraphStyle("tc", fontName="DV", fontSize=8.3, leading=10.8)
tch = ParagraphStyle("tch", parent=tc, fontName="DVB", textColor=colors.white)


class Cards(Flowable):
    def __init__(self, itens, h=2.15 * cm): super().__init__(); self.itens, self.h = itens, h
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv; n = len(self.itens); gap = 0.25 * cm; cw = (self.w - gap * (n - 1)) / n
        for i, (rot, val, nota, cor) in enumerate(self.itens):
            x = i * (cw + gap)
            c.setFillColor(FUNDO); c.setStrokeColor(TRILHO); c.roundRect(x, 0, cw, self.h, 6, fill=1, stroke=1)
            c.setFillColor(TXT2); c.setFont("DV", 7.6); c.drawString(x + 8, self.h - 13, rot)
            c.setFillColor(cor); c.setFont("DVB", 18); c.drawString(x + 8, self.h - 36, val)
            c.setFillColor(TXT2); c.setFont("DV", 7); c.drawString(x + 8, 7, nota)


class Pilha(Flowable):
    """Barra empilhada certo / errado / branco do total."""
    def __init__(self): super().__init__(); self.h = 1.1 * cm
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv; y = 0.45 * cm; hb = 0.42 * cm; x = 0
        for v, cor, rot in [(firme, VERDE, "firmes"), (chute_ok, AMBAR, "chute"), (esper, colors.HexColor("#7FB79A"), "esperança"),
                            (erro, VERM, "erradas"), (bran - esper, CINZA, "brancos perdidos")]:
            w = self.w * v / 60
            c.setFillColor(cor); c.rect(x, y, w, hb, fill=1, stroke=0)
            c.setFillColor(colors.white); c.setFont("DVB", 7.6)
            txt = f"{fmt(v)} {rot}"
            if w > stringWidth(txt, "DVB", 7.6) + 0.2 * cm: c.drawCentredString(x + w / 2, y + 0.13 * cm, txt)
            x += w
        # marca da aprovação (42)
        xm = self.w * 42 / 60
        c.setStrokeColor(NAVY); c.setLineWidth(1.2); c.setDash(2, 2); c.line(xm, 0.1 * cm, xm, y + hb + 0.15 * cm); c.setDash()
        c.setFillColor(NAVY); c.setFont("DV", 7); c.drawCentredString(xm, 0, "aprovação: 42")


class BarrasModulo(Flowable):
    def __init__(self, linhas): super().__init__(); self.linhas = linhas; self.lh = 0.56 * cm; self.h = len(linhas) * self.lh + 0.55 * cm
    def wrap(self, aw, ah_): self.w = aw; return aw, self.h
    def draw(self):
        c = self.canv; xl = 5.0 * cm; xr = self.w - 3.3 * cm; bw = xr - xl
        # grade de 0, 50, 70 e 100%
        for p_ in (0, 50, 70, 100):
            x = xl + bw * p_ / 100
            c.setStrokeColor(NAVY if p_ == 70 else TRILHO); c.setLineWidth(0.8 if p_ == 70 else 0.5)
            if p_ == 70: c.setDash(2, 2)
            c.line(x, 0.35 * cm, x, self.h); c.setDash()
            c.setFillColor(TXT2); c.setFont("DV", 6.8); c.drawCentredString(x, 0.05 * cm, f"{p_}%")
        for i, (rot, ac, tot, br) in enumerate(self.linhas):
            br = br or 0
            y = self.h - (i + 1) * self.lh
            c.setFillColor(NAVY); c.setFont("DV", 8); c.drawRightString(xl - 0.2 * cm, y + 0.16 * cm, rot)
            c.setFillColor(FUNDO); c.rect(xl, y + 0.08 * cm, bw, 0.34 * cm, fill=1, stroke=0)
            p_ = ac / tot; pe = (ac + br * 0.25) / tot
            cor = VERDE if p_ >= 0.7 else (AMBAR if p_ >= 0.4 else VERM)
            c.setFillColor(colors.HexColor("#C9D1DE")); c.rect(xl, y + 0.08 * cm, bw * pe, 0.34 * cm, fill=1, stroke=0)
            c.setFillColor(cor); c.rect(xl, y + 0.08 * cm, max(bw * p_, 0.06 * cm), 0.34 * cm, fill=1, stroke=0)
            c.setFillColor(NAVY); c.setFont("DVB", 7.8)
            txt = f"{ac}/{tot} · {p_:.0%}" + (f"  (esp. {pe:.0%})" if br else "")
            c.drawString(xr + 0.15 * cm, y + 0.16 * cm, txt)


def tabela(rows, widths, fs=None):
    out = []
    for i, r in enumerate(rows):
        out.append([x if isinstance(x, Flowable) else Paragraph(str(x), tch if i == 0 else tc) for x in r])
    t = Table(out, colWidths=widths, repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), NAVY), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
          ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("LINEBELOW", (0, 0), (-1, -1), 0.4, TRILHO)]
    t.setStyle(TableStyle(st)); return t


story = []
story.append(Paragraph("Correção · Diagnóstico da CFG", h1))
story.append(Paragraph("Simulado 01 da Rafael Toro, feito sem estudar · 04/12/2026 · início às 8h45, pausa das 10h08 às 10h40 · "
                       "corrigido pelo gabarito do curso", sm))
story.append(Spacer(1, 0.25 * cm))
story.append(Cards([("Acertos firmes", f"{firme}", "respondeu sabendo", VERDE),
                    ("Acertos no chute", f"{chute_ok} de {len(DUVIDA)}", "alternativas circuladas", AMBAR),
                    ("Brancos (esperança)", f"+{fmt(esper)}", f"{bran} brancos × 1/4", CINZA),
                    ("Nota esperada", f"{fmt(total_esp)}/60", f"{total_esp / 60:.0%} · faltam {fmt(42 - total_esp)} p/ 42", NAVY)]))
story.append(Spacer(1, 0.15 * cm))
story.append(Paragraph(f"<b>Nota real pelo gabarito: {cert}/60 ({cert / 60:.0%})</b> = {firme} firmes + {chute_ok} no chute. "
                       f"<b>Nota esperada: {fmt(total_esp)}/60 ({total_esp / 60:.0%})</b>, somando o que você acertaria, em média, "
                       f"se chutasse as {bran} em branco (cada chute vale 1/4 de acerto, porque há 4 alternativas). Na prova "
                       "real não há desconto por erro: <b>nunca deixe em branco</b>.", tx))
story.append(Spacer(1, 0.25 * cm))
story.append(Paragraph("Geral", h2)); story.append(Pilha())
story.append(Paragraph(f"<font color='#2C7A4B'>■</font> firmes {firme} · <font color='#B07A12'>■</font> chute {chute_ok} · "
                       f"<font color='#7FB79A'>■</font> esperança dos brancos {fmt(esper)} · <font color='#C0392B'>■</font> "
                       f"erradas {erro} · <font color='#A0A8B8'>■</font> brancos que não renderiam {fmt(bran - esper)}", sm))

linhas = []
for m in ["05", "09", "01", "06", "11", "12", "02", "03", "04", "07", "08", "10"]:
    qs = [q for q in MOD if MOD[q] == m]; ac = sum(res[q] == "certo" for q in qs)
    linhas.append((f"{m} · {NOME[m]}", ac, len(qs), sum(res[q] == "branco" for q in qs)))
story.append(Paragraph("Por módulo (ordem de peso na prova)", h2)); story.append(BarrasModulo(linhas))
story.append(Paragraph("Barra colorida = acertos reais (verde ≥ 70%, âmbar 40%–69%, vermelho &lt; 40%). Cinza-claro = o que "
                       "a esperança dos brancos somaria. Linha tracejada = 70%, o mínimo para passar.", sm))

cq = [q for q in CALC]; tq = [q for q in range(1, 61) if q not in CALC]
cc = sum(res[q] == "certo" for q in cq); tt = sum(res[q] == "certo" for q in tq)
cb = sum(res[q] == "branco" for q in cq); tb = sum(res[q] == "branco" for q in tq)
story.append(Paragraph("Cálculo × teoria", h2))
story.append(BarrasModulo([("Cálculo (20 questões)", cc, 20, cb), ("Teoria (40 questões)", tt, 40, tb)]))
story.append(Paragraph(f"Em branco: {cb} de cálculo e {tb} de teoria. Chutes (alternativa só circulada): 9, 12, 52 e 53; "
                       "só a 9 acertou.", sm))

story.append(Paragraph("Leitura do resultado", h2))
for b in ["<b>Ponto de partida normal:</b> 30% sem estudar nada (36% com a esperança dos brancos). A meta é 70%; o plano tem 9 semanas para isso.",
          "<b>Forte:</b> Economia (3/3) e metade de Quant. Confirma que esses módulos podem ter pouca aula e muita questão.",
          "<b>Onde estão os pontos:</b> Mercados (1/10) e Alocação (4/10) valem 18 questões; Ética e Legislação (1/11) valem "
          "mais 12. É exatamente o foco máximo do plano.",
          "<b>Zerados:</b> Relatórios, Comportamentais, Novas Tecnologias e Legislação. Os três primeiros são curtos: uma aula "
          "cada já deve virar 2 ou 3 acertos.",
          "<b>Padrão de erro:</b> muitas inversões (diversificação, aversão a perdas, sinais do fluxo de caixa) e contas com "
          "a convenção errada (dias úteis/252, taxa proporcional × efetiva). São erros que caem rápido com as aulas."]:
    story.append(Paragraph("•&nbsp;&nbsp;" + b, ParagraphStyle("b", parent=tx, leftIndent=12, firstLineIndent=-9, spaceAfter=2)))

# ------------------------------------------------ questão por questão
story.append(PageBreak())
story.append(Paragraph("Questão por questão", h1))
story.append(Paragraph("✓ certa · <font color='#B07A12'>✓</font> certa no chute · ✗ errada · — em branco. A explicação aparece nas erradas e em branco; a aula indicada é onde o "
                       "assunto entra no plano.", sm))
story.append(Spacer(1, 0.2 * cm))
for m in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"]:
    qs = sorted(q for q in MOD if MOD[q] == m); ac = sum(res[q] == "certo" for q in qs)
    rows = [["Nº", "Sua", "Gab", "", "O que estudar"]]
    for q in qs:
        r = res[q]; s = SUA.get(q, "—")
        marca = {"certo": "<font color='#2C7A4B'><b>✓</b></font>", "errado": "<font color='#C0392B'><b>✗</b></font>",
                 "branco": "<font color='#5B6475'><b>—</b></font>"}[r]
        s_txt = s + (" (?)" if q in DUVIDA else "")
        if r == "certo" and q in DUVIDA: marca = "<font color='#B07A12'><b>✓</b></font>"
        rows.append([f"<b>{q:02d}</b>" + (" ·c" if q in CALC else ""), s_txt, GAB[q - 1], marca,
                     EXP.get(q, "Certa.") if r != "certo" else ("Certa, mas no chute: vale revisar." if q in DUVIDA else "Certa.")])
    bloco = [Paragraph(f"{m} · {NOME[m]} — {ac}/{len(qs)} · aulas {AULA[m]}", h2),
             tabela(rows, [1.25 * cm, 1.3 * cm, 1.25 * cm, 0.6 * cm, 13.1 * cm])]
    story.append(KeepTogether(bloco))
story.append(Spacer(1, 0.2 * cm))
story.append(Paragraph("·c = questão de cálculo. (?) = chute (alternativa só circulada). Em branco = vale 1/4 de acerto na nota esperada.", sm))


def rodape(c, d):
    c.setFont("DV", 7.5); c.setFillColor(TXT2)
    c.drawString(1.7 * cm, 0.9 * cm, "Correção · Diagnóstico da CFG (Simulado 01 Rafael Toro) · 04/12/2026")
    c.drawRightString(A4[0] - 1.7 * cm, 0.9 * cm, str(d.page))


SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=1.7 * cm, rightMargin=1.7 * cm, topMargin=1.3 * cm, bottomMargin=1.5 * cm,
                  title="Correção do diagnóstico da CFG").build(story, onFirstPage=rodape, onLaterPages=rodape)
print(SAIDA, cert, erro, bran, cc, tt)
