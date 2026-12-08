import { useEffect, useRef, useState } from 'react'
import { useDados } from '../lib/dados.jsx'
import { LETRAS, proximoEstado } from '../lib/revisao.js'
import { Icone } from './ui.jsx'

// Popup da revisão espaçada: um cartão por vez, com folha de rascunho (some ao trocar de cartão).
// A fila é congelada ao abrir, para o cartão respondido não sumir da tela no meio.
export default function Revisao({ fila: filaInicial, aoFechar }) {
  const { salvar } = useDados()
  const [fila] = useState(filaInicial)
  const [i, setI] = useState(0)
  const [virado, setVirado] = useState(false)
  const [escolha, setEscolha] = useState(null)
  const [rascunho, setRascunho] = useState(false)
  const [placar, setPlacar] = useState({ ok: 0, erro: 0 })
  const caixa = useRef(null)
  const card = fila[i]
  const fim = i >= fila.length

  useEffect(() => {
    caixa.current?.focus()
    const tecla = (e) => { if (e.key === 'Escape') aoFechar() }
    document.addEventListener('keydown', tecla)
    document.body.classList.add('sem-rolagem')
    return () => { document.removeEventListener('keydown', tecla); document.body.classList.remove('sem-rolagem') }
  }, [aoFechar])

  function registrar(resultado) {
    const errou = resultado === 'errei' || resultado === false
    salvar('flashcards', proximoEstado(card, resultado))
    setPlacar((p) => ({ ok: p.ok + (errou ? 0 : 1), erro: p.erro + (errou ? 1 : 0) }))
  }
  function proximo() { setI((x) => x + 1); setVirado(false); setEscolha(null); setRascunho(false) }
  function escolher(k) {
    if (escolha != null) return
    setEscolha(k)
    registrar(k === card.correta)
  }
  function avaliar(r) { registrar(r); proximo() }

  return (
    <div className="veu veu-revisao">
      <div className="revisao" role="dialog" aria-modal="true" aria-label="Revisão espaçada" tabIndex={-1} ref={caixa}>
        <div className="revisao-topo">
          <div>
            <strong>Revisão de hoje</strong>
            <span className="suave">{fim ? 'Concluída' : `Cartão ${i + 1} de ${fila.length}${card.fonte ? ` · ${card.fonte}` : ''}`}</span>
          </div>
          <button type="button" className="btn-icone" onClick={aoFechar} aria-label="Fechar a revisão"><Icone nome="fechar" /></button>
        </div>
        <div className="revisao-progresso" aria-hidden="true"><i style={{ width: `${(100 * Math.min(i, fila.length)) / Math.max(1, fila.length)}%` }} /></div>

        {fim ? (
          <div className="revisao-fim">
            <Icone nome="check" tamanho={40} />
            <h2>Revisão feita</h2>
            <p>{placar.ok} {placar.ok === 1 ? 'acerto' : 'acertos'} · {placar.erro} para rever amanhã</p>
            <p className="suave">Os que você lembrou voltam mais tarde (3, 7, 21 dias…); os que esqueceu voltam amanhã.</p>
            <button type="button" className="btn btn-primario" onClick={aoFechar}>Fechar</button>
          </div>
        ) : (
          <div className="revisao-corpo">
            <div className={`revisao-cartao ${card.origem === 'erro' ? 'de-erro' : ''}`}>
              <span className="revisao-tag">{card.origem === 'erro' ? 'Questão que você errou' : `Aula ${card.aula || ''}`}</span>
              <p className="revisao-frente">{card.frente}</p>

              {card.tipo === 'multipla' ? (
                <div className="revisao-alts">
                  {(card.alternativas || []).map((alt, k) => {
                    const est = escolha == null ? '' : k === card.correta ? 'certa' : k === escolha ? 'errada' : 'apagada'
                    return (
                      <button key={k} type="button" className={`revisao-alt ${est}`} disabled={escolha != null} onClick={() => escolher(k)}>
                        <b>{LETRAS[k]}</b><span>{alt}</span>
                      </button>
                    )
                  })}
                  {escolha != null && (
                    <div className={`revisao-resposta ${escolha === card.correta ? 'ok' : 'nao'}`}>
                      <strong>{escolha === card.correta ? 'Acertou!' : `A certa é a ${LETRAS[card.correta]}.`}</strong>
                      {card.explicacao && <p>{card.explicacao}</p>}
                    </div>
                  )}
                </div>
              ) : virado ? (
                <div className="revisao-resposta">
                  <p className="revisao-verso">{card.verso}</p>
                </div>
              ) : null}
            </div>

            <div className="revisao-acoes">
              <button type="button" className={`btn btn-sec ${rascunho ? 'ativo' : ''}`} aria-pressed={rascunho} onClick={() => setRascunho((r) => !r)}>
                <Icone nome="editar" tamanho={18} />{rascunho ? 'Fechar rascunho' : 'Rascunho'}
              </button>
              <span className="revisao-espaco" />
              {card.tipo === 'multipla'
                ? escolha != null && <button type="button" className="btn btn-primario" onClick={proximo}>Próximo</button>
                : !virado
                  ? <button type="button" className="btn btn-primario" onClick={() => setVirado(true)}>Mostrar resposta</button>
                  : (
                    <div className="revisao-notas">
                      <button type="button" className="btn nota-errei" onClick={() => avaliar('errei')}>Não lembrei<small>amanhã</small></button>
                      <button type="button" className="btn nota-dificil" onClick={() => avaliar('dificil')}>Com esforço<small>mesmo intervalo</small></button>
                      <button type="button" className="btn nota-facil" onClick={() => avaliar('facil')}>Lembrei fácil<small>mais tarde</small></button>
                    </div>
                  )}
            </div>
            {rascunho && <Rascunho key={card.id} />}
          </div>
        )}
      </div>
    </div>
  )
}

