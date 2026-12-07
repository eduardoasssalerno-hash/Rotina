import { useMemo } from 'react'
import { useDados } from '../lib/dados.jsx'
import { DATA_AULA, HORAS_PLANO, META_ACERTOS, MODULOS_CFG, PROVA_CFG, SIMULADOS_CFG, SIMULADOS_PLANO, TOTAL_AULAS } from '../lib/cfg.js'
import { dataCurta, deIso, difDias, hoje, isoDia } from '../lib/util.js'

const META_PCT = 70
const pct = (a, b) => (b > 0 ? Math.round((100 * a) / b) : 0)
// verde: na meta · amarelo: perto · laranja: longe
const tom = (p) => (p == null ? 'cinza' : p >= META_PCT ? 'verde' : p >= 50 ? 'amarelo' : 'laranja')

// Tarefas da CFG: do projeto "Certificação…" ou com "CFG" no título
function tarefasCFG(d) {
  const proj = new Set(d.projetos.filter((p) => /certifica|cfg/i.test(p.nome || '')).map((p) => p.id))
  return d.tarefas.filter((t) => proj.has(t.projeto_id) || /\bCFG\b/i.test(t.titulo || ''))
}
const codigos = (titulo) => [...new Set((String(titulo).match(/\bA\d{2}\b/g) || []))].filter((c) => DATA_AULA[c])

