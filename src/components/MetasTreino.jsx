import { useMemo } from 'react'
import { useDados } from '../lib/dados.jsx'
import { metaDoDia, ultimoRegistro } from '../lib/progressao.js'
import { addDias, dataCurta, deIso, hoje, isoDia, DIAS_CURTOS } from '../lib/util.js'

// Progressão da calistenia, passo a passo: cada exercício é uma escada de níveis (proximo_id).
// O degrau atual é o exercício ativo; a barra mostra quanto falta para o topo da faixa.

// Sequência da barra fixa (vídeo do Gabriel), para quando a barra chegar
const BARRA = ['Pendurado (dead hang)', 'Escapular na barra', 'Isometria no topo', 'Negativa', 'Barra com impulso', '1ª barra', '3 × 5 barras', '10 barras']

const fmtKg = (n) => String(Number(n)).replace('.', ',')
const un = (ex) => (ex.medida === 'segundos' ? ' s' : '')

export default function MetasTreino() {
  const { d } = useDados()
  const r = useMemo(() => calcular(d), [d])

  if (!r.planos.length) return <div className="cartao"><p className="suave">Nenhum exercício com progressão cadastrado.</p></div>

  return (
    <div className="cfg">
      <section className="cartao cfg-topo">
        <div className="cfg-titulo">
          <div>
            <h2>Calistenia · progressão</h2>
            <span className="suave">Cada exercício é uma escada: chegou ao topo da faixa em todas as séries, sobe um degrau</span>
          </div>
          <div className="cfg-contagem"><strong>{r.pctGeral}%</strong><span>da escada</span></div>
        </div>
        <div className="cfg-kpis">
          <Kpi rotulo="Degraus subidos" valor={`${r.subidos} de ${r.degraus}`} detalhe="níveis já conquistados" p={(100 * r.subidos) / Math.max(1, r.degraus)} />
          <Kpi rotulo="Prontos para subir" valor={r.prontos.length ? `${r.prontos.length}` : 'Nenhum'} detalhe={r.prontos.length ? r.prontos.map((e) => e.nome).join(', ') : 'continue até o topo da faixa'} p={(100 * r.prontos.length) / Math.max(1, r.escadas)} t={r.prontos.length ? 'verde' : undefined} />
          <Kpi rotulo="No topo da faixa" valor={`${r.noTopo} de ${r.exercicios}`} detalhe="exercícios do degrau atual" p={(100 * r.noTopo) / Math.max(1, r.exercicios)} />
          <Kpi rotulo="Treinos (4 semanas)" valor={`${r.treinos4}`} detalhe={`de ${r.previstos4} previstos`} p={(100 * r.treinos4) / Math.max(1, r.previstos4)} t={r.treinos4 >= r.previstos4 * 0.8 ? 'verde' : r.treinos4 >= r.previstos4 * 0.5 ? 'amarelo' : 'laranja'} />
        </div>
      </section>

      {r.planos.map((p) => (
        <section key={p.id} className="cartao">
          <div className="cab-cartao"><h2>{p.nome}</h2><span className="suave">{p.dias}</span></div>
          {p.escadas.map((e) => <Escada key={e.atual.id} e={e} />)}
        </section>
      ))}

      <section className="cartao">
        <div className="cab-cartao"><h2>Barra fixa</h2><span className="suave">começa quando a barra chegar · entra na terça</span></div>
        <ol className="esc-passos">
          {BARRA.map((n, i) => (
            <li key={n} className="futuro"><span className="esc-bola">{i + 1}</span><span className="esc-nome">{n}</span></li>
          ))}
        </ol>
      </section>
    </div>
  )
}

function Escada({ e }) {
  const { atual: ex, niveis, idx, prog, ult, meta } = e
  const comCarga = ex.usa_carga && meta.cargas.length
  return (
    <div className="esc">
      <div className="esc-cab">
        <strong>{ex.nome}</strong>
        {meta.pronto ? <span className="tag tag-verde">Pronto para subir</span>
          : niveis.length > 1 ? <span className="suave">nível {idx + 1} de {niveis.length}</span> : null}
      </div>
      {niveis.length > 1 && (
        <ol className="esc-passos">
          {niveis.map((n, i) => (
            <li key={n.id} className={i < idx ? 'feito' : i === idx ? 'atual' : 'futuro'}>
              <span className="esc-bola">{i < idx ? '✓' : i + 1}</span>
              <span className="esc-nome">{n.nome}</span>
            </li>
          ))}
        </ol>
      )}
      {ex.faixa_max != null && (
        <div className="cfg-linha esc-linha">
          <span>{comCarga ? `${fmtKg(meta.cargas[0])} kg` : 'Faixa'}</span>
          <div className={`barra cfg-acerto ${prog >= 100 ? 'verde' : ''}`} role="img" aria-label={`${prog}% do topo da faixa`}><div style={{ width: `${prog}%` }} /></div>
          <b className={prog >= 100 ? 'txt-verde' : ''}>{prog}%</b>
        </div>
      )}
      <span className="suave esc-det">
        {ult ? `Último (${dataCurta(deIso(ult.dia))}): ${ult.valores.join(' · ')}${un(ex)}` : 'Ainda sem registro'}
        {ex.faixa_max != null ? ` · topo: ${ex.faixa_max}${un(ex)} em todas as séries` : ''}
        {ult && ex.faixa_max != null && !meta.pronto && prog < 100 ? ` · próxima meta: ${meta.valores.join(' · ')}${un(ex)}` : ''}
        {meta.pronto ? ' · confirme a troca na aba Treino, no próximo treino deste dia' : ''}
        {prog >= 100 && !meta.pronto && !comCarga ? ' · chegou ao topo: me peça o próximo nível' : ''}
        {comCarga ? ` · depois sobe para ${fmtKg(Number(meta.cargas[0]) + Number(ex.passo_kg || 2.5))} kg` : ''}
      </span>
    </div>
  )
}

