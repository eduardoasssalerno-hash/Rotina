import { useMemo } from 'react'
import { useDados } from '../lib/dados.jsx'
import { hoje, MESES, pad, reais } from '../lib/util.js'

// Metas → Dinheiro (pedido do Eduardo em 07/12/2026, refeito no mesmo dia):
// patrimônio dividido em carteira e reserva de emergência (caixinha), aportes mês a mês,
// evolução do patrimônio e o panorama de despesas. O AP fica sempre de fora.

const META_RESERVA = 6 // meses de gastos
const chave = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}`
const mesCurto = (k) => MESES[Number(k.slice(5, 7)) - 1].slice(0, 3)
const pctDe = (a, b) => (b > 0 ? Math.round((100 * a) / b) : 0)
// valores curtos para os gráficos: "1,2 mil"
const curto = (v) => (Math.abs(v) >= 1000 ? `${(v / 1000).toLocaleString('pt-BR', { maximumFractionDigits: 1 })} mil` : Math.round(v).toLocaleString('pt-BR'))

// Caixinha = CDB/RDB do Nubank (é a reserva); o resto é a carteira
const ehCaixinha = (i) => /nubank/i.test(i.instituicao || '') && i.tipo === 'FIXED_INCOME' && i.subtipo !== 'TREASURY'
const ehTesouro = (i) => i.subtipo === 'TREASURY' || /tesouro/i.test(i.nome || '')

// Movimentos de investimento no extrato (vêm como transferência, sem sinal: o texto diz o sentido)
function movimento(l) {
  const t = `${l.texto_banco || ''} ${l.descricao || ''}`
  if (/aplica[cç][aã]o rdb/i.test(t)) return { classe: 'reserva', v: +l.valor }
  if (/resgate rdb/i.test(t)) return { classe: 'reserva', v: -l.valor }
  if (/compra de tesouro/i.test(t)) return { classe: 'carteira', v: +l.valor }
  if (/(venda|resgate) de tesouro/i.test(t)) return { classe: 'carteira', v: -l.valor }
  if (/LIQ BOLSA.*VISTA BRUTO/i.test(t)) return { classe: 'carteira', v: /\bV(ENDA)?\b/.test(t.replace(/VISTA/g, '')) ? -l.valor : +l.valor }
  return null
}

export default function MetasDinheiro() {
  const { d } = useDados()
  const r = useMemo(() => calcular(d), [d])
  const tomRitmo = r.ritmo == null ? 'cinza' : r.ritmo <= 1 ? 'verde' : r.ritmo <= 1.1 ? 'amarelo' : 'laranja'
  const tomReserva = r.mesesReserva == null ? 'cinza' : r.mesesReserva >= META_RESERVA ? 'verde' : r.mesesReserva >= 3 ? 'amarelo' : 'laranja'
  const maxPat = Math.max(1, ...r.evolucao.map((m) => m.carteira + m.reserva))
  const maxAp = Math.max(1, ...r.aportes.map((m) => Math.max(Math.max(0, m.carteira) + Math.max(0, m.reserva), -Math.min(0, m.carteira) - Math.min(0, m.reserva))))

  return (
    <div className="cfg">
      <section className="cartao cfg-topo">
        <div className="cfg-titulo">
          <div>
            <h2>Patrimônio</h2>
            <span className="suave">Carteira (Tesouro e ações) + reserva de emergência (caixinha) · sem o AP</span>
          </div>
        </div>
        <div className="cfg-kpis">
          <Kpi rotulo="Patrimônio total" valor={reais(r.total)} detalhe={`aplicado ${reais(r.aplicado)} · rendeu ${reais(r.total - r.aplicado)}`}
            divisao={[['carteira', pctDe(r.carteira, r.total)], ['reserva', 100 - pctDe(r.carteira, r.total)]]} />
          <Kpi rotulo="Carteira" valor={reais(r.carteira)} p={pctDe(r.carteira, r.total)}
            detalhe={`${pctDe(r.carteira, r.total)}% · Tesouro ${reais(r.tesouro)} · ações ${reais(r.acoes)}`} />
          <Kpi rotulo="Reserva (caixinha)" valor={reais(r.reserva)} t={tomReserva} p={r.mesesReserva == null ? 0 : (100 * r.mesesReserva) / META_RESERVA}
            detalhe={r.mesesReserva == null ? 'sem média de gastos ainda' : `cobre ${r.mesesReserva.toLocaleString('pt-BR', { maximumFractionDigits: 1 })} meses de gastos · meta ${META_RESERVA}`} />
          <Kpi rotulo={`Aportes em ${MESES[hoje().getMonth()]}`} valor={reais(r.aporteMes)} t={r.aporteMes >= r.mediaAporte && r.aporteMes > 0 ? 'verde' : r.aporteMes >= 0 ? undefined : 'laranja'}
            p={r.mediaAporte > 0 ? (100 * Math.max(0, r.aporteMes)) / (r.mediaAporte * 1.5) : 0} marca={r.mediaAporte > 0 ? 66.7 : null}
            detalhe={`média dos 3 meses anteriores: ${reais(r.mediaAporte)}`} />
        </div>
      </section>

      <div className="grade-2 cfg-baixo">
        <section className="cartao">
          <div className="cab-cartao"><h2>Aportes mês a mês</h2><span className="suave">aplicado − resgatado</span></div>
          <Legenda />
          <div className="din-ap" style={{ '--n': r.aportes.length }}>
            {r.aportes.map((m) => {
              const liq = m.carteira + m.reserva
              const pos = [['carteira', Math.max(0, m.carteira)], ['reserva', Math.max(0, m.reserva)]]
              const neg = [['carteira', -Math.min(0, m.carteira)], ['reserva', -Math.min(0, m.reserva)]]
              return (
                <div key={m.k} className="din-ap-col" title={`${mesCurto(m.k)}: carteira ${reais(m.carteira)} · reserva ${reais(m.reserva)}`}>
                  <span className={`barra-valor ${liq < 0 ? 'txt-laranja' : ''}`}>{liq ? `${liq < 0 ? '−' : ''}${curto(Math.abs(liq))}` : '0'}</span>
                  <div className="din-ap-cima">{pos.map(([c, v]) => v > 0 && <i key={c} className={c} style={{ height: `${(100 * v) / maxAp}%` }} />)}</div>
                  <div className="din-ap-baixo">{neg.map(([c, v]) => v > 0 && <i key={c} className={`${c} neg`} style={{ height: `${(100 * v) / maxAp}%` }} />)}</div>
                  <span className="barra-rotulo">{mesCurto(m.k)}{m.k === r.kAtual ? '*' : ''}</span>
                </div>
              )
            })}
          </div>
          <p className="suave">Acima da linha: aplicou. Abaixo: resgatou mais do que aplicou. * mês em andamento.</p>
        </section>

        <section className="cartao">
          <div className="cab-cartao"><h2>Evolução do patrimônio</h2><span className="suave">fim de cada mês</span></div>
          <Legenda />
          <div className="cfg-sims din-evo" style={{ '--n': r.evolucao.length }}>
            {r.evolucao.map((m) => (
              <div key={m.k} className="cfg-sim" title={`${mesCurto(m.k)}: ${reais(m.carteira + m.reserva)}`}>
                <span className="barra-valor">{curto(m.carteira + m.reserva)}</span>
                <div className="cfg-sim-trilho din-pilha">
                  <i className="reserva" style={{ height: `${(100 * m.reserva) / maxPat}%` }} />
                  <i className="carteira" style={{ height: `${(100 * m.carteira) / maxPat}%` }} />
                </div>
                <span className="barra-rotulo">{mesCurto(m.k)}{m.k === r.kAtual ? '*' : ''}</span>
              </div>
            ))}
          </div>
          <p className="suave">* hoje. Meses passados: valor de hoje menos os aportes feitos depois (sem contar o rendimento), por isso é aproximado.</p>
        </section>
      </div>

      <section className="cartao">
        <div className="cab-cartao">
          <h2>Panorama de despesas</h2>
          <span className={`suave ${r.ritmo != null ? `txt-${tomRitmo}` : ''}`}>
            {r.ritmo == null ? 'sem histórico dos outros meses' : `${reais(r.gastos)} até hoje · ${Math.round(r.ritmo * 100)}% do que costumava gastar até o dia ${hoje().getDate()}`}
          </span>
        </div>
        <div className="cfg-legenda" aria-hidden="true">
          <span><i className="pt verde" />no ritmo dos outros meses</span><span><i className="pt amarelo" />um pouco acima</span><span><i className="pt laranja" />acima do ritmo</span><span>traço = média do mês inteiro (3 meses anteriores)</span>
        </div>
        {r.cats.length === 0 ? <p className="suave">Nenhum gasto neste mês.</p> : (
          <div className="din-cats">
            {r.cats.map((c) => {
              const escala = Math.max(c.media * 1.5, c.v, 1)
              const t = !c.media ? 'cinza' : c.v <= c.mediaDia ? 'verde' : c.v <= c.mediaDia * 1.1 + 5 ? 'amarelo' : 'laranja'
              return (
                <div key={c.nome} className="din-cat">
                  <div className="din-cat-nome"><i style={{ background: c.cor }} aria-hidden="true" /><strong>{c.nome}</strong>
                    <span className="suave">{reais(c.v)}{c.media ? ` de ${reais(c.media)}` : ' · sem média'}</span></div>
                  <div className={`barra cfg-acerto ${t}`} role="img" aria-label={c.media ? `${pctDe(c.v, c.media)}% da média` : 'sem média'}>
                    <div style={{ width: `${(100 * c.v) / escala}%` }} />{c.media > 0 && <i className="cfg-meta" style={{ left: `${(100 * c.media) / escala}%` }} />}
                  </div>
                  <b className={`txt-${t}`}>{c.media ? `${pctDe(c.v, c.media)}%` : '—'}</b>
                </div>
              )
            })}
          </div>
        )}
      </section>
    </div>
  )
}

const Legenda = () => (
  <div className="cfg-legenda" aria-hidden="true"><span><i className="pt din-carteira" />carteira</span><span><i className="pt din-reserva" />reserva (caixinha)</span></div>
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

function calcular(d) {
  const h = hoje()
  const kAtual = chave(h)
  const ks = Array.from({ length: 6 }, (_, i) => chave(new Date(h.getFullYear(), h.getMonth() - 5 + i, 1)))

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

  // ---- aportes por mês (extrato + aplicações lançadas à mão)
  const ap = Object.fromEntries(ks.map((k) => [k, { k, carteira: 0, reserva: 0 }]))
  const depois = { carteira: 0, reserva: 0 } // aportes depois de cada fim de mês, para estimar o passado
  const porMes = {}
  for (const l of d.lancamentos) {
    if (l.grupo) continue
    const m = movimento(l)
    if (!m) continue
    const k = l.dia.slice(0, 7)
    porMes[k] = porMes[k] || { carteira: 0, reserva: 0 }
    porMes[k][m.classe] += Number(m.v)
  }
  for (const i of d.investimentos) {
    if (i.origem !== 'manual' || !i.aplicado_em || i.grupo === 'mae') continue
    const k = i.aplicado_em.slice(0, 7)
    porMes[k] = porMes[k] || { carteira: 0, reserva: 0 }
    porMes[k][ehCaixinha(i) ? 'reserva' : 'carteira'] += Number(i.aplicado || 0)
  }
  for (const k of ks) if (porMes[k]) Object.assign(ap[k], porMes[k])
  const aportes = ks.map((k) => ap[k])
  const liq = (m) => m.carteira + m.reserva
  const aporteMes = liq(ap[kAtual])
  const ant3 = aportes.slice(2, 5)
  const mediaAporte = ant3.reduce((s, m) => s + liq(m), 0) / 3

  // ---- evolução: hoje, e cada fim de mês anterior = hoje − aportes feitos depois
  const evolucao = []
  for (let i = ks.length - 1; i >= 0; i--) {
    const k = ks[i]
    if (k === kAtual) { evolucao.unshift({ k, carteira, reserva }); continue }
    const seguinte = ks[i + 1]
    depois.carteira += porMes[seguinte]?.carteira || 0
    depois.reserva += porMes[seguinte]?.reserva || 0
    evolucao.unshift({ k, carteira: Math.max(0, carteira - depois.carteira), reserva: Math.max(0, reserva - depois.reserva) })
  }

  // ---- despesas (mesmas contas da aba Dinheiro)
  const idRend = new Set(d.categorias.filter((c) => c.nome === 'Rendimentos').map((c) => c.id))
  const idReemb = new Set(d.categorias.filter((c) => c.nome === 'Reembolsos').map((c) => c.id))
  const catPorId = Object.fromEntries(d.categorias.map((c) => [c.id, c]))
  function doMes(k, ateDia = 31) {
    const ls = d.lancamentos.filter((l) => l.dia.startsWith(k) && Number(l.dia.slice(8, 10)) <= ateDia && !idRend.has(l.categoria_id) && l.tipo !== 'transferencia' && !l.grupo)
    const reemb = ls.filter((l) => l.tipo === 'entrada' && idReemb.has(l.categoria_id)).reduce((s, l) => s + Number(l.valor), 0)
    const gastosL = ls.filter((l) => l.tipo === 'gasto')
    const porCat = new Map()
    for (const l of gastosL) {
      const c = catPorId[l.categoria_id]
      const nome = c?.nome || 'Sem categoria'
      const x = porCat.get(nome) || { cor: c?.cor || '#8A96A3', v: 0 }
      x.v += Number(l.valor)
      porCat.set(nome, x)
    }
    return { k, gastos: Math.max(0, gastosL.reduce((s, l) => s + Number(l.valor), 0) - reemb), porCat, n: ls.length }
  }
  const atual = doMes(kAtual)
  const ant = ks.slice(2, 5).map((k) => doMes(k)).filter((m) => m.n > 0)
  const antDia = ant.map((m) => doMes(m.k, h.getDate()))
  const media = ant.length ? ant.reduce((s, m) => s + m.gastos, 0) / ant.length : 0
  const mediaDia = antDia.length ? antDia.reduce((s, m) => s + m.gastos, 0) / antDia.length : 0
  const nomes = new Set([...atual.porCat.keys(), ...ant.flatMap((m) => [...m.porCat.keys()])])
  const cats = [...nomes].map((nome) => {
    const x = atual.porCat.get(nome)
    const cor = x?.cor || ant.map((m) => m.porCat.get(nome)?.cor).find(Boolean) || '#8A96A3'
    const med = ant.length ? ant.reduce((s, m) => s + (m.porCat.get(nome)?.v || 0), 0) / ant.length : 0
    const medDia = antDia.length ? antDia.reduce((s, m) => s + (m.porCat.get(nome)?.v || 0), 0) / antDia.length : 0
    return { nome, cor, v: x?.v || 0, media: med, mediaDia: medDia }
  }).filter((c) => c.v > 0 || c.media >= 20).sort((a, b) => Math.max(b.v, b.media) - Math.max(a.v, a.media))

  return {
    kAtual, total, carteira, reserva, aplicado, tesouro, acoes, aportes, aporteMes, mediaAporte, evolucao,
    gastos: atual.gastos, ritmo: mediaDia > 0 ? atual.gastos / mediaDia : null, cats,
    mesesReserva: media > 0 ? reserva / media : null,
  }
}
