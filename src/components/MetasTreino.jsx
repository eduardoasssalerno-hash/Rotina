import { useMemo, useState } from 'react'
import { useDados } from '../lib/dados.jsx'
import { metaDoDia, ultimoRegistro } from '../lib/progressao.js'
import { addDias, dataCurta, deIso, hoje, isoDia, DIAS_CURTOS } from '../lib/util.js'
import Exercicio from './Exercicio.jsx'

// Progressão da calistenia como uma trilha de níveis (pedido do Eduardo em 07/12/2026).
// Cada exercício é uma escada (proximo_id). O nível atual é o exercício ativo; a meta para subir
// é chegar ao topo da faixa (faixa_max) em todas as séries.

const BARRA = ['Pendurado', 'Escapular', 'Isometria no topo', 'Negativa', 'Com impulso', '1ª barra', '3 × 5', '10 barras']
const fmtKg = (n) => String(Number(n)).replace('.', ',')

export default function MetasTreino() {
  const { d } = useDados()
  const r = useMemo(() => calcular(d), [d])
  const hojeDia = hoje().getDay()
  const [planoId, setPlanoId] = useState(() => (r.planos.find((p) => p.diasN.includes(hojeDia)) || r.planos[0])?.id)
  const plano = r.planos.find((p) => p.id === planoId) || r.planos[0]

  if (!r.planos.length) return <div className="cartao"><p className="suave">Nenhum exercício com progressão cadastrado.</p></div>

  return (
    <div className="trn">
      <section className="trn-heroi">
        <Anel p={r.pctGeral} tam={112} grossura={11} claro>
          <strong>{r.pctGeral}%</strong><span>da trilha</span>
        </Anel>
        <div className="trn-heroi-textos">
          <span className="trn-sobre">Calistenia</span>
          <h2>{r.subidos} {r.subidos === 1 ? 'nível conquistado' : 'níveis conquistados'} de {r.degraus}</h2>
          {r.perto ? (
            <p>Mais perto de subir: <b>{r.perto.atual.nome}</b> → {r.perto.niveis[r.perto.idx + 1].nome} ({r.perto.prog}%)</p>
          ) : <p>Chegue ao topo da faixa em todas as séries para desbloquear o próximo nível.</p>}
          <div className="trn-chips">
            <span className={r.prontos.length ? 'ok' : ''}>{r.prontos.length ? `${r.prontos.length} pronto${r.prontos.length > 1 ? 's' : ''} para subir` : 'nenhum pronto para subir'}</span>
            <span>{r.treinos4} de {r.previstos4} treinos em 4 semanas</span>
          </div>
        </div>
      </section>

      <div className="trn-planos" role="tablist" aria-label="Treino">
        {r.planos.map((p) => (
          <button key={p.id} type="button" role="tab" aria-selected={p.id === plano.id} className={p.id === plano.id ? 'ativo' : ''} onClick={() => setPlanoId(p.id)}>
            <span className="trn-plano-dia">{p.dias}</span>
            <strong>{p.nome}</strong>
            <span className="trn-plano-barra"><i style={{ width: `${p.pct}%` }} /></span>
            {p.prontos > 0 && <em aria-label={`${p.prontos} pronto para subir`}>↑</em>}
          </button>
        ))}
      </div>

      <div className="trn-grade">
        {plano.escadas.map((e) => <CartaoExercicio key={e.atual.id} e={e} />)}
      </div>

      <section className="cartao trn-barra">
        <div className="cab-cartao"><h2>Barra fixa</h2><span className="suave">desbloqueia quando a barra chegar</span></div>
        <ol className="trn-mini">
          {BARRA.map((n, i) => <li key={n}><span><Cadeado /></span>{i + 1}. {n}</li>)}
        </ol>
      </section>
    </div>
  )
}

