// Plano da certificação CFG (ANBIMA): módulos, aulas e resultados dos simulados.
// O progresso das aulas e as horas vêm das tarefas do app (títulos "CFG · Aula A01…" marcadas como feitas).
// Os simulados são registrados aqui pelo Claude a cada correção (data, acertos e acertos por módulo).

export const PROVA_CFG = '2027-02-04'
export const HORAS_PLANO = 120
export const META_ACERTOS = 42 // de 60 (70%)

// Módulos em ordem de peso na prova, com as aulas de cada um
export const MODULOS_CFG = [
  { n: '05', nome: 'Mercados e Instrumentos', peso: 15, aulas: ['A08', 'A09', 'A10', 'A11', 'A12', 'A13', 'A14', 'A15', 'A16', 'A17', 'A18', 'A19', 'A20'] },
  { n: '09', nome: 'Alocação de Ativos', peso: 15, aulas: ['A33', 'A34'] },
  { n: '01', nome: 'Métodos Quantitativos', peso: 10, aulas: ['A04', 'A05', 'A06', 'A07'] },
  { n: '06', nome: 'Teoria de Carteiras', peso: 10, aulas: ['A21', 'A22', 'A23', 'A24', 'A25'] },
  { n: '11', nome: 'Ética e Autorregulação', peso: 10, aulas: ['A41', 'A42', 'A43'] },
  { n: '12', nome: 'Legislação e Regulação', peso: 10, aulas: ['A36', 'A37', 'A38', 'A39', 'A40'] },
  { n: '02', nome: 'Economia', peso: 5, aulas: ['A01', 'A02', 'A03'] },
  { n: '03', nome: 'Relatórios Financeiros', peso: 5, aulas: ['A26', 'A27'] },
  { n: '04', nome: 'Finanças Corporativas', peso: 5, aulas: ['A28', 'A29'] },
  { n: '07', nome: 'Finanças Comportamentais', peso: 5, aulas: ['A30'] },
  { n: '08', nome: 'Política de Investimento', peso: 5, aulas: ['A31', 'A32'] },
  { n: '10', nome: 'Novas Tecnologias', peso: 5, aulas: ['A35'] },
]

// Data planejada de cada aula (plano v2), para saber se está em dia
const SEMANAS = [
  ['2026-12-07', ['A01', 'A02']], ['2026-12-08', ['A03', 'A04']], ['2026-12-09', ['A05', 'A06']], ['2026-12-10', ['A07', 'A08']],
  ['2026-12-11', ['A09']], ['2026-12-12', ['A10']],
  ['2026-12-14', ['A11']], ['2026-12-15', ['A12']], ['2026-12-16', ['A13']], ['2026-12-17', ['A14']], ['2026-12-18', ['A15']], ['2026-12-19', ['A16']],
  ['2026-12-21', ['A17']], ['2026-12-22', ['A18']], ['2026-12-23', ['A19']], ['2026-12-26', ['A20']],
  ['2026-12-28', ['A21', 'A22']], ['2026-12-29', ['A23']], ['2026-12-30', ['A24']], ['2027-01-02', ['A25', 'A26']],
  ['2027-01-04', ['A27']], ['2027-01-05', ['A28']], ['2027-01-06', ['A29']], ['2027-01-07', ['A30', 'A31']], ['2027-01-08', ['A32', 'A33']], ['2027-01-09', ['A34']],
  ['2027-01-11', ['A35', 'A36']], ['2027-01-12', ['A37']], ['2027-01-13', ['A38']], ['2027-01-14', ['A39']], ['2027-01-15', ['A40']], ['2027-01-16', ['A41', 'A42']],
  ['2027-01-18', ['A43']],
]
export const DATA_AULA = Object.fromEntries(SEMANAS.flatMap(([dia, aulas]) => aulas.map((a) => [a, dia])))
export const TOTAL_AULAS = Object.keys(DATA_AULA).length

// Simulados completos (60 questões). porModulo: { módulo: [acertos, questões] }. brancos: questões deixadas em branco.
export const SIMULADOS_CFG = [
  {
    nome: 'Diagnóstico (Toro 01)', data: '2026-12-04', acertos: 18, total: 60, brancos: 15, chutesCertos: 1,
    porModulo: { '01': [3, 6], '02': [3, 3], '03': [0, 3], '04': [2, 3], '05': [1, 10], '06': [2, 4], '07': [0, 3], '08': [2, 4], '09': [4, 10], '10': [0, 3], '11': [1, 6], '12': [0, 5] },
  },
]
// Próximos simulados do plano (aparecem como “a fazer”)
export const SIMULADOS_PLANO = [
  { nome: 'Toro 02', data: '2027-01-23', meta: 40 }, { nome: 'Toro 03', data: '2027-01-27', meta: 42 },
  { nome: 'Toro 04', data: '2027-01-30', meta: 44 }, { nome: 'Toro 05', data: '2027-02-01', meta: 46 },
]
