// 3S Rotina: o Eduardo cria, pelo próprio site, as contas da família (ex.: a da mãe, com o perfil financeiro).
// - Só a conta do Eduardo pode chamar esta função (confere o login de quem chamou).
// - Criar usuário exige a chave secreta: ela NÃO está no código. O Supabase entrega sozinho a
//   SUPABASE_SERVICE_ROLE_KEY para as Edge Functions, e ela nunca sai daqui.
import { createClient } from 'npm:@supabase/supabase-js@2'

const ADMIN_ID = '3e42987e-e59c-4b9f-a544-166b4ea9b54b' // conta do Eduardo
const PERFIS = ['financeiro']
const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
}
const json = (corpo: unknown, status = 200) =>
  new Response(JSON.stringify(corpo), { status, headers: { ...CORS, 'Content-Type': 'application/json' } })

// categorias iniciais (as mesmas do Eduardo; nas entradas, Pró-labore no lugar de Estágio)
const CATEGORIAS: [string, string, string, number][] = [
  ['Alimentação', 'gasto', '#2A78D6', 1], ['Casa', 'gasto', '#EB6834', 2], ['Saúde', 'gasto', '#1BAF7A', 3],
  ['Transporte', 'gasto', '#EDA100', 4], ['Educação', 'gasto', '#6250D6', 5], ['Lazer', 'gasto', '#E87BA4', 6],
  ['Roupas e cuidados', 'gasto', '#E34948', 7], ['Igreja', 'gasto', '#008300', 8], ['Esporte', 'gasto', '#0A2240', 9],
  ['Outros gastos', 'gasto', '#8A96A3', 10], ['Pró-labore', 'entrada', '#15703A', 1], ['Rendimentos', 'entrada', '#1BAF7A', 2],
  ['Reembolsos', 'entrada', '#6F8DAB', 3], ['Outras entradas', 'entrada', '#8A96A3', 4],
]

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS })
  if (req.method !== 'POST') return json({ erro: 'Use POST.' }, 405)
  try {
    const url = Deno.env.get('SUPABASE_URL')!
    const quemChamou = createClient(url, Deno.env.get('SUPABASE_ANON_KEY')!, {
      global: { headers: { Authorization: req.headers.get('Authorization') ?? '' } },
      auth: { persistSession: false },
    })
    const { data: quem } = await quemChamou.auth.getUser()
    if (!quem?.user) return json({ erro: 'Entre no app de novo.' }, 401)
    if (quem.user.id !== ADMIN_ID) return json({ erro: 'Só a conta do Eduardo pode criar contas.' }, 403)

    const admin = createClient(url, Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, { auth: { persistSession: false, autoRefreshToken: false } })
    const corpo = await req.json().catch(() => ({}))

    if (corpo.acao === 'listar') {
      const { data, error } = await admin.auth.admin.listUsers({ page: 1, perPage: 100 })
      if (error) throw error
      const contas = (data?.users || []).filter((u) => u.id !== ADMIN_ID).map((u) => ({
        id: u.id, email: u.email, nome: u.user_metadata?.nome || '', perfil: u.app_metadata?.perfil || 'completo',
        criado_em: u.created_at, ultimo_acesso: u.last_sign_in_at || null, trocou_senha: u.user_metadata?.trocar_senha !== true,
      }))
      return json({ contas })
    }

    if (corpo.acao === 'criar') {
      const email = String(corpo.email || '').trim().toLowerCase()
      const nome = String(corpo.nome || '').trim().slice(0, 40)
      const senha = String(corpo.senha || '')
      const perfil = String(corpo.perfil || 'financeiro')
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 120) return json({ erro: 'E-mail inválido.' }, 400)
      if (!nome) return json({ erro: 'Falta o nome.' }, 400)
      if (senha.length < 8 || senha.length > 72) return json({ erro: 'A senha provisória precisa ter de 8 a 72 caracteres.' }, 400)
      if (!PERFIS.includes(perfil)) return json({ erro: 'Perfil inválido.' }, 400)

      const { data, error } = await admin.auth.admin.createUser({
        email, password: senha, email_confirm: true,
        app_metadata: { perfil }, // só o Supabase muda: a pessoa não consegue trocar de perfil
        user_metadata: { nome, trocar_senha: true }, // no 1º acesso, o app pede uma senha nova
      })
      if (error) {
        if (/already|registered|exists/i.test(error.message)) return json({ erro: 'Esse e-mail já tem conta.' }, 409)
        throw error
      }
      const uid = data.user.id
      const { error: eCat } = await admin.from('categorias').insert(CATEGORIAS.map(([n, tipo, cor, ordem]) => ({ user_id: uid, nome: n, tipo, cor, ordem })))
      if (eCat) return json({ ok: true, email, aviso: 'Conta criada, mas as categorias não entraram. Avise o Claude.' })
      return json({ ok: true, email })
    }

    return json({ erro: 'Ação desconhecida.' }, 400)
  } catch (e) {
    return json({ erro: String((e as Error)?.message || e).slice(0, 300) }, 500)
  }
})