export default function MetasCFG() {
  const { d } = useDados()
  const r = useMemo(() => calcular(d), [d])
  const dias = difDias(deIso(PROVA_CFG), hoje())

  return (
    <div className="cfg">
      <section className="cartao cfg-topo">
        <div className="cfg-titulo">
          <div>
            <h2>CFG · ANBIMA</h2>
            <span className="suave">Prova em {dataCurta(deIso(PROVA_CFG))}/2027 · aprovação com {META_ACERTOS} de 60 ({META_PCT}%)</span>
          </div>
          <div className="cfg-contagem"><strong>{Math.max(0, dias)}</strong><span>{dias === 1 ? 'dia' : 'dias'}</span></div>
        </div>
        <div className="cfg-kpis">
          <Kpi rotulo="Conteúdo" valor={`${pct(r.feitas, TOTAL_AULAS)}%`} detalhe={`${r.feitas} de ${TOTAL_AULAS} aulas${r.mediaAulas != null ? ` · ${Math.round(r.mediaAulas * 10)}% nas questões das aulas` : ''}`} p={pct(r.feitas, TOTAL_AULAS)} />
          <Kpi rotulo="Ritmo" valor={r.atraso > 0 ? `${r.atraso} ${r.atraso === 1 ? 'aula' : 'aulas'} atrás` : 'Em dia'}
            detalhe={`${r.planejadas} previstas até hoje`} p={pct(r.feitas, Math.max(1, r.planejadas))} t={r.atraso > 2 ? 'laranja' : r.atraso > 0 ? 'amarelo' : 'verde'} />
          <Kpi rotulo="Horas" valor={`${r.horas.toLocaleString('pt-BR', { maximumFractionDigits: 1 })} h`} detalhe={`de ${HORAS_PLANO} h do plano`} p={pct(r.horas, HORAS_PLANO)} />
          <Kpi rotulo="Se a prova fosse hoje" valor={`${r.proj}%`} detalhe={`≈ ${Math.round((r.proj * 60) / 100)} de 60 · meta ${META_PCT}%`} p={r.proj} t={tom(r.proj)} marca />
        </div>
      </section>

      <section className="cartao">
        <div className="cab-cartao"><h2>Por área da prova</h2><span className="suave">ordem de peso · acerto nas questões das aulas e no último simulado</span></div>
        <div className="cfg-legenda" aria-hidden="true">
          <span><i className="pt verde" />na meta (70%+)</span><span><i className="pt amarelo" />perto (50–69%)</span><span><i className="pt laranja" />abaixo de 50%</span><span><i className="pt cinza" />sem dado</span>
        </div>
        <div className="cfg-modulos">
          {r.modulos.map((m) => (
            <div key={m.n} className="cfg-mod">
              <div className="cfg-mod-nome">
                <span className="cfg-num">{m.n}</span>
                <div><strong>{m.nome}</strong><span className="suave">peso {m.peso}% · {m.feitas}/{m.aulas.length} {m.aulas.length === 1 ? 'aula' : 'aulas'}</span></div>
              </div>
              <div className="cfg-mod-barras">
                <div className="cfg-linha"><span>Conteúdo</span><div className="barra"><div style={{ width: `${pct(m.feitas, m.aulas.length)}%` }} /></div><b>{pct(m.feitas, m.aulas.length)}%</b></div>
                <div className="cfg-linha"><span>Aulas</span>
                  <div className={`barra cfg-acerto ${tom(m.nota == null ? null : m.nota * 10)}`} role="img" aria-label={m.nota == null ? 'Sem questões de aula corrigidas' : `${Math.round(m.nota * 10)}% nas questões das aulas`}>
                    <div style={{ width: `${m.nota == null ? 0 : m.nota * 10}%` }} /><i className="cfg-meta" style={{ left: `${META_PCT}%` }} />
                  </div>
                  <b className={`txt-${tom(m.nota == null ? null : m.nota * 10)}`}>{m.nota == null ? '—' : `${Math.round(m.nota * 10)}%`}</b>
                </div>
                <div className="cfg-linha"><span>Simulado</span>
                  <div className={`barra cfg-acerto ${tom(m.acerto)}`} role="img" aria-label={m.acerto == null ? 'Sem simulado' : `${m.acerto}% de acerto, meta 70%`}>
                    <div style={{ width: `${m.acerto ?? 0}%` }} /><i className="cfg-meta" style={{ left: `${META_PCT}%` }} />
                  </div>
                  <b className={`txt-${tom(m.acerto)}`}>{m.acerto == null ? '—' : `${m.acerto}%`}</b>
                </div>
              </div>
            </div>
          ))}
        </div>
      </section>

      <div className="grade-2 cfg-baixo">
        <section className="cartao">
          <div className="cab-cartao"><h2>Simulados</h2><span className="suave">acertos de 60 · linha = {META_ACERTOS}</span></div>
          <div className="cfg-sims" style={{ '--n': r.sims.length }}>
            {r.sims.map((s) => (
              <div key={s.nome} className="cfg-sim" title={s.feito ? `${s.nome}: ${s.acertos}/60` : `${s.nome}: meta ${s.meta}`}>
                <span className="barra-valor">{s.feito ? s.acertos : `meta ${s.meta}`}</span>
                <div className="cfg-sim-trilho"><em style={{ bottom: `${(META_ACERTOS / 60) * 100}%` }} aria-hidden="true" /><i className={s.feito ? tom(pct(s.acertos, 60)) : 'futuro'} style={{ height: `${pct(s.feito ? s.acertos : s.meta, 60)}%` }} /></div>
                <span className="barra-rotulo">{s.curto}<br />{dataCurta(deIso(s.data)).slice(4)}</span>
              </div>
            ))}
          </div>
          {r.ultimo && <p className="suave">Último: {r.ultimo.nome} · {r.ultimo.acertos}/60 ({pct(r.ultimo.acertos, 60)}%){r.ultimo.brancos ? ` · ${r.ultimo.brancos} em branco` : ''}. Faltam {Math.max(0, META_ACERTOS - r.ultimo.acertos)} acertos para a meta.</p>}
        </section>

        <section className="cartao">
          <div className="cab-cartao"><h2>Próximos passos</h2></div>
          {r.proximas.length === 0 ? <p className="suave">Todas as aulas do plano estão feitas. Agora é simulado e revisão.</p> : (
            <ul className="cfg-prox">
              {r.proximas.map((a) => (
                <li key={a.cod} className={a.atrasada ? 'atrasada' : ''}><b>{a.cod}</b><span>{MODULOS_CFG.find((m) => m.aulas.includes(a.cod))?.nome}</span><span className="suave">{a.atrasada ? 'atrasada' : dataCurta(deIso(a.dia))}</span></li>
              ))}
            </ul>
          )}
          <p className="suave">Prioridade: as áreas em laranja com mais peso ({r.prioridade.map((m) => m.n).join(', ') || '—'}).</p>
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
      <div className={`barra ${t ? `cfg-acerto ${t}` : ''}`}><div style={{ width: `${Math.min(100, p)}%` }} />{marca && <i className="cfg-meta" style={{ left: `${META_PCT}%` }} />}</div>
      <span className="suave cfg-det">{detalhe}</span>
    </div>
  )
}

