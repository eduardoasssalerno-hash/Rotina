// Mês financeiro do Eduardo (pedido de 07/12/2026): começa no 5º dia útil, quando cai o salário do estágio,
// e vai até a véspera do 5º dia útil do mês seguinte. Dia útil = segunda a sexta, sem feriado nacional
// (os dias de salário de set, out e nov/2026 batem com essa conta). Se o salário (categoria Estágio)
// cair antes do 5º dia útil, o mês começa no dia em que caiu.
import { addDias, isoDia, pad } from './util.js'

// Perfil financeiro (conta da mãe): o mês é o do calendário, do dia 1 ao último dia
let calendario = false
export function usarMesCalendario(sim) { calendario = !!sim }
export const mesCalendario = () => calendario

function pascoa(ano) {
  const a = ano % 19, b = Math.floor(ano / 100), c = ano % 100, d = Math.floor(b / 4), e = b % 4
  const f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30
  const i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451)
  const mes = Math.floor((h + l - 7 * m + 114) / 31), dia = ((h + l - 7 * m + 114) % 31) + 1
  return new Date(ano, mes - 1, dia)
}

const cacheFeriados = {}
export function feriados(ano) {
  if (cacheFeriados[ano]) return cacheFeriados[ano]
  const p = pascoa(ano)
  const s = new Set(['01-01', '04-21', '05-01', '09-07', '10-12', '11-02', '11-15', '11-20', '12-25'].map((x) => `${ano}-${x}`))
  // Carnaval (seg e ter), Sexta-feira Santa e Corpus Christi: os bancos não abrem
  for (const n of [-48, -47, -2, 60]) s.add(isoDia(addDias(p, n)))
  cacheFeriados[ano] = s
  return s
}

export const diaUtil = (d) => d.getDay() !== 0 && d.getDay() !== 6 && !feriados(d.getFullYear()).has(isoDia(d))

export function quintoDiaUtil(ano, mes0) {
  let d = new Date(ano, mes0, 1), n = 0
  for (;;) {
    if (diaUtil(d)) n += 1
    if (n === 5) return d
    d = addDias(d, 1)
  }
}

// Início do mês financeiro (ano, mês 0–11), adiantado se o salário caiu antes
function inicioCiclo(ano, mes0, salarios) {
  const q = isoDia(quintoDiaUtil(ano, mes0))
  const pref = `${ano}-${pad(mes0 + 1)}-`
  const antes = salarios.filter((s) => s.startsWith(pref) && s < q).sort()[0]
  return antes || q
}

// Dias de salário: entradas da categoria Estágio
export const diasSalario = (d) => {
  const ids = new Set(d.categorias.filter((c) => /est[aá]gio|sal[aá]rio/i.test(c.nome)).map((c) => c.id))
  return d.lancamentos.filter((l) => l.tipo === 'entrada' && !l.grupo && ids.has(l.categoria_id)).map((l) => l.dia)
}

// Mês financeiro com nome do mês (chave "2026-12"): { k, inicio, fim } em ISO (fim incluso)
export function ciclo(k, salarios = []) {
  const [a, m] = k.split('-').map(Number)
  if (calendario) return { k, inicio: `${k}-01`, fim: isoDia(new Date(a, m, 0)) }
  const inicio = inicioCiclo(a, m - 1, salarios)
  const prox = new Date(a, m, 1)
  const fim = isoDia(addDias(new Date(`${inicioCiclo(prox.getFullYear(), prox.getMonth(), salarios)}T12:00:00`), -1))
  return { k, inicio, fim }
}

// Chave do mês financeiro de uma data
export function chaveCiclo(data, salarios = []) {
  const iso = isoDia(data)
  const k = `${data.getFullYear()}-${pad(data.getMonth() + 1)}`
  if (calendario || iso >= ciclo(k, salarios).inicio) return k
  const ant = new Date(data.getFullYear(), data.getMonth() - 1, 1)
  return `${ant.getFullYear()}-${pad(ant.getMonth() + 1)}`
}

// Quantos dias do ciclo já passaram (1 = primeiro dia)
export const diaDoCiclo = (c, data) => Math.round((new Date(`${isoDia(data)}T12:00:00`) - new Date(`${c.inicio}T12:00:00`)) / 86400000) + 1
export const dentro = (c, dia) => dia >= c.inicio && dia <= c.fim
