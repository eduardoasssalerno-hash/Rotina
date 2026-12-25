import { useRef, useState } from 'react'
import { useDados } from '../lib/dados.jsx'
import { addDias, dataCurta, dataLonga, deIso, hoje, isoDia, DIAS_CURTOS } from '../lib/util.js'
import { Botao, Field, Icone, Vazio, useToast } from '../components/ui.jsx'
import Exercicio from '../components/Exercicio.jsx'
import { metaDoDia } from '../lib/progressao.js'
import { marcarTreino } from '../lib/treinoHabito.js'
import { Cabecalho } from './Shell.jsx'

const DIFICULDADES = [{ v: 'facil', label: 'Fácil' }, { v: 'na_medida', label: 'Na medida' }, { v: 'pesado', label: 'Pesado' }]
const fmtKg = (n) => (n == null || n === '' ? '' : String(Number(n)).replace('.', ','))
const lerKg = (t) => { const n = Number(String(t || '').replace(',', '.')); return Number.isFinite(n) && n > 0 ? Math.min(1000, Math.round(n * 10) / 10) : 0 }
// "10×40 · 10×42,5 kg" quando tem carga
const fmtFeito = (v, medida, kg = []) => (kg?.some((x) => Number(x) > 0)
  ? `${v.map((n, i) => (Number(kg[i]) > 0 ? `${n}×${fmtKg(kg[i])}` : n)).join(' · ')} kg`
  : fmtSeries(v, medida))
const fmtSeries = (v, medida) => (v?.length ? v.map((n) => (medida === 'segundos' ? `${n} s` : n)).join(' · ') : '—')

// Planos de treino ativos, na ordem da tela
export const planosAtivos = (d) => (d.treino_planos || []).filter((p) => p.ativo).sort((a, b) => a.ordem - b.ordem)
const porHora = (a, b) => (a.inicio || '99').localeCompare(b.inicio || '99')
const diasTxt = (p) => [...p.dias].sort((a, b) => ((a + 6) % 7) - ((b + 6) % 7)).map((n) => DIAS_CURTOS[n]).join(', ')

export default function Treino() {
  const { d } = useDados()
  const [dia, setDia] = useState(() => hoje())
  const iso = isoDia(dia)
  const planos = planosAtivos(d)
  // cada dia tem os seus treinos, na ordem do horário (sábado: Calistenia e depois Pliometria)
  const doDia = planos.filter((p) => p.dias.includes(dia.getDay())).sort(porHora)
  // fim de semana: repor os treinos da semana (seg a sex) que ficaram sem concluir (pedido de 25/12/2026)
  const fds = dia.getDay() === 6 || dia.getDay() === 0
  const segunda = isoDia(addDias(dia, -((dia.getDay() + 6) % 7)))
  const reposicao = fds ? planos.filter((p) => p.principal && p.dias.some((n) => n >= 1 && n <= 5) && !doDia.includes(p)
    && (d.treinos.some((t) => t.dia === iso && t.plano_id === p.id)
      || !d.treinos.some((t) => t.plano_id === p.id && t.concluido && t.dia >= segunda && t.dia < iso))).sort((x, y) => x.ordem - y.ordem) : []
  const pendente = d.treinos.filter((t) => t.concluido && !t.dor && t.dia < isoDia(hoje())).sort((a, b) => b.dia.localeCompare(a.dia))[0]
  const semana = planos.filter((p) => p.dias.length).map((p) => `${p.nome}: ${diasTxt(p)}`).join(' · ')

  return (
    <div className="tela">
      <Cabecalho titulo="Treino" sub={semana || 'Treino'} />
      {pendente && <Feedback treino={pendente} />}
      <div className="navegar">
        <button type="button" className="btn-icone" onClick={() => setDia(addDias(dia, -1))} aria-label="Dia anterior"><Icone nome="voltar" /></button>
        <strong>{dataLonga(dia)}</strong>
        <button type="button" className="btn-icone" onClick={() => setDia(addDias(dia, 1))} aria-label="Próximo dia"><Icone nome="avancar" /></button>
        {iso !== isoDia(hoje()) && <button type="button" className="btn btn-sec btn-peq" onClick={() => setDia(hoje())}>Hoje</button>}
      </div>
      {!planos.length && <div className="cartao"><Vazio>Nenhum treino cadastrado.</Vazio></div>}
      {planos.length > 0 && !doDia.length && !reposicao.length && <div className="info">{fds ? 'Semana completa: nenhum treino para repor.' : 'Nenhum treino marcado para este dia.'}</div>}
      {doDia.map((p) => <TreinoDoDia key={`${iso}-${p.id}`} iso={iso} plano={p} />)}
      {reposicao.length > 0 && <div className="info">Reposição: treinos desta semana que ficaram faltando. Faça o que quiser repor hoje.</div>}
      {reposicao.map((p) => <TreinoDoDia key={`${iso}-${p.id}`} iso={iso} plano={p} reposicao />)}
      <Historico />
    </div>
  )
}

