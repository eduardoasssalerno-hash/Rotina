import { useMemo } from 'react'
import { useDados } from '../lib/dados.jsx'
import { dataCurta, deIso, difDias, hoje, MESES, pad, reais } from '../lib/util.js'

// Metas de dinheiro (pedido do Eduardo em 07/12/2026), no mesmo visual do painel da CFG.
// As contas seguem a aba Dinheiro: AP (grupo) e transferências ficam fora, rendimentos da conta
// ficam fora do mês, reembolsos descontam dos gastos e a parte sua do pró-labore conta como entrada.

const META_POUPANCA = 20 // % das entradas
const META_RESERVA = 6 // meses de gastos
const chave = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}`
const mesCurto = (k) => { const [, m] = k.split('-').map(Number); return `${MESES[m - 1].slice(0, 3)}` }
const pctDe = (a, b) => (b > 0 ? Math.round((100 * a) / b) : 0)

export default function MetasDinheiro() {
  const { d } = useDados()
  const r = useMemo(() => calcular(d), [d])
  const tomPoup = r.poupanca == null ? 'cinza' : r.poupanca >= META_POUPANCA ? 'verde' : r.poupanca >= 0 ? 'amarelo' : 'laranja'
  const tomRitmo = r.ritmo == null ? 'cinza' : r.ritmo <= 1 ? 'verde' : r.ritmo <= 1.1 ? 'amarelo' : 'laranja'
  const tomReserva = r.reserva == null ? 'cinza' : r.reserva >= META_RESERVA ? 'verde' : r.reserva >= 3 ? 'amarelo' : 'laranja'

  return (
    <div className="cfg">
      <section className="cartao cfg-topo">
        <div className="cfg-titulo">
          <div>
            <h2>Dinheiro · {MESES[hoje().getMonth()]}</h2>
            <span className="suave">Guardar {META_POUPANCA}% do que entra · gastar no ritmo dos últimos 3 meses · reserva de {META_RESERVA} meses de gastos</span>
          </div>
          <div className="cfg-contagem"><strong>{r.restam}</strong><span>{r.restam === 1 ? 'dia no mês' : 'dias no mês'}</span></div>
        </div>
        <div className="cfg-kpis">
          <Kpi rotulo="Guardado do que entrou" valor={r.poupanca == null ? '—' : `${r.poupanca}%`} t={tomPoup}
            detalhe={r.poupanca == null ? 'sem entradas no mês ainda' : `${reais(r.atual.entradas - r.atual.gastos)} de ${reais(r.atual.entradas)} · meta ${META_POUPANCA}%`}
            p={Math.max(0, r.poupanca ?? 0) * (100 / (META_POUPANCA * 2))} marca={50} />
          <Kpi rotulo="Ritmo de gastos" valor={r.ritmo == null ? '—' : `${Math.round(r.ritmo * 100)}%`} t={tomRitmo}
            detalhe={r.ritmo == null ? 'falta histórico dos outros meses' : `${reais(r.atual.gastos)} até hoje · nos outros meses, ${reais(r.mediaDia)} até o dia ${hoje().getDate()}`}
            p={r.ritmo == null ? 0 : (100 * r.ritmo) / 1.5} marca={66.7} />
          <Kpi rotulo="Reserva de emergência" valor={r.reserva == null ? '—' : `${r.reserva.toLocaleString('pt-BR', { maximumFractionDigits: 1 })} meses`} t={tomReserva}
            detalhe={`${reais(r.patrimonio)} · meta ${META_RESERVA} meses de gastos`} p={r.reserva == null ? 0 : (100 * r.reserva) / META_RESERVA} />
          <Kpi rotulo="Patrimônio em 30 dias" valor={r.var30 == null ? '—' : `${r.var30 >= 0 ? '+' : ''}${r.var30.toLocaleString('pt-BR', { maximumFractionDigits: 1 })}%`}
            t={r.var30 == null ? undefined : r.var30 >= 0 ? 'verde' : 'laranja'} detalhe={r.var30 == null ? 'precisa de 30 dias de histórico' : `${r.dif30 >= 0 ? '+' : '−'} ${reais(Math.abs(r.dif30))}`}
            p={r.var30 == null ? 0 : Math.min(100, Math.abs(r.var30) * 20)} />
        </div>
      </section>

      <section className="cartao">
        <div className="cab-cartao"><h2>Gastos por categoria</h2><span className="suave">este mês até hoje · traço = média do mês inteiro (3 meses anteriores)</span></div>
        <div className="cfg-legenda" aria-hidden="true">
          <span><i className="pt verde" />no ritmo dos outros meses</span><span><i className="pt amarelo" />um pouco acima</span><span><i className="pt laranja" />acima do ritmo</span>
        </div>
        {r.cats.length === 0 ? <p className="suave">Nenhum gasto neste mês.</p> : (
          <div className="din-cats">
            {r.cats.map((c) => {
              const escala = Math.max(c.media * 1.5, c.v, 1)
              // cor: comparado com o que costumava ter gastado até este dia; traço: a média do mês inteiro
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

      <div className="grade-2 cfg-baixo">
        <section className="cartao">
          <div className="cab-cartao"><h2>Quanto guardou por mês</h2><span className="suave">% das entradas · linha = {META_POUPANCA}%</span></div>
          <div className="cfg-sims" style={{ '--n': r.meses.length }}>
            {r.meses.map((m) => {
              const p = m.entradas > 0 ? pctDe(m.entradas - m.gastos, m.entradas) : null
              const t = p == null ? 'futuro' : p >= META_POUPANCA ? 'verde' : p >= 0 ? 'amarelo' : 'laranja'
              return (
                <div key={m.k} className="cfg-sim" title={`${mesCurto(m.k)}: ${p == null ? 'sem entradas' : `${p}%`}`}>
                  <span className="barra-valor">{p == null ? '—' : `${p}%`}</span>
                  <div className="cfg-sim-trilho"><em style={{ bottom: `${(META_POUPANCA / 50) * 100}%` }} aria-hidden="true" /><i className={t} style={{ height: `${Math.max(p == null ? 0 : 3, Math.min(100, ((p ?? 0) / 50) * 100))}%` }} /></div>
                  <span className="barra-rotulo">{mesCurto(m.k)}{m.k === r.atual.k ? '*' : ''}</span>
                </div>
              )
            })}
          </div>
          <p className="suave">* mês em andamento. Barra laranja = gastou mais do que entrou.</p>
        </section>

        <section className="cartao">
          <div className="cab-cartao"><h2>Metas em R$</h2><span className="suave">da aba Outras metas</span></div>
          {r.metasValor.length === 0 ? <p className="suave">Nenhuma meta em R$. Crie em Outras metas (tipo “Valor em R$”), por exemplo a reserva ou uma viagem.</p> : (
            <div className="din-metas">
              {r.metasValor.map((m) => {
                const p = Math.min(100, pctDe(Number(m.atual), Number(m.alvo)))
                const dias = m.prazo ? difDias(deIso(m.prazo), hoje()) : null
                return (
                  <div key={m.id} className="din-meta">
                    <div className="din-cat-nome"><strong>{m.nome}</strong><span className="suave">{reais(m.atual)} de {reais(m.alvo)}{m.prazo ? ` · até ${dataCurta(deIso(m.prazo))}${dias >= 0 ? ` (${dias} dias)` : ''}` : ''}</span></div>
                    <div className={`barra cfg-acerto ${p >= 100 ? 'verde' : ''}`}><div style={{ width: `${p}%` }} /></div>
                    <b>{p}%</b>
                  </div>
                )
              })}
            </div>
          )}
        </section>
      </div>
    </div>
  )
}

function Kpi({ rotulo, valor, detalhe, p, t, marca }) {
  return (
    <div className="cfg-kpi">
      <span className="suave">{rotulo}</span>
      <strong className={t ? `txt-${t}` : ''}>{valor}</strong>
      <div className={`barra ${t ? `cfg-acerto ${t}` : ''}`}><div style={{ width: `${Math.max(0, Math.min(100, p))}%` }} />{marca != null && <i className="cfg-meta" style={{ left: `${marca}%` }} />}</div>
      <span className="suave cfg-det">{detalhe}</span>
    </div>
  )
}

function calcular(d) {
  const h = hoje()
  const idRend = new Set(d.categorias.filter((c) => c.nome === 'Rendimentos').map((c) => c.id))
  const idReemb = new Set(d.categorias.filter((c) => c.nome === 'Reembolsos').map((c) => c.id))
  const catPorId = Object.fromEntries(d.categorias.map((c) => [c.id, c]))

  // ateDia: só os lançamentos até esse dia do mês (para comparar no mesmo ponto do mês)
  function doMes(k, ateDia = 31) {
    const ls = d.lancamentos.filter((l) => l.dia.startsWith(k) && Number(l.dia.slice(8, 10)) <= ateDia && !idRend.has(l.categoria_id))
    const contam = ls.filter((l) => l.tipo !== 'transferencia' && !l.grupo)
    const parteMinha = ls.filter((l) => l.grupo && l.tipo === 'entrada').reduce((s, l) => s + Number(l.parte_minha || 0), 0)
    const reemb = contam.filter((l) => l.tipo === 'entrada' && idReemb.has(l.categoria_id)).reduce((s, l) => s + Number(l.valor), 0)
    const entradas = contam.filter((l) => l.tipo === 'entrada' && !idReemb.has(l.categoria_id)).reduce((s, l) => s + Number(l.valor), 0) + parteMinha
    const gastosL = contam.filter((l) => l.tipo === 'gasto')
    const gastos = Math.max(0, gastosL.reduce((s, l) => s + Number(l.valor), 0) - reemb)
    const porCat = new Map()
    for (const l of gastosL) {
      const c = catPorId[l.categoria_id]
      const nome = c?.nome || 'Sem categoria'
      const x = porCat.get(nome) || { cor: c?.cor || '#8A96A3', v: 0 }
      x.v += Number(l.valor)
      porCat.set(nome, x)
    }
    return { k, entradas, gastos, porCat, n: ls.length }
  }

  const ks = Array.from({ length: 6 }, (_, i) => chave(new Date(h.getFullYear(), h.getMonth() - 5 + i, 1)))
  const meses = ks.map((k) => doMes(k))
  const atual = meses[5]
  // média dos 3 meses completos anteriores (só os que têm lançamentos)
  const ant = meses.slice(2, 5).filter((m) => m.n > 0)
  const media = ant.length ? ant.reduce((s, m) => s + m.gastos, 0) / ant.length : 0
  const diasMes = new Date(h.getFullYear(), h.getMonth() + 1, 0).getDate()
  // ritmo: o que gastou até hoje × o que costumava ter gastado até este mesmo dia
  const antDia = ks.slice(2, 5).map((k) => doMes(k, h.getDate())).filter((m, i) => ant.some((a) => a.k === ks[2 + i]))
  const mediaDia = antDia.length ? antDia.reduce((s, m) => s + m.gastos, 0) / antDia.length : 0
  const ritmo = mediaDia > 0 ? atual.gastos / mediaDia : null
  const projecao = ritmo != null ? ritmo * media : atual.gastos

  const nomes = new Set([...atual.porCat.keys(), ...ant.flatMap((m) => [...m.porCat.keys()])])
  const cats = [...nomes].map((nome) => {
    const x = atual.porCat.get(nome)
    const cor = x?.cor || ant.map((m) => m.porCat.get(nome)?.cor).find(Boolean) || '#8A96A3'
    const med = ant.length ? ant.reduce((s, m) => s + (m.porCat.get(nome)?.v || 0), 0) / ant.length : 0
    const medDia = antDia.length ? antDia.reduce((s, m) => s + (m.porCat.get(nome)?.v || 0), 0) / antDia.length : 0
    return { nome, cor, v: x?.v || 0, media: med, mediaDia: medDia }
  }).filter((c) => c.v > 0 || c.media >= 20).sort((a, b) => Math.max(b.v, b.media) - Math.max(a.v, a.media))

  // patrimônio sem o que é do AP
  const fora = new Set(d.investimentos.filter((i) => i.grupo === 'mae').map((i) => i.id))
  const patrimonio = d.investimentos.filter((i) => i.ativo && Number(i.saldo) > 0 && i.grupo !== 'mae').reduce((s, i) => s + Number(i.saldo || 0), 0)
  const porDia = new Map()
  for (const x of d.investimento_historico) if (!fora.has(x.investimento_id)) porDia.set(x.dia, (porDia.get(x.dia) || 0) + Number(x.saldo))
  const dias = [...porDia.keys()].sort()
  const alvo30 = new Date(h.getFullYear(), h.getMonth(), h.getDate() - 30)
  const iso30 = `${alvo30.getFullYear()}-${pad(alvo30.getMonth() + 1)}-${pad(alvo30.getDate())}`
  const base = [...dias].reverse().find((x) => x <= iso30)
  const v30 = base ? porDia.get(base) : null
  const dif30 = v30 != null ? patrimonio - v30 : null
  const var30 = v30 ? (100 * dif30) / v30 : null

  return {
    atual, meses, media, mediaDia, ritmo, projecao, cats, patrimonio, dif30, var30,
    restam: diasMes - h.getDate(),
    poupanca: atual.entradas > 0 ? Math.round((100 * (atual.entradas - atual.gastos)) / atual.entradas) : null,
    reserva: media > 0 ? patrimonio / media : null,
    metasValor: d.metas.filter((m) => m.tipo === 'valor' && !m.concluida).sort((a, b) => (a.prazo || '9999').localeCompare(b.prazo || '9999')),
  }
}
