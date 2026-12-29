import { useMemo, useState } from 'react'
import { useDados } from '../lib/dados.jsx'
import { addDias, dataCurta, deIso, hoje, isoDia, MESES, pad, reais } from '../lib/util.js'
import { chaveCiclo, ciclo, diasSalario, dentro, mesCalendario } from '../lib/ciclo.js'

// Metas → Dinheiro (pedidos do Eduardo em 07/12/2026):
// patrimônio dividido em carteira e reserva de emergência (caixinha), aportes mês a mês,
// evolução do patrimônio e receitas × despesas do ano. O AP fica sempre de fora.
// Os meses são financeiros: do 5º dia útil (salário) até a véspera do seguinte (src/lib/ciclo.js).
// Tocar numa barra mostra o valor e o que está dentro dela.

const META_RESERVA = 6 // meses de gastos
// Aportes e evolução só contam a partir deste mês: antes disso o extrato mistura AP e trocas (pedido de 07/12)
const APORTES_DESDE = '2026-11'
// perfil financeiro (conta da mãe, mês do calendário): conta desde o primeiro mês com dados
const desdeAportes = () => (mesCalendario() ? '0000-00' : APORTES_DESDE)
const chave = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}`
const nomeDe = (k) => MESES[Number(k.slice(5, 7)) - 1]
const mesCurto = (k) => nomeDe(k).slice(0, 3)
const Mes = (k) => `${nomeDe(k)[0].toUpperCase()}${nomeDe(k).slice(1)}`
const pctDe = (a, b) => (b > 0 ? Math.round((100 * a) / b) : 0)
const periodo = (c) => `${dataCurta(deIso(c.inicio)).slice(4)} a ${dataCurta(deIso(c.fim)).slice(4)}`
// valores curtos para os gráficos: "1,2 mil"
const curto = (v) => (Math.abs(v) >= 1000 ? `${(v / 1000).toLocaleString('pt-BR', { maximumFractionDigits: 1 })} mil` : Math.round(v).toLocaleString('pt-BR'))

// Caixinha = CDB/RDB do Nubank (é a reserva); o resto é a carteira
const ehCaixinha = (i) => /nubank/i.test(i.instituicao || '') && i.tipo === 'FIXED_INCOME' && i.subtipo !== 'TREASURY'
const ehTesouro = (i) => i.subtipo === 'TREASURY' || /tesouro/i.test(i.nome || '')

// Movimentos de investimento no extrato (vêm como transferência, sem sinal: o texto diz o sentido)
function movimento(l) {
  const t = `${l.texto_banco || ''} ${l.descricao || ''}`
  if (/aplica[cç][aã]o rdb/i.test(t)) return { classe: 'reserva', v: +l.valor, rdb: 'aplica', nome: 'Aplicação na caixinha' }
  if (/resgate rdb/i.test(t)) return { classe: 'reserva', v: -l.valor, rdb: 'resgate', nome: 'Resgate da caixinha' }
  if (/compra de tesouro/i.test(t)) return { classe: 'carteira', v: +l.valor, nome: t.replace(/^.*?compra de tesouro direto:?\s*/i, 'Tesouro ').trim() }
  if (/(venda|resgate) de tesouro/i.test(t)) return { classe: 'carteira', v: -l.valor, nome: 'Venda de Tesouro' }
  if (/LIQ BOLSA.*VISTA BRUTO/i.test(t)) {
    const venda = /\bV(ENDA)?\b/.test(t.replace(/VISTA/g, ''))
    return { classe: 'carteira', v: venda ? -l.valor : +l.valor, nome: venda ? 'Venda de ações' : 'Compra de ações' }
  }
  return null
}
const centavos = (v) => Math.round(Number(v) * 100)

export default function MetasDinheiro() {
  const { d } = useDados()
  const [ano, setAno] = useState(() => hoje().getFullYear())
  const r = useMemo(() => calcular(d, ano), [d, ano])
  const [selAp, setSelAp] = useState(null)
  const [selEvo, setSelEvo] = useState(null)
  const [selAno, setSelAno] = useState(null)
  const tomReserva = r.mesesReserva == null ? 'cinza' : r.mesesReserva >= META_RESERVA ? 'verde' : r.mesesReserva >= 3 ? 'amarelo' : 'laranja'
  const maxPat = Math.max(1, ...r.evolucao.filter((m) => !m.vazio).map((m) => m.carteira + m.reserva))
  const maxAp = Math.max(1, ...r.aportes.filter((m) => !m.vazio).map((m) => Math.max(Math.max(0, m.carteira) + Math.max(0, m.reserva) + m.realoc, -Math.min(0, m.carteira) - Math.min(0, m.reserva))))
  const maxAno = Math.max(1, ...r.anual.meses.map((m) => Math.max(m.receitas, m.despesas)))
  const ap = r.aportes.find((m) => m.k === selAp)
  const evo = r.evolucao.find((m) => m.k === selEvo)
  const mesAno = selAno === 'ano' ? r.anual : r.anual.meses.find((m) => m.k === selAno)
  const alterna = (set, atual, k) => set(atual === k ? null : k)

  return (
    <div className="cfg">
      <section className="cartao cfg-topo">
        <div className="cfg-titulo">
          <div>
            <h2>Patrimônio</h2>
            <span className="suave">Carteira (Tesouro e ações) + reserva de emergência (caixinha){mesCalendario() ? '' : ' · sem o AP'} · {nomeDe(r.kAtual)}: {periodo(r.cicloAtual)}{mesCalendario() ? '' : ' (do 5º dia útil ao seguinte)'}</span>
          </div>
        </div>
        <div className="cfg-kpis">
          <Kpi rotulo="Patrimônio total" valor={reais(r.total)} detalhe={`aplicado ${reais(r.aplicado)} · rendeu ${reais(r.total - r.aplicado)}`}
            divisao={[['carteira', pctDe(r.carteira, r.total)], ['reserva', 100 - pctDe(r.carteira, r.total)]]} />
          <Kpi rotulo="Carteira" valor={reais(r.carteira)} p={pctDe(r.carteira, r.total)}
            detalhe={`${pctDe(r.carteira, r.total)}% · Tesouro ${reais(r.tesouro)} · ações ${reais(r.acoes)}`} />
          <Kpi rotulo="Reserva (caixinha)" valor={reais(r.reserva)} t={tomReserva} p={r.mesesReserva == null ? 0 : (100 * r.mesesReserva) / META_RESERVA}
            detalhe={r.mesesReserva == null ? 'sem média de gastos ainda' : `cobre ${r.mesesReserva.toLocaleString('pt-BR', { maximumFractionDigits: 1 })} meses de gastos · meta ${META_RESERVA}`} />
          <Kpi rotulo={`Aportes em ${nomeDe(r.kAtual)}`} valor={reais(r.aporteMes)} t={r.aporteMes > 0 ? 'verde' : r.aporteMes < 0 ? 'laranja' : undefined}
            p={r.aporteAnterior > 0 ? (100 * Math.max(0, r.aporteMes)) / (r.aporteAnterior * 1.5) : 0} marca={r.aporteAnterior > 0 ? 66.7 : null}
            detalhe={`dinheiro novo · ${nomeDe(r.kAnterior)}: ${reais(r.aporteAnterior)}`} />
        </div>
      </section>

      <div className="grade-2 cfg-baixo">
        <section className="cartao">
          <div className="cab-cartao"><h2>Aportes mês a mês</h2><span className="suave">dinheiro novo investido{mesCalendario() ? '' : ' · sem o AP'}</span></div>
          <Legenda troca />
          <div className="din-ap" style={{ '--n': r.aportes.length }}>
            {r.aportes.map((m) => {
              if (m.vazio) return <div key={m.k} className="din-ap-col vazio" aria-label={`${mesCurto(m.k)}: sem dados`}><span className="barra-valor">—</span><div className="din-ap-cima" /><div className="din-ap-baixo" /><span className="barra-rotulo">{mesCurto(m.k)}</span></div>
              const liq = m.carteira + m.reserva
              const pos = [['troca', m.realoc], ['carteira', Math.max(0, m.carteira)], ['reserva', Math.max(0, m.reserva)]]
              const neg = [['carteira', -Math.min(0, m.carteira)], ['reserva', -Math.min(0, m.reserva)]]
              return (
                <button key={m.k} type="button" className={`din-ap-col ${selAp === m.k ? 'sel' : ''}`} aria-pressed={selAp === m.k} aria-label={`${Mes(m.k)}: ${reais(liq)}. Ver o que está dentro`} onClick={() => alterna(setSelAp, selAp, m.k)}>
                  <span className={`barra-valor ${liq < 0 ? 'txt-laranja' : ''}`}>{liq ? `${liq < 0 ? '−' : ''}${curto(Math.abs(liq))}` : '0'}</span>
                  <div className="din-ap-cima">{pos.map(([c, v]) => v > 0 && <i key={c} className={c} style={{ height: `${(100 * v) / maxAp}%` }} />)}</div>
                  <div className="din-ap-baixo">{neg.map(([c, v]) => v > 0 && <i key={c} className={`${c} neg`} style={{ height: `${(100 * v) / maxAp}%` }} />)}</div>
                  <span className="barra-rotulo">{mesCurto(m.k)}{m.k === r.kAtual ? '*' : ''}</span>
                </button>
              )
            })}
          </div>
          {ap ? <DetalheAporte m={ap} aoFechar={() => setSelAp(null)} /> : (
            <p className="suave">Toque numa barra para ver o que está dentro. {mesCalendario() ? '' : `Conta a partir de ${nomeDe(APORTES_DESDE)}; antes disso fica em branco. `}* mês em andamento.</p>
          )}
        </section>

        <section className="cartao">
          <div className="cab-cartao"><h2>Evolução do patrimônio</h2><span className="suave">fim de cada mês</span></div>
          <Legenda />
          <div className="cfg-sims din-evo" style={{ '--n': r.evolucao.length }}>
            {r.evolucao.map((m) => (m.vazio ? (
              <div key={m.k} className="cfg-sim vazio"><span className="barra-valor">—</span><div className="cfg-sim-trilho" /><span className="barra-rotulo">{mesCurto(m.k)}</span></div>
            ) : (
              <button key={m.k} type="button" className={`cfg-sim din-botao ${selEvo === m.k ? 'sel' : ''}`} aria-pressed={selEvo === m.k} aria-label={`${Mes(m.k)}: ${reais(m.carteira + m.reserva)}. Ver o que está dentro`} onClick={() => alterna(setSelEvo, selEvo, m.k)}>
                <span className="barra-valor">{curto(m.carteira + m.reserva)}</span>
                <div className="cfg-sim-trilho din-pilha">
                  <i className="reserva" style={{ height: `${(100 * m.reserva) / maxPat}%` }} />
                  <i className="carteira" style={{ height: `${(100 * m.carteira) / maxPat}%` }} />
                </div>
                <span className="barra-rotulo">{mesCurto(m.k)}{m.k === r.kAtual ? '*' : ''}</span>
              </button>
            )))}
          </div>
          {evo ? <DetalheEvolucao m={evo} r={r} aoFechar={() => setSelEvo(null)} /> : (
            <p className="suave">Toque numa barra para ver o que está dentro. * hoje. Mês passado: valor de hoje menos os aportes feitos depois (sem o rendimento), por isso é aproximado.</p>
          )}
        </section>
      </div>

      <section className="cartao">
        <div className="cab-cartao">
          <h2>Receitas e despesas</h2>
          <span className="din-ano">
            <button type="button" className="btn-icone btn-mini" onClick={() => { setAno(ano - 1); setSelAno(null) }} aria-label="Ano anterior">‹</button>
            <strong>{ano}</strong>
            <button type="button" className="btn-icone btn-mini" onClick={() => { setAno(ano + 1); setSelAno(null) }} aria-label="Próximo ano" disabled={ano >= hoje().getFullYear()}>›</button>
          </span>
        </div>
        <div className="din-totais">
          <div><span className="suave">Receitas no ano</span><strong className="valor-entrada">{reais(r.anual.receitas)}</strong></div>
          <div><span className="suave">Despesas no ano</span><strong>{reais(r.anual.despesas)}</strong></div>
          <div><span className="suave">Sobrou</span><strong className={r.anual.receitas - r.anual.despesas < 0 ? 'valor-negativo' : 'valor-entrada'}>{reais(r.anual.receitas - r.anual.despesas)}</strong>
            <span className="suave mini">{r.anual.receitas > 0 ? `${pctDe(r.anual.receitas - r.anual.despesas, r.anual.receitas)}% das receitas` : ''}{r.anual.comDados ? ` · ${r.anual.comDados} ${r.anual.comDados === 1 ? 'mês' : 'meses'} com dados` : ''}</span></div>
          <div><span className="suave">Investido</span><strong>{r.anual.inv ? reais(r.anual.inv.carteira + r.anual.inv.reserva) : '—'}</strong>
            <span className="suave mini">{r.anual.inv ? `dinheiro novo desde ${nomeDe(r.anual.inv.desde)}` : 'sem dados neste ano'}</span></div>
        </div>
        <button type="button" className={`din-ano-btn ${selAno === 'ano' ? 'sel' : ''}`} aria-pressed={selAno === 'ano'} onClick={() => alterna(setSelAno, selAno, 'ano')}>
          {selAno === 'ano' ? 'Fechar o resumo do ano' : `Ver ${ano} inteiro como se fosse um mês`}
        </button>
        <div className="cfg-legenda" aria-hidden="true"><span><i className="pt din-receita" />receitas</span><span><i className="pt din-despesa" />despesas</span></div>
        <div className="din-anual">
          {r.anual.meses.map((m) => (m.n === 0 ? (
            <div key={m.k} className="din-anual-col vazio"><div className="din-anual-barras" /><span className="barra-rotulo">{mesCurto(m.k)}</span></div>
          ) : (
            <button key={m.k} type="button" className={`din-anual-col ${selAno === m.k ? 'sel' : ''}`} aria-pressed={selAno === m.k} aria-label={`${Mes(m.k)}: receitas ${reais(m.receitas)}, despesas ${reais(m.despesas)}. Ver o que está dentro`} onClick={() => alterna(setSelAno, selAno, m.k)}>
              <div className="din-anual-barras">
                <i className="receita" style={{ height: `${(100 * m.receitas) / maxAno}%` }} />
                <i className="despesa" style={{ height: `${(100 * m.despesas) / maxAno}%` }} />
              </div>
              <span className={`barra-valor ${m.receitas - m.despesas < 0 ? 'txt-laranja' : 'txt-verde'}`}>{m.receitas - m.despesas < 0 ? '−' : '+'}{curto(Math.abs(m.receitas - m.despesas))}</span>
              <span className="barra-rotulo">{mesCurto(m.k)}{m.k === r.kAtual ? '*' : ''}</span>
            </button>
          )))}
        </div>
        {mesAno ? <DetalheMes m={mesAno} aoFechar={() => setSelAno(null)} /> : (
          <p className="suave">O número embaixo de cada mês é o que sobrou (receitas − despesas). Toque num mês para ver as categorias e quanto foi investido. {mesCalendario() ? 'Sem' : 'Sem o AP e sem'} transferências; reembolsos descontam das despesas. * mês em andamento.</p>
        )}
      </section>
    </div>
  )
}

function Caixa({ titulo, aoFechar, children }) {
  return (
    <div className="din-detalhe" role="region" aria-label={titulo}>
      <div className="din-detalhe-cab"><strong>{titulo}</strong><button type="button" className="btn-icone btn-mini" onClick={aoFechar} aria-label="Fechar detalhes">×</button></div>
      {children}
    </div>
  )
}
const Linha = ({ rotulo, valor, cls, sub }) => (
  <div className="din-linha"><span>{rotulo}{sub && <span className="suave"> · {sub}</span>}</span><b className={cls}>{valor}</b></div>
)

function DetalheAporte({ m, aoFechar }) {
  const liq = m.carteira + m.reserva
  return (
    <Caixa titulo={`${Mes(m.k)} · ${periodo(m.ciclo)} · ${reais(liq)} de dinheiro novo`} aoFechar={aoFechar}>
      <Linha rotulo="Novo na carteira" valor={reais(m.carteira)} />
      <Linha rotulo="Novo na caixinha" valor={reais(m.reserva)} cls={m.reserva < 0 ? 'txt-laranja' : ''} />
      {m.realoc > 0 && <Linha rotulo="Da caixinha para a carteira (troca)" valor={reais(m.realoc)} sub="não conta como aporte" />}
      {m.apAplicado > 0 && <Linha rotulo="Dinheiro do AP (fora)" valor={reais(m.apAplicado)} />}
      {m.itens.length > 0 && (
        <ul className="din-itens">
          {m.itens.map((x, i) => (
            <li key={i} className={x.ap ? 'ap' : ''}>
              <span className="suave">{dataCurta(deIso(x.dia)).slice(4)}</span>
              <span>{x.nome}{x.ap ? <em>AP</em> : x.classe === 'carteira' ? <em className="c">carteira</em> : <em className="r">caixinha</em>}</span>
              <b className={x.v < 0 ? 'txt-laranja' : ''}>{x.v < 0 ? '−' : '+'}{reais(Math.abs(x.v))}</b>
            </li>
          ))}
        </ul>
      )}
      {m.itens.length === 0 && <p className="suave">Nenhuma aplicação ou resgate neste mês.</p>}
    </Caixa>
  )
}

function DetalheEvolucao({ m, r, aoFechar }) {
  const atual = m.k === r.kAtual
  return (
    <Caixa titulo={`${Mes(m.k)} · ${atual ? 'hoje' : `fim do mês (${dataCurta(deIso(m.ciclo.fim)).slice(4)})`} · ${reais(m.carteira + m.reserva)}`} aoFechar={aoFechar}>
      <Linha rotulo="Carteira" valor={reais(m.carteira)} sub={`${pctDe(m.carteira, m.carteira + m.reserva)}%`} />
      <Linha rotulo="Reserva (caixinha)" valor={reais(m.reserva)} sub={`${pctDe(m.reserva, m.carteira + m.reserva)}%`} />
      {atual ? (
        <ul className="din-itens">
          {r.posicoes.map((p) => <li key={p.nome} className="pos"><span>{p.nome}<em className={p.grupo === 'Caixinha' ? 'r' : 'c'}>{p.grupo}</em></span><b>{reais(p.saldo)}</b></li>)}
        </ul>
      ) : <p className="suave">Valor estimado: o de hoje menos os aportes feitos depois deste mês, sem o rendimento.</p>}
    </Caixa>
  )
}

function DetalheMes({ m, aoFechar }) {
  const sobra = m.receitas - m.despesas
  const maxCat = Math.max(1, ...m.despesasCat.map((c) => c.v))
  const ehAno = m.k === 'ano'
  const inv = m.inv && !m.inv.vazio ? m.inv : null
  const investido = inv ? inv.carteira + inv.reserva : 0
  return (
    <Caixa titulo={ehAno ? `${m.ano} inteiro · ${m.comDados} ${m.comDados === 1 ? 'mês' : 'meses'} com dados` : `${Mes(m.k)} · ${periodo(m.ciclo)}`} aoFechar={aoFechar}>
      {ehAno && m.comDados > 0 && (
        <div className="din-media">
          <span>Por mês, em média:</span>
          <span>receitas <b className="valor-entrada">{reais(m.receitas / m.comDados)}</b></span>
          <span>despesas <b>{reais(m.despesas / m.comDados)}</b></span>
          <span>sobrou <b>{reais(sobra / m.comDados)}</b></span>
        </div>
      )}
      <Linha rotulo="Receitas" valor={reais(m.receitas)} cls="valor-entrada" />
      {m.receitasCat.map((c) => <Linha key={c.nome} rotulo={<span className="din-recuo">{c.nome}</span>} valor={reais(c.v)} />)}
      <Linha rotulo="Despesas" valor={reais(m.despesas)} sub={m.reembolsos ? `já descontados ${reais(m.reembolsos)} de reembolsos` : null} />
      <div className="din-cat-lista">
        {m.despesasCat.map((c) => (
          <div key={c.nome} className="din-cat-l">
            <span><i style={{ background: c.cor }} aria-hidden="true" />{c.nome}</span>
            <div className="barra"><div style={{ width: `${(100 * c.v) / maxCat}%`, background: c.cor }} /></div>
            <b>{reais(c.v)}</b>
            <span className="suave">{pctDe(c.v, m.despesasBrutas)}%</span>
          </div>
        ))}
      </div>
      <Linha rotulo="Sobrou" valor={reais(sobra)} cls={sobra < 0 ? 'valor-negativo' : 'valor-entrada'} sub={m.receitas > 0 ? `${pctDe(sobra, m.receitas)}% das receitas` : null} />
      {inv ? (
        <>
          <Linha rotulo="Investido (dinheiro novo)" valor={reais(investido)} cls={investido < 0 ? 'txt-laranja' : ''}
            sub={ehAno && inv.desde ? `desde ${nomeDe(inv.desde)}` : m.receitas > 0 ? `${pctDe(investido, m.receitas)}% das receitas` : null} />
          <Linha rotulo={<span className="din-recuo">Carteira (Tesouro e ações)</span>} valor={reais(inv.carteira)} />
          <Linha rotulo={<span className="din-recuo">Caixinha</span>} valor={reais(inv.reserva)} />
          {inv.realoc > 0 && <Linha rotulo={<span className="din-recuo">Da caixinha para a carteira (troca)</span>} valor={reais(inv.realoc)} sub="não soma" />}
          {inv.apAplicado > 0 && <Linha rotulo={<span className="din-recuo">Dinheiro do AP (fora)</span>} valor={reais(inv.apAplicado)} />}
          {!ehAno && <Linha rotulo="Ficou na conta" valor={reais(sobra - investido)} cls={sobra - investido < 0 ? 'txt-laranja' : ''} sub="sobrou − investido" />}
        </>
      ) : <p className="suave">Investimentos: {ehAno ? 'sem dados neste ano' : (mesCalendario() ? 'sem dados neste mês' : `contam a partir de ${nomeDe(APORTES_DESDE)}`)}.</p>}
    </Caixa>
  )
}

const Legenda = ({ troca }) => (
  <div className="cfg-legenda" aria-hidden="true"><span><i className="pt din-carteira" />carteira</span><span><i className="pt din-reserva" />reserva (caixinha)</span>{troca && <span><i className="pt din-troca" />da caixinha para a carteira</span>}</div>
)

function Kpi({ rotulo, valor, detalhe, p, t, marca, divisao }) {
  return (
    <div className="cfg-kpi">
      <span className="suave">{rotulo}</span>
      <strong className={t ? `txt-${t}` : ''}>{valor}</strong>
      {divisao ? (
        <div className="barra din-divisao" role="img" aria-label={divisao.map(([c, v]) => `${c} ${v}%`).join(', ')}>{divisao.map(([c, v]) => <i key={c} className={c} style={{ width: `${v}%` }} />)}</div>
      ) : (
        <div className={`barra ${t ? `cfg-acerto ${t}` : ''}`}><div style={{ width: `${Math.max(0, Math.min(100, p))}%` }} />{marca != null && <i className="cfg-meta" style={{ left: `${marca}%` }} />}</div>
      )}
      <span className="suave cfg-det">{detalhe}</span>
    </div>
  )
}

function calcular(d, ano) {
  const h = hoje()
  const sal = diasSalario(d)
  const kAtual = chaveCiclo(h, sal)
  const [ay, am] = kAtual.split('-').map(Number)
  const ks = Array.from({ length: 6 }, (_, i) => chave(new Date(ay, am - 1 - 5 + i, 1)))
  const cacheCiclo = {}
  const cic = (k) => (cacheCiclo[k] = cacheCiclo[k] || ciclo(k, sal))
  const kDe = (dia) => chaveCiclo(deIso(dia), sal)

  // ---- patrimônio de hoje
  const ativos = d.investimentos.filter((i) => i.ativo && Number(i.saldo) > 0 && i.grupo !== 'mae')
  const soma = (l) => l.reduce((s, i) => s + Number(i.saldo || 0), 0)
  const reservaL = ativos.filter(ehCaixinha)
  const carteiraL = ativos.filter((i) => !ehCaixinha(i))
  const reserva = soma(reservaL)
  const carteira = soma(carteiraL)
  const total = reserva + carteira
  const aplicado = ativos.reduce((s, i) => s + Number(i.aplicado ?? i.saldo ?? 0), 0)
  const tesouro = soma(carteiraL.filter(ehTesouro))
  const acoes = soma(carteiraL.filter((i) => i.tipo === 'EQUITY'))
  const grupoPos = (i) => (ehCaixinha(i) ? 'Caixinha' : ehTesouro(i) ? 'Tesouro' : i.tipo === 'EQUITY' ? 'Ações' : 'Outros')
  const posMap = new Map()
  for (const i of ativos) {
    const nome = i.apelido || (ehCaixinha(i) ? 'Caixinha Nubank' : i.nome)
    const x = posMap.get(nome) || { nome, grupo: grupoPos(i), saldo: 0 }
    x.saldo += Number(i.saldo || 0)
    posMap.set(nome, x)
  }
  const ordemG = { Tesouro: 0, Ações: 1, Outros: 2, Caixinha: 3 }
  const posicoes = [...posMap.values()].sort((a, b) => ordemG[a.grupo] - ordemG[b.grupo] || b.saldo - a.saldo)

  // ---- aportes por mês financeiro
  // AP: aplicação na caixinha com o valor de uma caixinha do AP ou de um pró-labore (inteiro ou sem a sua parte)
  // é dinheiro do AP; os resgates da caixinha nos 20 dias seguintes saem primeiro desse dinheiro.
  const valoresAp = new Set()
  for (const i of d.investimentos) if (i.grupo === 'mae' && Number(i.aplicado) > 0) valoresAp.add(centavos(i.aplicado))
  for (const l of d.lancamentos) if (l.grupo === 'mae' && l.tipo === 'entrada') { valoresAp.add(centavos(l.valor)); valoresAp.add(centavos(Number(l.valor) - Number(l.parte_minha || 0))) }
  const porMes = {}
  const soma0 = (k) => (porMes[k] = porMes[k] || { carteira: 0, reserva: 0, apAplicado: 0, itens: [] })
  let poolAp = 0, poolAte = ''
  const movs = d.lancamentos.filter((l) => !l.grupo).map((l) => ({ l, m: movimento(l) })).filter((x) => x.m)
    .sort((a, b) => a.l.dia.localeCompare(b.l.dia) || String(a.l.criado_em).localeCompare(String(b.l.criado_em)))
  for (const { l, m } of movs) {
    const x = soma0(kDe(l.dia))
    if (poolAp > 0 && l.dia > poolAte) poolAp = 0
    if (m.rdb === 'aplica' && valoresAp.has(centavos(l.valor))) {
      poolAp += Number(l.valor)
      poolAte = isoDia(addDias(deIso(l.dia), 20))
      x.apAplicado += Number(l.valor)
      x.itens.push({ dia: l.dia, nome: m.nome, v: m.v, classe: m.classe, ap: true })
      continue
    }
    if (m.rdb === 'resgate' && poolAp > 0) {
      const doAp = Math.min(poolAp, Number(l.valor))
      poolAp -= doAp
      x.reserva -= Number(l.valor) - doAp
      x.itens.push({ dia: l.dia, nome: m.nome, v: m.v, classe: m.classe, ap: doAp >= Number(l.valor) })
      continue
    }
    x[m.classe] += Number(m.v)
    x.itens.push({ dia: l.dia, nome: m.nome, v: m.v, classe: m.classe })
  }
  for (const i of d.investimentos) {
    if (i.origem !== 'manual' || !i.aplicado_em || i.grupo === 'mae') continue
    const x = soma0(kDe(i.aplicado_em))
    const classe = ehCaixinha(i) ? 'reserva' : 'carteira'
    x[classe] += Number(i.aplicado || 0)
    x.itens.push({ dia: i.aplicado_em, nome: i.apelido || i.nome, v: Number(i.aplicado || 0), classe })
  }
  // dinheiro que saiu da caixinha e foi para Tesouro/ações no mesmo mês: é troca, não resgate
  const aporteDe = (k) => {
    const x = porMes[k] || { carteira: 0, reserva: 0, apAplicado: 0, itens: [] }
    const realoc = Math.min(Math.max(0, -x.reserva), Math.max(0, x.carteira))
    return { k, ciclo: cic(k), vazio: k < desdeAportes(), carteiraBruto: x.carteira, reservaBruto: x.reserva, realoc, carteira: x.carteira - realoc, reserva: x.reserva + realoc, apAplicado: x.apAplicado, itens: x.itens }
  }
  const aportes = ks.map(aporteDe)
  const liq = (m) => m.carteira + m.reserva
  const aporteMes = liq(aportes[5])
  const kAnterior = ks[4]
  const aporteAnterior = aportes[4].vazio ? 0 : liq(aportes[4])

  // ---- evolução: hoje, e cada fim de mês anterior = hoje − aportes feitos depois
  const evolucao = []
  const depois = { carteira: 0, reserva: 0 }
  for (let i = ks.length - 1; i >= 0; i--) {
    const k = ks[i]
    if (i === ks.length - 1) { evolucao.unshift({ k, ciclo: cic(k), carteira, reserva }); continue }
    depois.carteira += aportes[i + 1].carteiraBruto
    depois.reserva += aportes[i + 1].reservaBruto
    evolucao.unshift({ k, ciclo: cic(k), vazio: k < desdeAportes(), carteira: Math.max(0, carteira - depois.carteira), reserva: Math.max(0, reserva - depois.reserva) })
  }

  // ---- receitas e despesas por mês financeiro (mesmas contas da aba Dinheiro)
  const idRend = new Set(d.categorias.filter((c) => c.nome === 'Rendimentos').map((c) => c.id))
  const idReemb = new Set(d.categorias.filter((c) => c.nome === 'Reembolsos').map((c) => c.id))
  const catPorId = Object.fromEntries(d.categorias.map((c) => [c.id, c]))
  function doMes(k) {
    const c = cic(k)
    const ls = d.lancamentos.filter((l) => dentro(c, l.dia) && !idRend.has(l.categoria_id))
    const contam = ls.filter((l) => l.tipo !== 'transferencia' && !l.grupo)
    const parteMinha = ls.filter((l) => l.grupo && l.tipo === 'entrada').reduce((s, l) => s + Number(l.parte_minha || 0), 0)
    const reembolsos = contam.filter((l) => l.tipo === 'entrada' && idReemb.has(l.categoria_id)).reduce((s, l) => s + Number(l.valor), 0)
    const porCat = (lista) => {
      const mp = new Map()
      for (const l of lista) {
        const cat = catPorId[l.categoria_id]
        const nome = cat?.nome || 'Sem categoria'
        const x = mp.get(nome) || { nome, cor: cat?.cor || '#8A96A3', v: 0 }
        x.v += Number(l.valor)
        mp.set(nome, x)
      }
      return [...mp.values()].sort((a, b) => b.v - a.v)
    }
    const entradasL = contam.filter((l) => l.tipo === 'entrada' && !idReemb.has(l.categoria_id))
    const receitasCat = porCat(entradasL)
    if (parteMinha) receitasCat.push({ nome: 'Sua parte do pró-labore (AP)', cor: '#15703A', v: parteMinha })
    const gastosL = contam.filter((l) => l.tipo === 'gasto')
    const despesasBrutas = gastosL.reduce((s, l) => s + Number(l.valor), 0)
    return {
      k, ciclo: c, n: contam.length + (parteMinha ? 1 : 0),
      receitas: entradasL.reduce((s, l) => s + Number(l.valor), 0) + parteMinha,
      despesas: Math.max(0, despesasBrutas - reembolsos), despesasBrutas, reembolsos,
      receitasCat: receitasCat.sort((a, b) => b.v - a.v), despesasCat: porCat(gastosL),
    }
  }
  const mesesAno = Array.from({ length: 12 }, (_, i) => `${ano}-${pad(i + 1)}`)
    .map((k) => (k > kAtual ? { k, n: 0, receitas: 0, despesas: 0 } : { ...doMes(k), inv: aporteDe(k) }))
  // o ano inteiro, como se fosse um mês
  const somaSeg = (campo) => mesesAno.reduce((s, m) => s + (m[campo] || 0), 0)
  const juntaCat = (campo) => {
    const mp = new Map()
    for (const m of mesesAno) for (const c of m[campo] || []) { const x = mp.get(c.nome) || { ...c, v: 0 }; x.v += c.v; mp.set(c.nome, x) }
    return [...mp.values()].sort((a, b) => b.v - a.v)
  }
  const comInv = mesesAno.filter((m) => m.inv && !m.inv.vazio)
  const anual = {
    k: 'ano', ano, meses: mesesAno,
    receitas: somaSeg('receitas'), despesas: somaSeg('despesas'), despesasBrutas: somaSeg('despesasBrutas'), reembolsos: somaSeg('reembolsos'),
    receitasCat: juntaCat('receitasCat'), despesasCat: juntaCat('despesasCat'),
    comDados: mesesAno.filter((m) => m.n > 0).length,
    inv: comInv.length ? {
      vazio: false, carteira: comInv.reduce((s, m) => s + m.inv.carteira, 0), reserva: comInv.reduce((s, m) => s + m.inv.reserva, 0),
      realoc: comInv.reduce((s, m) => s + m.inv.realoc, 0), apAplicado: comInv.reduce((s, m) => s + m.inv.apAplicado, 0), desde: comInv[0].k,
    } : null,
  }

  // média de gastos dos 3 meses anteriores (para a reserva em meses)
  const ant = ks.slice(2, 5).map(doMes).filter((m) => m.n > 0)
  const media = ant.length ? ant.reduce((s, m) => s + m.despesas, 0) / ant.length : 0

  return {
    kAtual, kAnterior, cicloAtual: cic(kAtual), total, carteira, reserva, aplicado, tesouro, acoes, posicoes,
    aportes, aporteMes, aporteAnterior, evolucao, anual,
    mesesReserva: media > 0 ? reserva / media : null,
  }
}