function TreinoDoDia({ iso, plano, reposicao = false }) {
  const dados = useDados()
  const { d, salvar } = dados
  const toast = useToast()
  const exercicios = d.exercicios.filter((e) => e.ativo && e.plano_id === plano.id).sort((a, b) => a.ordem - b.ordem)
  const treino = d.treinos.find((t) => t.dia === iso && t.plano_id === plano.id)
  const [aberto, setAberto] = useState(exercicios[0]?.id || null)
  const [concluindo, setConcluindo] = useState(false)
  const criando = useRef(null)

  // cria o treino do dia na primeira anotação
  async function garantirTreino() {
    if (treino) return treino
    if (!criando.current) criando.current = salvar('treinos', { dia: iso, plano_id: plano.id })
    return criando.current
  }

  async function concluir() {
    setConcluindo(true)
    const t = await garantirTreino()
    if (t) {
      const ok = await salvar('treinos', { id: t.id, concluido: !t.concluido, concluido_em: t.concluido ? null : new Date().toISOString() })
      if (ok?.concluido) toast(plano.principal ? 'Treino concluído! +10 de energia para o planeta Calistenia' : `${plano.nome}: treino concluído!`)
      // só o plano principal anda junto com o hábito Calistenia e o bloco Treino do dia
      if (ok && plano.principal) await marcarTreino(dados, iso, !!ok.concluido)
    }
    setConcluindo(false)
  }

  if (!exercicios.length) return <div className="cartao"><Vazio>Nenhum exercício cadastrado em {plano.nome}.</Vazio></div>
  const comCarga = exercicios.some((e) => e.usa_carga)

  return (
    <section className="cartao treino">
      <div className="cab-cartao">
        <h2>{plano.nome}{reposicao ? ` · reposição (${diasTxt(plano)})` : plano.inicio ? ` · ${plano.inicio.slice(0, 5)}` : ''} {treino?.concluido && <span className="tag tag-verde">Concluído</span>}</h2>
        <span className="suave">{comCarga ? 'Anote as repetições e a carga (kg) de cada série' : 'Anote quanto fez em cada série'}</span>
      </div>
      {plano.descricao && <div className="caixa caixa-atencao regras-plano"><strong>Antes de começar</strong><span>{plano.descricao}</span></div>}
      {exercicios.map((ex) => (
        <ExercicioDia key={ex.id} ex={ex} iso={iso} treino={treino} garantirTreino={garantirTreino}
          aberto={aberto === ex.id} aoAbrir={() => setAberto(aberto === ex.id ? null : ex.id)} />
      ))}
      <div className="acoes">
        <Botao carregando={concluindo} className={treino?.concluido ? 'btn btn-sec' : 'btn btn-primario btn-grande'} onClick={concluir}>
          {treino?.concluido ? 'Desfazer conclusão' : <><Icone nome="check" />Concluir treino</>}
        </Botao>
      </div>
    </section>
  )
}