function Kpi({ rotulo, valor, detalhe, p, t }) {
  return (
    <div className="cfg-kpi">
      <span className="suave">{rotulo}</span>
      <strong className={t ? `txt-${t}` : ''}>{valor}</strong>
      <div className={`barra ${t ? `cfg-acerto ${t}` : ''}`}><div style={{ width: `${Math.min(100, Math.round(p))}%` }} /></div>
      <span className="suave cfg-det">{detalhe}</span>
    </div>
  )
}

function calcular(d) {
  const amanha = isoDia(addDias(hoje(), 1)) // inclui o treino de hoje
  const porId = Object.fromEntries(d.exercicios.map((e) => [e.id, e]))
  const anterior = Object.fromEntries(d.exercicios.filter((e) => e.proximo_id).map((e) => [e.proximo_id, e]))
  const planos = (d.treino_planos || []).filter((p) => p.ativo).sort((a, b) => a.ordem - b.ordem)
  let degraus = 0, subidos = 0, somaPos = 0, escadas = 0, noTopo = 0, exercicios = 0
  const prontos = []
  const lista = planos.map((p) => {
    const ativos = d.exercicios.filter((e) => e.ativo && e.plano_id === p.id).sort((a, b) => a.ordem - b.ordem)
    const esc = ativos.filter((ex) => ex.faixa_max != null || ex.proximo_id || anterior[ex.id]).map((ex) => {
      // monta a escada: volta até o primeiro nível e segue o proximo_id
      let ini = ex
      const vistos = new Set([ex.id])
      while (anterior[ini.id] && !vistos.has(anterior[ini.id].id)) { ini = anterior[ini.id]; vistos.add(ini.id) }
      const niveis = []
      for (let n = ini, s = new Set(); n && !s.has(n.id); n = porId[n.proximo_id]) { s.add(n.id); niveis.push(n) }
      const idx = Math.max(0, niveis.findIndex((n) => n.id === ex.id))
      const ult = ultimoRegistro(d, ex, amanha)
      const meta = metaDoDia(d, ex, amanha)
      let prog = 0
      if (ult && ex.faixa_max != null) {
        const n = Math.max(1, ex.alvo.length)
        const vals = Array.from({ length: n }, (_, i) => Math.min(ex.faixa_max, Number(ult.valores[i] ?? 0)))
        prog = Math.round((100 * vals.reduce((a, b) => a + b, 0)) / (n * ex.faixa_max))
      }
      const topo = prog >= 100
      exercicios += 1
      if (topo) noTopo += 1
      if (meta.pronto) prontos.push(ex)
      if (niveis.length > 1) {
        escadas += 1
        degraus += niveis.length - 1
        subidos += idx
        somaPos += (idx + Math.min(1, prog / 100)) / niveis.length
      }
      return { atual: ex, niveis, idx, prog, ult, meta }
    })
    const dias = [...(p.dias || [])].sort((a, b) => ((a + 6) % 7) - ((b + 6) % 7)).map((n) => DIAS_CURTOS[n]).join(', ')
    return { id: p.id, nome: p.nome, dias, escadas: esc }
  }).filter((p) => p.escadas.length)

  // treinos concluídos nas últimas 4 semanas × previstos (dias dos planos com progressão)
  const ids = new Set(lista.map((p) => p.id))
  const desde = addDias(hoje(), -27)
  let previstos4 = 0
  for (let i = 0; i < 28; i++) {
    const dia = addDias(desde, i)
    previstos4 += planos.filter((p) => ids.has(p.id) && (p.dias || []).includes(dia.getDay()) && (!p.criado_em || p.criado_em.slice(0, 10) <= isoDia(dia))).length
  }
  const treinos4 = d.treinos.filter((t) => t.concluido && ids.has(t.plano_id) && t.dia >= isoDia(desde) && t.dia < amanha).length
  return {
    planos: lista, degraus, subidos, escadas, prontos, noTopo, exercicios, treinos4, previstos4,
    pctGeral: escadas ? Math.round((100 * somaPos) / escadas) : 0,
  }
}