// Folha em branco para escrever com a caneta ou o dedo (não é salva)
const CORES = [['#1B1F2A', 'Preta'], ['#1F5FBF', 'Azul'], ['#C0392B', 'Vermelha']]
function Rascunho() {
  const tela = useRef(null)
  const [cor, setCor] = useState(CORES[0][0])
  const [borracha, setBorracha] = useState(false)
  const traco = useRef(null)
  const usouCaneta = useRef(false) // com a S Pen, o toque da mão é ignorado

  useEffect(() => {
    const cv = tela.current
    const ajustar = () => {
      const r = cv.getBoundingClientRect(); const dpr = window.devicePixelRatio || 1
      const img = cv.width ? cv.toDataURL() : null
      cv.width = r.width * dpr; cv.height = r.height * dpr
      const ctx = cv.getContext('2d'); ctx.scale(dpr, dpr); ctx.lineCap = 'round'; ctx.lineJoin = 'round'
      if (img) { const im = new Image(); im.onload = () => ctx.drawImage(im, 0, 0, r.width, r.height); im.src = img }
    }
    ajustar()
    window.addEventListener('resize', ajustar)
    return () => window.removeEventListener('resize', ajustar)
  }, [])

  const ponto = (e) => { const r = tela.current.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top] }
  function desenhar(e) {
    const ctx = tela.current.getContext('2d')
    const eventos = e.nativeEvent.getCoalescedEvents ? e.nativeEvent.getCoalescedEvents() : [e.nativeEvent]
    for (const ev of eventos.length ? eventos : [e.nativeEvent]) {
      const [x, y] = ponto(ev)
      const [px, py] = traco.current
      const pressao = ev.pointerType === 'pen' && ev.pressure > 0 ? ev.pressure : 0.5
      ctx.globalCompositeOperation = borracha ? 'destination-out' : 'source-over'
      ctx.strokeStyle = cor
      ctx.lineWidth = borracha ? 22 : 1.2 + pressao * 2.6
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(x, y); ctx.stroke()
      traco.current = [x, y]
    }
  }
  function limpar() { const cv = tela.current; cv.getContext('2d').clearRect(0, 0, cv.width, cv.height) }

  return (
    <div className="rascunho">
      <div className="rascunho-ferramentas" role="toolbar" aria-label="Ferramentas do rascunho">
        {CORES.map(([c, nome]) => (
          <button key={c} type="button" className={`rascunho-cor ${!borracha && cor === c ? 'sel' : ''}`} style={{ '--c': c }} aria-label={`Caneta ${nome.toLowerCase()}`} aria-pressed={!borracha && cor === c}
            onClick={() => { setCor(c); setBorracha(false) }} />
        ))}
        <button type="button" className={`btn btn-sec btn-peq ${borracha ? 'ativo' : ''}`} aria-pressed={borracha} onClick={() => setBorracha((b) => !b)}>Borracha</button>
        <button type="button" className="btn btn-sec btn-peq" onClick={limpar}>Limpar</button>
        <span className="suave">rascunho: some ao trocar de cartão</span>
      </div>
      <canvas ref={tela} className="rascunho-folha" aria-label="Folha de rascunho"
        onPointerDown={(e) => {
          if (e.pointerType === 'pen') usouCaneta.current = true
          else if (e.pointerType === 'touch' && usouCaneta.current) return
          e.currentTarget.setPointerCapture(e.pointerId); traco.current = ponto(e); desenhar(e)
        }}
        onPointerMove={(e) => { if (traco.current && !(e.pointerType === 'touch' && usouCaneta.current)) desenhar(e) }}
        onPointerUp={() => { traco.current = null }} onPointerCancel={() => { traco.current = null }} />
    </div>
  )
}
