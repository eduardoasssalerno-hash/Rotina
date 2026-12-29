import { useCallback, useEffect, useState } from 'react'
import { supabase } from '../lib/supabase.js'
import { Botao, Field, Vazio, useToast } from './ui.jsx'

// Ajustes → Contas da família (só aparece na conta do Eduardo).
// A criação roda na Edge Function "contas-familia": a chave secreta fica só no Supabase.
const PERFIS = { financeiro: 'Só dinheiro (gastos e investimentos)', completo: 'Completo' }
const quando = (ts) => (ts ? new Date(ts).toLocaleString('pt-BR', { dateStyle: 'short', timeStyle: 'short' }) : 'nunca entrou')

async function chamar(corpo) {
  const { data, error } = await supabase.functions.invoke('contas-familia', { method: 'POST', body: corpo })
  if (error) {
    // a função devolve o motivo no corpo da resposta
    let msg = error.message
    try { msg = (await error.context?.json())?.erro || msg } catch { /* sem corpo */ }
    throw new Error(msg)
  }
  if (data?.erro) throw new Error(data.erro)
  return data
}

export default function ContasFamilia() {
  const toast = useToast()
  const [contas, setContas] = useState(null)
  const [f, setF] = useState({ nome: 'Ione', email: '', senha: '', perfil: 'financeiro' })
  const [ver, setVer] = useState(false)
  const [salvando, setSalvando] = useState(false)
  const [erro, setErro] = useState('')
  const muda = (x) => { setF((v) => ({ ...v, ...x })); setErro('') }

  const listar = useCallback(async () => {
    try { setContas((await chamar({ acao: 'listar' })).contas || []) } catch (e) { setContas([]); setErro(e.message) }
  }, [])
  useEffect(() => { listar() }, [listar])

  async function criar(e) {
    e.preventDefault()
    if (f.senha.length < 8) return setErro('A senha provisória precisa ter pelo menos 8 caracteres.')
    setSalvando(true)
    try {
      const r = await chamar({ acao: 'criar', ...f })
      toast(r.aviso || `Conta criada para ${r.email}. Passe a senha provisória para ela.`, r.aviso ? 'erro' : undefined)
      setF({ nome: '', email: '', senha: '', perfil: 'financeiro' }); setVer(false)
      listar()
    } catch (e2) { setErro(e2.message) } finally { setSalvando(false) }
  }

  return (
    <section className="cartao">
      <div className="cab-cartao"><h2>Contas da família</h2></div>
      <p className="suave">Cada conta vê só os próprios dados. No primeiro acesso, o app pede para a pessoa criar a senha dela.</p>
      {contas === null ? <p className="suave">Carregando…</p> : contas.length === 0 ? <Vazio>Nenhuma outra conta ainda.</Vazio> : contas.map((c) => (
        <div key={c.id} className="conexao">
          <div className="conexao-textos">
            <strong>{c.nome || c.email}</strong>
            <span className="suave">{c.email} · {PERFIS[c.perfil] || c.perfil}</span>
            <span className="suave mini">Último acesso: {quando(c.ultimo_acesso)}{c.trocou_senha ? '' : ' · ainda com a senha provisória'}</span>
          </div>
        </div>
      ))}
      <form className="form" onSubmit={criar}>
        <div className="grade-2">
          <Field label="Nome"><input type="text" value={f.nome} maxLength={40} required onChange={(e) => muda({ nome: e.target.value })} /></Field>
          <Field label="E-mail dela"><input type="email" value={f.email} maxLength={120} required autoCapitalize="none" spellCheck={false} onChange={(e) => muda({ email: e.target.value })} /></Field>
        </div>
        <Field label="Senha provisória" hint="Mínimo de 8 caracteres. Ela troca no primeiro acesso.">
          <div className="senha-linha">
            <input type={ver ? 'text' : 'password'} value={f.senha} maxLength={72} required autoComplete="new-password" onChange={(e) => muda({ senha: e.target.value })} />
            <button type="button" className="btn btn-sec btn-peq" onClick={() => setVer(!ver)}>{ver ? 'Esconder' : 'Mostrar'}</button>
          </div>
        </Field>
        <Field label="O que ela vê">
          <select value={f.perfil} onChange={(e) => muda({ perfil: e.target.value })}>
            <option value="financeiro">{PERFIS.financeiro}</option>
          </select>
        </Field>
        {erro && <p className="erro">{erro}</p>}
        <Botao type="submit" carregando={salvando}>Criar conta</Botao>
      </form>
    </section>
  )
}
