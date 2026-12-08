-- Revisão espaçada (pedido do Eduardo em 08/12/2026): cartões de revisão das aulas e das questões erradas.
-- Os intervalos seguem a curva do esquecimento de Ebbinghaus (1, 3, 7, 21, 45 e 90 dias): acertou, o cartão sobe uma
-- etapa e volta mais tarde; errou, volta para a etapa 0 (amanhã).
-- Cartões de aula ficam sem data (proxima nula) até a tarefa da aula ser marcada como feita; o app conta 1 dia a partir daí.
-- Cartões de erro são criados pelo Claude na correção, já com a data da primeira revisão.

create table public.flashcards (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  -- código da aula (ex.: A03), para liberar o cartão quando a aula for feita
  aula text check (aula ~ '^A[0-9]{2}$'),
  origem text not null default 'aula' check (origem in ('aula', 'erro')),
  tipo text not null default 'frente_verso' check (tipo in ('frente_verso', 'multipla')),
  frente text not null check (char_length(frente) between 1 and 1500),
  verso text check (char_length(verso) <= 1500),
  -- só nas de múltipla escolha: as alternativas (lista de textos) e o índice da certa (0 = A)
  alternativas jsonb check (alternativas is null or jsonb_typeof(alternativas) = 'array'),
  correta smallint check (correta between 0 and 5),
  explicacao text check (char_length(explicacao) <= 1500),
  -- de onde veio (ex.: "Aula A03, questão 7")
  fonte text check (char_length(fonte) <= 120),
  etapa smallint not null default 0 check (etapa between 0 and 10),
  proxima date,
  ultima date,
  acertos integer not null default 0,
  erros integer not null default 0,
  ativo boolean not null default true,
  ordem smallint not null default 0,
  criado_em timestamptz not null default now()
);
create index flashcards_user on public.flashcards (user_id);

alter table public.flashcards enable row level security;
revoke all on public.flashcards from anon;
grant select, insert, update, delete on public.flashcards to authenticated;
create policy "dono vê" on public.flashcards for select to authenticated using (user_id = (select auth.uid()));
create policy "dono cria" on public.flashcards for insert to authenticated with check (user_id = (select auth.uid()));
create policy "dono altera" on public.flashcards for update to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "dono apaga" on public.flashcards for delete to authenticated using (user_id = (select auth.uid()));