function ExercicioDia({ ex, iso, treino, garantirTreino, aberto, aoAbrir }) {
  const { d, salvar } = useDados()
  const toast = useToast()
  const serie = treino ? d.treino_series.find((s) => s.treino_id === treino.id && s.exercicio_id === ex.id) : null
  // meta de hoje: vem do último treino (progressão automática)
  const meta = metaDoDia(d, ex, iso)
  const ultimo = meta.ult
  const proximo = ex.proximo_id ? d.exercicios.find((e) => e.id === ex.proximo_id) : null
  const [confirmando, setConfirmando] = useState(false)
  const [vals, setVals] = useState(() => {
    const base = serie?.valores?.length ? serie.valores.map(String) : []
    while (base.length < meta.series) base.push('')
    return base
  })
  const [cargas, setCargas] = useState(() => {
    const base = (serie?.cargas || []).map(fmtKg)
    while (base.length < vals.length || base.length < meta.series) base.push('')
    return base
  })
  const [nota, setNota] = useState(serie?.nota || '')
  const unidade = ex.medida === 'segundos' ? 's' : 'rep.'
  const metaTxt = ex.usa_carga && meta.cargas.length
    ? fmtFeito(meta.valores, ex.medida, meta.cargas)
    : `${fmtSeries(meta.valores, ex.medida)}${ex.medida === 'reps' ? ' rep.' : ''}`

  // troca este exercício pelo do próximo nível (no mesmo lugar do treino)
  async function subirNivel() {
    if (!proximo) return
    const a = await salvar('exercicios', { id: proximo.id, ativo: true, ordem: ex.ordem, plano_id: ex.plano_id })
    const b = a && await salvar('exercicios', { id: ex.id, ativo: false })
    if (a && b) toast(`Subiu de nível: agora é ${proximo.nome}!`)
    setConfirmando(false)
  }
  const feitas = vals.filter((v) => Number(v) > 0).length

  async function gravar(novos = vals, novaNota = nota, novasCargas = cargas) {
    // séries com repetições; a carga fica na mesma posição
    const pares = novos.map((v, i) => [Math.max(0, Math.min(999, Math.round(Number(v) || 0))), lerKg(novasCargas[i])]).filter(([r]) => r > 0)
    const valores = pares.map(([r]) => r)
    const kg = ex.usa_carga ? pares.map(([, c]) => c) : []
    const t = await garantirTreino()
    if (!t) return
    const atual = d.treino_series.find((s) => s.treino_id === t.id && s.exercicio_id === ex.id)
    if (atual && atual.valores.join() === valores.join() && (atual.cargas || []).map(Number).join() === kg.join() && (atual.nota || '') === novaNota.trim()) return
    await salvar('treino_series', atual
      ? { id: atual.id, valores, cargas: kg, nota: novaNota.trim() || null }
      : { treino_id: t.id, exercicio_id: ex.id, valores, cargas: kg, nota: novaNota.trim() || null })
  }

  function mudar(i, v) {
    setVals((x) => x.map((y, j) => (j === i ? v.replace(/\D/g, '').slice(0, 3) : y)))
  }
  function mudarCarga(i, v) {
    const limpo = v.replace('.', ',').replace(/[^\d,]/g, '').replace(/,(?=.*,)/g, '').slice(0, 6)
    setCargas((x) => { const n = [...x]; while (n.length <= i) n.push(''); n[i] = limpo; return n })
  }

  return (
    <div className={`exercicio ${aberto ? 'aberto' : ''}`}>
      <button type="button" className="exercicio-cab" onClick={aoAbrir} aria-expanded={aberto}>
        {!aberto && <Exercicio desenho={ex.desenho} nome={ex.nome} largura={72} />}
        <span className="exercicio-nome">
          <strong>{ex.nome}</strong>
          <span className="suave">{ex.foco ? `${ex.foco} · ` : ''}Meta de hoje: {metaTxt}</span>
        </span>
        {meta.pronto ? <span className="tag tag-nivel">Subir de nível</span>
          : <span className={`tag ${feitas >= meta.series ? 'tag-verde' : ''}`}>{feitas}/{meta.series} séries</span>}
      </button>
      {aberto && (
        <div className="exercicio-corpo">
          <div className="exercicio-desenho"><Exercicio desenho={ex.desenho} nome={ex.nome} largura={210} /></div>
          <div className="exercicio-campos">
            <div className="series" role="group" aria-label={`Séries de ${ex.nome}`}>
              {vals.map((v, i) => (
                <label key={i} className="serie">
                  <span>Série {i + 1}</span>
                  <input type="text" inputMode="numeric" value={v} placeholder={String(meta.valores[i] ?? meta.valores[meta.valores.length - 1])}
                    onChange={(e) => mudar(i, e.target.value)} onBlur={() => gravar()} aria-label={`Série ${i + 1}, ${unidade}`} />
                  <span className="suave">{unidade}</span>
                  {ex.usa_carga && <>
                    <input type="text" inputMode="decimal" className="input-carga" value={cargas[i] || ''} placeholder={meta.cargas[i] != null ? fmtKg(meta.cargas[i]) : 'kg'}
                      onChange={(e) => mudarCarga(i, e.target.value)} onBlur={() => gravar()} aria-label={`Série ${i + 1}, carga em kg`} />
                    <span className="suave">kg</span>
                  </>}
                </label>
              ))}
              <div className="series-botoes">
                {vals.length < 10 && <button type="button" className="btn btn-sec btn-peq" onClick={() => setVals([...vals, ''])}>+ série</button>}
                {vals.length > 1 && <button type="button" className="btn btn-sec btn-peq" onClick={() => { const n = vals.slice(0, -1); const c = cargas.slice(0, n.length); setVals(n); setCargas(c); gravar(n, nota, c) }}>− série</button>}
              </div>
            </div>
            <div className="caixas-ex">
              {meta.pronto && proximo && (
                <div className="caixa caixa-nivel">
                  <strong>Pronto para subir de nível</strong>
                  <span>Você fez {ex.faixa_max}{ex.medida === 'segundos' ? ' s' : ''} em todas as séries. O próximo nível é <b>{proximo.nome}</b>: ele entra no lugar deste exercício a partir de agora.</span>
                  {confirmando
                    ? <span className="linha-botoes"><button type="button" className="btn btn-primario btn-peq" onClick={subirNivel}>Confirmar troca</button><button type="button" className="btn btn-sec btn-peq" onClick={() => setConfirmando(false)}>Agora não</button></span>
                    : <span className="linha-botoes"><button type="button" className="btn btn-primario btn-peq" onClick={() => setConfirmando(true)}>Subir para {proximo.nome}</button></span>}
                </div>
              )}
              {meta.subiuCarga && <div className="caixa caixa-nivel"><strong>A carga sobe hoje</strong><span>Você completou {ex.faixa_max} repetições em todas as séries. Hoje: {fmtKg(meta.cargas[0])} kg, começando com {ex.faixa_min ?? meta.valores[0]} repetições.</span></div>}
              {ex.faixa_max != null && <div className="caixa"><strong>Progressão</strong><span>Faixa de {ex.faixa_min ?? 1} a {ex.faixa_max}{ex.medida === 'segundos' ? ' s' : ' repetições'}.{ex.usa_carga ? ` Fez ${ex.faixa_max} em todas as séries? A carga sobe ${fmtKg(ex.passo_kg)} kg.` : ''}{proximo && !meta.pronto ? ` Próximo nível: ${proximo.nome}, ao chegar em ${ex.faixa_max}${ex.medida === 'segundos' ? ' s' : ''} em todas as séries.` : ''}</span></div>}
              <div className="caixa"><strong>Último treino</strong><span>{ultimo ? `${dataCurta(deIso(ultimo.dia))}: ${fmtFeito(ultimo.valores, ex.medida, ultimo.cargas)}` : 'Primeiro registro'}</span></div>
              {ex.como_fazer && <div className="caixa"><strong>Como fazer</strong><span>{ex.como_fazer}</span></div>}
              {ex.dica && <div className="caixa caixa-dica"><strong>Dica para hoje</strong><span>{ex.dica}</span></div>}
            </div>
            <Field label="Como foi (opcional)">
              <textarea rows={2} maxLength={600} value={nota} onChange={(e) => setNota(e.target.value)} onBlur={() => gravar(vals, nota)}
                placeholder={ex.usa_carga ? 'Ex.: joelho esquerdo 2 de 10 na última série' : 'Ex.: tremeu na última série, sentiu mais o tríceps'} />
            </Field>
          </div>
        </div>
      )}
    </div>
  )
}

