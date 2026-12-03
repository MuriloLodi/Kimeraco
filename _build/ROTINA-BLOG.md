# Rotina semanal do blog (lida pela tarefa agendada na nuvem)

Site estático no GitHub Pages. **Push na `main` publica em kimeraco.com.br.** As páginas saem de `python _build/gerar.py`.

## Passo a passo de cada execução
1. Abrir `_build/PAUTAS.md` e pegar a primeira pauta com status `fila`. Se não houver, criar 4 pautas novas no fim da tabela (ver "Pautas novas") e usar a primeira.
2. Ler `_build/posts.py` inteiro: as matérias já publicadas são o padrão de tom, tamanho e estrutura.
3. Acrescentar um `dict(...)` novo **no fim** da lista `POSTS` em `_build/posts.py` com: `slug`, `curto`, `titulo`, `h1`, `desc`, `lead`, `categoria`, `data` (hoje, AAAA-MM-DD), `links`, `corpo`, `faq` (2 ou 3 perguntas).
4. Revisar o texto com as regras de escrita abaixo.
5. Rodar `python _build/checar.py`. Se falhar, corrigir e rodar de novo. **Nunca publicar com o checar falhando.**
6. Trocar o status da pauta em `_build/PAUTAS.md` para `publicada AAAA-MM-DD`.
7. `git add -A`, commit `Blog: <título>` e `git push origin main`.
8. Terminar com um resumo de 2 linhas: título publicado e URL (`https://kimeraco.com.br/blog/<slug>/`).

Se algo impedir a publicação (checar falhando sem conserto, push recusado), não force: deixe o commit num branch `blog/<slug>`, faça push desse branch e explique o motivo no resumo.

## Regras de escrita (obrigatórias)
- Português do Brasil natural, frases diretas, "você" falando com o dono do pequeno negócio (doceria, salão, oficina, MEI, interior do Paraná).
- 900 a 1.400 palavras no `corpo`. `titulo` com até 60 caracteres; `desc` entre 120 e 155 caracteres; busca principal no título, no `h1`, no `desc` e no primeiro parágrafo.
- `h1` com a segunda metade dentro de `<em>...</em>`, igual às matérias existentes.
- Corpo em HTML: `<p>`, `<h2>`, `<ul>`/`<ol>`, `<strong>`, tabela no padrão `<div class="kp-table-wrap"><table class="kp-table">` quando ajudar. Sem `<h1>` no corpo.
- **Toda matéria liga para `/site-barato/`** (Site Simples, R$ 150, uma página, domínio no nome do cliente) no corpo e termina com um parágrafo que apresenta o Site Simples. Use `{PRECO}` onde quiser que apareça " por R$ 150" (o gerador troca).
- Ligar também para as páginas da coluna "Liga também para" e para 1 ou 2 matérias anteriores do blog quando fizer sentido.
- **Nunca inventar números**: nada de "aumentou X% as vendas", quantidade de clientes, visitas ou estatística sem fonte. Fatos que podem ser usados: domínio .com.br custa cerca de R$ 40 por ano no Registro.br; os fatos do case Docelê que já estão em `posts.py`.
- **Sem promessa de ganho em R$** nem de posição no Google ("garantimos", "primeiro lugar", "vai vender mais").
- Sem travessão (—). Sem advérbios em -mente quando der para cortar. Sem "não é X, é Y", sem "a verdade é que", sem frase de efeito no fim do parágrafo, sem listas de três por hábito.
- Não falar de concorrentes pelo nome de forma negativa. Wix, Canva, Instagram e Google podem ser citados como ferramentas.
- Nunca atribuir gênero a cliente ou pessoa sem nome confirmado.

## Pautas novas (quando a fila acabar)
- Tema: dúvidas reais de quem tem pequeno negócio e está pensando em site, Google ou Instagram. Público: doceria, salão, oficina, MEI, prestador de serviço, cidade do interior.
- Não repetir a busca principal de nenhuma pauta ou página existente (conferir `PAUTAS.md`, `posts.py`, `segmentos.py` e o sitemap). Se duas buscas dariam a mesma página, ficam numa pauta só.
- Cada pauta precisa ter um ligamento natural com `/site-barato/`.

## O que NÃO mexer
- Não alterar `OFERTA` em `_build/blog.py`, `segmentos.py`, `servicos.py`, regiões, `index.html` nem outras páginas. Só `posts.py` e `PAUTAS.md` (e as páginas que o gerador recria).
- Não criar segredos, chaves ou `.env`.
