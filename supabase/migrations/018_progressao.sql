-- Progressão automática dos exercícios e "subir de nível".
-- faixa_min/faixa_max: faixa de repetições (ou segundos). A meta do próximo treino é o que foi feito
--   da última vez + passo, até faixa_max. Com carga: ao completar faixa_max em todas as séries,
--   a carga sobe passo_kg e as repetições voltam para faixa_min.
-- proximo_id: o exercício do próximo nível (fica guardado com ativo = false até subir).

alter table public.exercicios
  add column faixa_min smallint check (faixa_min between 1 and 600),
  add column faixa_max smallint check (faixa_max between 1 and 600),
  add column passo numeric(4, 1) check (passo > 0 and passo <= 60),
  add column passo_kg numeric(4, 1) not null default 2.5 check (passo_kg > 0 and passo_kg <= 20),
  add column proximo_id uuid,
  add constraint exercicios_faixa_ok check (faixa_min is null or faixa_max is null or faixa_min <= faixa_max),
  add constraint exercicios_proximo_outro check (proximo_id is null or proximo_id <> id),
  add constraint exercicios_proximo_fk foreign key (proximo_id, user_id)
    references public.exercicios (id, user_id) on delete set null (proximo_id);
create index exercicios_proximo on public.exercicios (proximo_id, user_id) where proximo_id is not null;