function CartaoExercicio({ e }) {
  const { atual: ex, niveis, idx, prog, ult, meta, falta } = e
  const comCarga = ex.usa_carga && meta.cargas.length
  const s = ex.medida === 'segundos' ? ' s' : ''
  const topo = ex.faixa_max
  const series = ult ? ult.valores : []
  return (
    <section className={`cartao trn-ex ${meta.pronto ? 'pronto' : ''}`}>
      <div className="trn-ex-topo">
        <Exercicio desenho={ex.desenho} largura={96} nome={ex.nome} />
        <div className="trn-ex-nome">
          {niveis.length > 1 && <span className="trn-nivel">Nível {idx + 1} de {niveis.length}</span>}
          <h3>{ex.nome}</h3>
          <span className="suave">{comCarga ? `${fmtKg(meta.cargas[0])} kg · ` : ''}{topo != null ? `topo: ${topo}${s} em cada série` : 'sem faixa'}</span>
        </div>
        {topo != null && <Anel p={prog} tam={64} grossura={7} verde={prog >= 100}><strong>{prog}%</strong></Anel>}
      </div>

      {topo != null && (
        <div className="trn-series" aria-label="Séries do último treino">
          {(series.length ? series : ex.alvo.map(() => 0)).map((v, i) => (
            <div key={i} className="trn-serie">
              <div className="trn-serie-trilho"><i className={v >= topo ? 'cheia' : ''} style={{ height: `${Math.min(100, (100 * v) / topo)}%` }} /></div>
              <span>{v || '—'}{v ? s : ''}</span>
            </div>
          ))}
          <div className="trn-serie-info">
            {meta.pronto ? <><b className="txt-verde">Pronto para subir!</b><span>Confirme a troca na aba Treino.</span></>
              : comCarga && prog >= 100 ? <><b className="txt-verde">A carga sobe</b><span>Próximo treino: {fmtKg(Number(meta.cargas[0]) + Number(ex.passo_kg || 2.5))} kg.</span></>
              : prog >= 100 ? <><b className="txt-verde">No topo</b><span>Me peça um nível novo.</span></>
              : ult ? <><b>Faltam {falta}{s ? ' s' : ` ${falta === 1 ? 'repetição' : 'repetições'}`}</b><span>Próxima meta: {meta.valores.join(' · ')}{s}</span></>
              : <><b>Sem registro</b><span>Comece pela meta: {meta.valores.join(' · ')}{s}</span></>}
            {ult && <span className="suave">último: {dataCurta(deIso(ult.dia))}</span>}
          </div>
        </div>
      )}

      {niveis.length > 1 && (
        <ol className="trn-trilha">
          {niveis.map((n, i) => {
            const estado = i < idx ? 'feito' : i === idx ? 'atual' : 'bloq'
            return (
              <li key={n.id} className={estado}>
                <span className="trn-marca">{estado === 'feito' ? '✓' : estado === 'bloq' ? <Cadeado /> : i + 1}</span>
                <span className="trn-trilha-nome">{n.nome}{estado === 'atual' && <em>você está aqui</em>}</span>
                {estado === 'bloq' && i === idx + 1 && topo != null && <span className="suave trn-desbloq">{ex.alvo.length} × {topo}{s}</span>}
              </li>
            )
          })}
        </ol>
      )}
    </section>
  )
}

function Anel({ p, tam, grossura, claro, verde, children }) {
  const r = (tam - grossura) / 2
  const c = 2 * Math.PI * r
  return (
    <div className={`trn-anel ${claro ? 'claro' : ''} ${verde ? 'verde' : ''}`} style={{ width: tam, height: tam }} role="img" aria-label={`${p}%`}>
      <svg viewBox={`0 0 ${tam} ${tam}`} width={tam} height={tam} aria-hidden="true">
        <circle cx={tam / 2} cy={tam / 2} r={r} strokeWidth={grossura} className="fundo" />
        <circle cx={tam / 2} cy={tam / 2} r={r} strokeWidth={grossura} className="frente" strokeDasharray={c} strokeDashoffset={c * (1 - Math.min(100, p) / 100)} transform={`rotate(-90 ${tam / 2} ${tam / 2})`} />
      </svg>
      <div className="trn-anel-meio">{children}</div>
    </div>
  )
}

const Cadeado = () => (
  <svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><rect x="5" y="11" width="14" height="10" rx="2" /><path d="M8 11V8a4 4 0 0 1 8 0v3" /></svg>
)

