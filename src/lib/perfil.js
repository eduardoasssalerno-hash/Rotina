import { useSessao } from './sessao.jsx'

// Perfis do app (29/12/2026):
// - "completo": o Eduardo (rotina, estudos, treino e dinheiro com o AP);
// - "financeiro": a conta da mãe dele. Só Dinheiro (gastos e investimentos), Metas → Dinheiro e Ajustes,
//   sem o AP e com o mês do calendário.
// O perfil fica em app_metadata, que só o Supabase muda (a pessoa não consegue trocar sozinha).
// Os dados de cada conta já são separados pelo RLS: isto só decide quais telas aparecem.
export const perfilDe = (user) => (user?.app_metadata?.perfil === 'financeiro' ? 'financeiro' : 'completo')
export function useFinanceiro() {
  const { user } = useSessao()
  return perfilDe(user) === 'financeiro'
}