function calcular(d) {
  const ts = tarefasCFG(d)
  const hojeIso = isoDia(hoje())
  const feitas = new Set()
  const notas = {}
  let min = 0
  for (const t of ts) {
    if (!t.feita) continue
    min += Number(t.minutos_real ?? t.minutos ?? 0)
    for (const c of codigos(t.titulo)) {
      feitas.add(c)
      if (t.feedback_nota != null) notas[c] = Number(t.feedback_nota)
    }
  }
  const ultimoSim = [...SIMULADOS_CFG].sort((a, b) => a.data.localeCompare(b.data)).at(-1)
  const modulos = MODULOS_CFG.map((m) => {
    const ns = m.aulas.map((a) => notas[a]).filter((x) => x != null)
    const pm = ultimoSim?.porModulo?.[m.n]
    return { ...m, feitas: m.aulas.filter((a) => feitas.has(a)).length, nota: ns.length ? ns.reduce((s, x) => s + x, 0) / ns.length : null, acerto: pm ? pct(pm[0], pm[1]) : null }
  })
  // projeção: acerto de cada área ponderado pelo peso na prova
  const comDado = modulos.filter((m) => m.acerto != null)
  const pesoDado = comDado.reduce((s, m) => s + m.peso, 0)
  const proj = pesoDado ? Math.round(comDado.reduce((s, m) => s + m.acerto * m.peso, 0) / pesoDado) : 0
  const planejadasAte = Object.entries(DATA_AULA).filter(([, dia]) => dia <= hojeIso).map(([c]) => c)
  const ordem = Object.entries(DATA_AULA).sort((a, b) => a[1].localeCompare(b[1]) || a[0].localeCompare(b[0]))
  const proximas = ordem.filter(([c]) => !feitas.has(c)).slice(0, 5).map(([cod, dia]) => ({ cod, dia, atrasada: dia < hojeIso }))
  const sims = [
    ...SIMULADOS_CFG.map((s) => ({ ...s, feito: true, curto: s.nome.replace(/^Diagnóstico.*$/, 'Diag.').replace('Toro ', 'T') })),
    ...SIMULADOS_PLANO.filter((p) => !SIMULADOS_CFG.some((s) => s.nome.includes(p.nome))).map((p) => ({ ...p, feito: false, curto: p.nome.replace('Toro ', 'T') })),
  ].sort((a, b) => a.data.localeCompare(b.data))
  const prioridade = modulos.filter((m) => tom(m.acerto) === 'laranja').sort((a, b) => b.peso - a.peso || a.acerto - b.acerto).slice(0, 4)
  const ns = Object.values(notas)
  return {
    mediaAulas: ns.length ? ns.reduce((a, b) => a + b, 0) / ns.length : null,
    feitas: feitas.size, planejadas: planejadasAte.length, atraso: planejadasAte.filter((c) => !feitas.has(c)).length,
    horas: min / 60, proj, modulos, sims, ultimo: ultimoSim, proximas, prioridade,
  }
}
