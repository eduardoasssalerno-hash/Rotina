// Revisão espaçada (cartões da tabela flashcards), pela curva do esquecimento de Ebbinghaus:
// cada vez que lembra, o cartão volta mais tarde; esqueceu, volta amanhã.
import { addDias, deIso, hoje, isoDia } from './util.js'

export const INTERVALOS = [1, 3, 7, 21, 45, 90] // dias até a próxima revisão, por etapa
export const LIMITE_DIA = 20

// Dia em que cada aula (A01…A43) foi marcada como feita, pelas tarefas com o código no título
export function aulasFeitas(d) {
  const m = {}
  for (const t of d.tarefas) {
    if (!t.feita) continue
    const dia = (t.feita_em || '').slice(0, 10) || t.dia
    if (!dia) continue
    for (const c of String(t.titulo || '').match(/\bA\d{2}\b/g) || []) if (!m[c] || dia < m[c]) m[c] = dia
  }
  return m
}

// Quando o cartão vence (ISO) ou null se ainda está bloqueado (aula não feita)
export function vencimento(card, feitas) {
  if (!card.ativo) return null
  if (card.proxima) return card.proxima
  if (card.origem === 'aula' && card.aula && feitas[card.aula]) return isoDia(addDias(deIso(feitas[card.aula]), 1))
  return null
}

export function filaDoDia(d) {
  const iso = isoDia(hoje())
  const feitas = aulasFeitas(d)
  const cards = d.flashcards || []
  const vencidos = cards.map((c) => ({ c, v: vencimento(c, feitas) }))
    .filter((x) => x.v && x.v <= iso && x.c.ultima !== iso)
    .sort((a, b) => a.v.localeCompare(b.v) || (b.c.origem === 'erro') - (a.c.origem === 'erro') || b.c.erros - a.c.erros || (a.c.aula || '').localeCompare(b.c.aula || '') || a.c.ordem - b.c.ordem)
  const revisadosHoje = cards.filter((c) => c.ultima === iso).length
  const vagas = Math.max(0, LIMITE_DIA - revisadosHoje)
  const amanha = isoDia(addDias(hoje(), 1))
  return {
    fila: vencidos.slice(0, vagas).map((x) => x.c),
    pendentes: vencidos.length,
    revisadosHoje,
    amanha: cards.filter((c) => vencimento(c, feitas) === amanha).length + Math.max(0, vencidos.length - vagas),
    bloqueados: cards.filter((c) => c.ativo && !vencimento(c, feitas)).length,
    total: cards.filter((c) => c.ativo).length,
  }
}

// Resultado da revisão: 'errei' | 'dificil' | 'facil' (frente e verso) ou acertou true/false (múltipla escolha)
export function proximoEstado(card, resultado) {
  const iso = isoDia(hoje())
  const e = card.etapa || 0
  let etapa
  if (resultado === 'errei' || resultado === false) etapa = 0
  else if (resultado === 'dificil') etapa = e
  else etapa = Math.min(e + 1, INTERVALOS.length - 1)
  const errou = resultado === 'errei' || resultado === false
  return {
    id: card.id, etapa, ultima: iso, proxima: isoDia(addDias(hoje(), INTERVALOS[etapa])),
    acertos: card.acertos + (errou ? 0 : 1), erros: card.erros + (errou ? 1 : 0),
  }
}

export const LETRAS = ['A', 'B', 'C', 'D', 'E', 'F']