function calcular(d) {
  const amanha = isoDia(addDias(hoje(), 1)) // inclui o treino de hoje
  const porId = Object.fromEntries(d.exercicios.map((e) => [e.id, e]))
  const anterior = Object.fromEntries(d.exercicios.filter((e) => e.proximo_id).map((e) => [e.proximo_id, e]))
  const planos = (d.treino_planos || []).filter((p) => p.ativo).sort((a, b) => a.ordem - b.ordem)
  let degraus = 0, subidos = 0, somaPos = 0, nEsc = 0
  const prontos = []
  const todas = []
  const lista = planos.map((p) => {
    const ativos = d.exercicios.filter((e) => e.ativo && e.plano_id === p.id).sort((a, b) => a.ordem - b.ordem)
    const esc = ativos.filter((ex) => ex.faixa_max != null || ex.proximo_id || anterior[ex.id]).map((ex) => {
      let ini = ex
      const vistos = new Set([ex.id])
      while (anterior[ini.id] && !vistos.has(anterior[ini.id].id)) { ini = anterior[ini.id]; vistos.add(ini.id) }
      const niveis = []
      for (let n = ini, s = new Set(); n && !s.has(n.id); n = porId[n.proximo_id]) { s.add(n.id); niveis.push(n) }
      const idx = Math.max(0, niveis.findIndex((n) => n.id === ex.id))
      const ult = ultimoRegistro(d, ex, amanha)
      const meta = metaDoDia(d, ex, amanha)
      let prog = 0, falta = 0
      if (ex.faixa_max != null) {
        const n = Math.max(1, ex.alvo.length)
        const vals = Array.from({ length: n }, (_, i) => Math.min(ex.faixa_max, Number(ult?.valores[i] ?? 0)))
        const soma = vals.reduce((a, b) => a + b, 0)
        prog = ult ? Math.round((100 * soma) / (n * ex.faixa_max)) : 0
        falta = n * ex.faixa_max - soma
      }
      if (meta.pronto) prontos.push(ex)
      const item = { atual: ex, niveis, idx, prog, ult, meta, falta, pos: 0 }
      if (niveis.length > 1) {
        nEsc += 1
        degraus += niveis.length - 1
        subidos += idx
        item.pos = (idx + Math.min(1, prog / 100)) / niveis.length
        somaPos += item.pos
        if (idx < niveis.length - 1) todas.push(item)
      }
      return item
    })
    const diasN = [...(p.dias || [])].sort((a, b) => ((a + 6) % 7) - ((b + 6) % 7))
    const comNivel = esc.filter((e) => e.niveis.length > 1)
    const pct = comNivel.length ? Math.round((100 * comNivel.reduce((s, e) => s + e.pos, 0)) / comNivel.length)
      : esc.length ? Math.round(esc.reduce((s, e) => s + e.prog, 0) / esc.length) : 0
    return { id: p.id, nome: p.nome, diasN, dias: diasN.map((n) => DIAS_CURTOS[n]).join(', '), escadas: esc, pct, prontos: esc.filter((e) => e.meta.pronto).length }
  }).filter((p) => p.escadas.length)

  const ids = new Set(lista.map((p) => p.id))
  const desde = addDias(hoje(), -27)
  let previstos4 = 0
  for (let i = 0; i < 28; i++) {
    const dia = addDias(desde, i)
    previstos4 += planos.filter((p) => ids.has(p.id) && (p.dias || []).includes(dia.getDay()) && (!p.criado_em || p.criado_em.slice(0, 10) <= isoDia(dia))).length
  }
  const treinos4 = d.treinos.filter((t) => t.concluido && ids.has(t.plano_id) && t.dia >= isoDia(desde) && t.dia < amanha).length
  const perto = todas.filter((e) => !e.meta.pronto).sort((a, b) => b.prog - a.prog)[0] || null
  return { planos: lista, degraus, subidos, prontos, treinos4, previstos4, perto, pctGeral: nEsc ? Math.round((100 * somaPos) / nEsc) : 0 }
}
