// Progressão automática dos exercícios (pedido do Eduardo em 28/11/2026)
// - Sem carga: a meta de hoje é o que foi feito da última vez + passo (1 repetição ou 5 s), até o topo da faixa.
//   Chegou ao topo em todas as séries e existe um próximo nível: "pronto para subir de nível".
// - Com carga: completou o topo da faixa em todas as séries → a carga sobe (passo_kg) e as repetições
//   voltam para o começo da faixa.
// - Treino marcado como "pesado" no feedback: a meta não sobe.

export const passoDe = (ex) => Number(ex.passo) || (ex.medida === 'segundos' ? 5 : 1)

// Último registro deste exercício antes do dia (com o treino, para ver o feedback)
export function ultimoRegistro(d, ex, iso) {
  const anteriores = d.treinos.filter((t) => t.dia < iso).sort((a, b) => b.dia.localeCompare(a.dia))
  for (const t of anteriores) {
    const s = d.treino_series.find((x) => x.treino_id === t.id && x.exercicio_id === ex.id && x.valores.length)
    if (s) return { dia: t.dia, valores: s.valores, cargas: s.cargas || [], treino: t }
  }
  return null
}

export function metaDoDia(d, ex, iso) {
  const ult = ultimoRegistro(d, ex, iso)
  const n = Math.max(1, ex.alvo.length)
  const base = { series: n, valores: ex.alvo, cargas: [], subiuCarga: false, pronto: false, ult }
  const kgUlt = Number((ult?.cargas || []).find((c) => Number(c) > 0) || 0)
  if (ex.usa_carga && kgUlt > 0) base.cargas = Array(n).fill(kgUlt)
  if (!ult || ex.faixa_max == null) return base

  const max = ex.faixa_max
  const min = ex.faixa_min ?? 1
  const passo = passoDe(ex)
  const pesado = ult.treino?.dificuldade === 'pesado'
  const feitos = Array.from({ length: n }, (_, i) => Number(ult.valores[i] ?? 0))
  const completo = feitos.every((v) => v >= max)
  const sobe = (v) => (pesado ? Math.min(max, Math.max(min, v)) : Math.min(max, Math.max(min, v + passo)))

  if (ex.usa_carga && kgUlt > 0) {
    if (completo && !pesado) {
      const novo = Math.round((kgUlt + Number(ex.passo_kg || 2.5)) * 10) / 10
      return { ...base, valores: Array(n).fill(min), cargas: Array(n).fill(novo), subiuCarga: true }
    }
    return { ...base, valores: feitos.map(sobe) }
  }
  return { ...base, valores: feitos.map(sobe), pronto: completo && !!ex.proximo_id }
}