// Feedback do dia seguinte: dor muscular, dificuldade e comentário
function Feedback({ treino }) {
  const { d, salvar } = useDados()
  const plano = (d.treino_planos || []).find((p) => p.id === treino.plano_id)
  const toast = useToast()
  const [dor, setDor] = useState(treino.dor || null)
  const [dif, setDif] = useState(treino.dificuldade || null)
  const [com, setCom] = useState(treino.comentario || '')
  const [salvando, setSalvando] = useState(false)

  async function enviar() {
    setSalvando(true)
    const ok = await salvar('treinos', { id: treino.id, dor, dificuldade: dif, comentario: com.trim() || null })
    setSalvando(false)
    if (ok) toast('Feedback salvo. O Claude usa isso para sugerir o próximo treino.')
  }

  return (
    <section className="cartao cartao-destaque">
      <div className="cab-cartao"><h2>Como você ficou depois do treino{plano && !plano.principal ? ` de ${plano.nome}` : ''} de {dataCurta(deIso(treino.dia))}?</h2></div>
      <div className="campo">
        <span className="campo-rotulo">Dor muscular (1 = nenhuma, 5 = muita)</span>
        <div className="chips">
          {[1, 2, 3, 4, 5].map((n) => <button key={n} type="button" className={`chip ${dor === n ? 'ativo' : ''}`} aria-pressed={dor === n} onClick={() => setDor(n)}>{n}</button>)}
        </div>
      </div>
      <div className="campo">
        <span className="campo-rotulo">Dificuldade do treino</span>
        <div className="chips">
          {DIFICULDADES.map((o) => <button key={o.v} type="button" className={`chip ${dif === o.v ? 'ativo' : ''}`} aria-pressed={dif === o.v} onClick={() => setDif(o.v)}>{o.label}</button>)}
        </div>
      </div>
      <Field label="Comentário (opcional)">
        <textarea rows={2} maxLength={1000} value={com} onChange={(e) => setCom(e.target.value)} placeholder="Onde doeu, se o joelho inchou, o que ficou difícil…" />
      </Field>
      <div className="acoes"><Botao carregando={salvando} disabled={!dor || !dif} onClick={enviar}>Salvar feedback</Botao></div>
    </section>
  )
}

function Historico() {
  const { d } = useDados()
  const lista = d.treinos.filter((t) => t.concluido).sort((a, b) => b.dia.localeCompare(a.dia)).slice(0, 8)
  if (!lista.length) return null
  const nomes = { facil: 'fácil', na_medida: 'na medida', pesado: 'pesado' }
  return (
    <section className="cartao">
      <div className="cab-cartao"><h2>Treinos anteriores</h2><span className="suave">{d.treinos.filter((t) => t.concluido).length} concluídos</span></div>
      <ul className="historico">
        {lista.map((t) => {
          const series = d.treino_series.filter((s) => s.treino_id === t.id)
          const plano = (d.treino_planos || []).find((p) => p.id === t.plano_id)
          return (
            <li key={t.id}>
              <strong>{dataCurta(deIso(t.dia))}</strong>
              <span>{plano?.nome || 'Treino'}</span>
              <span className="suave">{series.length} exercícios{t.dor ? ` · dor ${t.dor}` : ''}{t.dificuldade ? ` · ${nomes[t.dificuldade]}` : ''}</span>
              {t.comentario && <span className="suave">“{t.comentario}”</span>}
            </li>
          )
        })}
      </ul>
    </section>
  )
}
