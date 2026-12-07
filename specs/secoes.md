# Seções: Audiovisual, Áudios, Leitura e Fotos

O Croma agrupa as bibliotecas por **forma de consumo**, não por tipo do Jellyfin (decisão do usuário, 07/11/2026). O manual (`croma-identidade/v0.1-barras/MANUAL.md`) foi revisto para isso em 08/11/2026. Implementado no servidor (S01) e no web (D01 em diante). A versão de 07/11/2026, com a análise do que faltava e as alternativas, está em `legado/specs/secoes-2026-11-07.md`.

## Conceito

- **Biblioteca:** o que existe no servidor, uma pasta com um tipo do Jellyfin (`movies`, `tvshows`, `music`, `books`, `homevideos`...). Pode haver várias do mesmo tipo.
- **Seção:** a página do Croma.
- **Subtipo:** a divisão dentro da seção (uma aba). Cada biblioteca pertence a **uma seção e um subtipo**, gravados no servidor.

| Seção | Subtipo | Tipo no Jellyfin | Itens |
|---|---|---|---|
| Audiovisual | Filmes | `movies` | `Movie` |
| Audiovisual | Séries | `tvshows` | `Series`, `Season`, `Episode` |
| Audiovisual | Documentários | `movies` ou `tvshows` | `Movie` ou `Series` |
| Áudios | Músicas | `music` | `MusicAlbum`, `MusicArtist`, `Audio` |
| Áudios | Podcasts | `books` (recomendado: posição salva) ou `music` | `AudioBook` ou `Audio` |
| Áudios | Audiolivros | `books` com arquivos de áudio | `AudioBook` |
| Leitura | Livros | `books` | `Book` (EPUB, PDF) |
| Leitura | HQs | `books` | `Book` (CBZ, CBR, CBT, CB7) |
| Leitura | Mangás | `books` | `Book` (CBZ, CBR, CBT, CB7) |
| Fotos | — | `homevideos` (o Jellyfin não tem tipo "fotos") | `Photo`, `PhotoAlbum` |

- A lista de subtipos é **aberta**: subtipo novo é uma entrada a mais no catálogo do servidor, sem nada fixo nos clientes.
- **Uma biblioteca por subtipo** (Mangás separada de HQs): o Jellyfin descarta a marcação de mangá do `ComicInfo.xml`, então o subtipo vem da biblioteca.
- **Criar biblioteca** (decisão do usuário, 20/11/2026): o diálogo pergunta a **seção** e depois o **tipo** (subtipo); o tipo do Jellyfin sai do catálogo (o primeiro compatível). O subtipo continua editável numa biblioteca que já existe.

## Estrutura comum das seções

O mesmo esqueleto nas quatro, para a TV ficar previsível no controle:

1. **Cabeçalho:** quadrado na cor da seção, nome e rótulo mono com a contagem (`λ 580 nm · 5 FILMES`).
2. **Abas do subtipo escolhido na barra lateral** (decisão do usuário, 05/12/2026): **Resumo**, a grade do subtipo e as de apoio (Coleções, Gêneros; Temas nos documentários). Os outros subtipos se trocam pela barra lateral; duas bibliotecas do mesmo subtipo têm a aba da grade com o nome da biblioteca.
3. **Resumo:** fileiras horizontais do subtipo, "Continuar" primeiro, depois as novidades. (Até 05/12/2026 eram as da seção inteira.)
4. **Aba de subtipo:** grade com filtros e ordenação.

- Subtipo sem biblioteca não mostra aba; seção sem biblioteca some do menu.
- Nunca misturar pôster vertical e capa quadrada na mesma fileira.

| Seção | Resumo | Abas de subtipo |
|---|---|---|
| Audiovisual | Continuar assistindo · Próximos episódios · novidades de filmes, séries e documentários | Filmes e Séries em grade 2:3 (séries com `+2` de episódios novos); **Documentários** junta filmes e séries documentais com a etiqueta FILME ou SÉRIE |
| Áudios | Continuar ouvindo · adicionados (tocar uma faixa só toca) · artistas · playlists | **Músicas: a lista de todas as faixas** (decisão do usuário, 06/12/2026: tocar só toca, a faixa atual fica marcada, título longo passa como letreiro; as playlists do Baú misturam álbuns, `specs/varredura-bau.md`); Podcasts (programas 1:1 → página do programa, episódios do mais novo ao mais antigo); Audiolivros (capas 1:1) |
| Leitura | Continuar lendo (`VOL. 3 · P. 45 DE 180`) · adicionados por subtipo | Livros 2:3; HQs e Mangás 2:3 agrupados por série |

- **Dois players de áudio:** o de **música** (capa na moldura, analisador de espectro, fila) e o **falado** (podcasts e audiolivros: posição salva, "faltam 3 h 12 min", pulos de 15 e 30 s, velocidade de 0,8× a 2×, capítulos ou notas, temporizador para dormir, sem analisador). O mini player é o mesmo.
- **Leitores:** EPUB (`bookPlayer`: temas Escuro e Papel, coluna de 1040 px, corpo de 32 px na TV), PDF (`pdfPlayer`), HQ (`comicsPlayer`, da esquerda para a direita, página dupla no desktop e na TV) e mangá (o mesmo, **da direita para a esquerda** por padrão; na TV a seta da esquerda avança). Fora do escopo: rolagem vertical (webtoon).

## Navegação e cores

| Plataforma | Navegação |
|---|---|
| TV (menu no topo) | Início, Audiovisual, Áudios, Leitura, Fotos; teclas coloridas como atalho, na ordem das barras |
| Desktop (barra lateral) | as seções; a ativa abre os subtipos embaixo dela |
| Celular | Início, Audiovisual, Áudios, Leitura, Mais (Fotos dentro de Mais) |

- **Busca:** resultados agrupados por seção e, dentro dela, por subtipo.
- **Cores (D1):** uma barra por seção: Início branco `#C0C0C0`, Audiovisual amarelo `#C0C000`, Áudios verde `#00C000`, Fotos magenta `#C000C0`, Leitura azul `#0000C0` (`#3B3BFF` em elemento pequeno), vermelho `#C00000` reservado para a TV ao vivo, ciano `#00C0C0` livre. Os subtipos se diferenciam pelo ícone e pelo rótulo, sem cor própria. A faixa de 7 barras do logotipo e da capa gerada não muda (é o padrão de teste, não a lista de seções).
- **Ícones:** as seções reaproveitam os do manual (claquete, notas, lombadas); os subtipos têm ícones sem cor, gerados pelo `fontes/gerar_icones.py` do `croma-identidade`.

## Documentários (D3)

- **Bibliotecas próprias**, marcadas com o subtipo Documentários; os itens aparecem só em Documentários, não em Filmes nem em Séries. (Descartado: o gênero "Documentário" do TMDb, que dependeria dos metadados e repetiria o item.)
- **Uma biblioteca só** (decisão do usuário, 20/11/2026): `Documentarios/movies/` e `Documentarios/series/` formam uma biblioteca. Hoje só há `movies/`, então ela é do tipo `movies`; quando chegar a primeira série documental, o leitor do Baú precisa ler as duas pastas na mesma biblioteca.
- **Temas** (`themes` do Baú) viram os **gêneros** do item (decisão do usuário, 20/11/2026), na ordem do arquivo. O primeiro é a etiqueta do cartão, ao lado do ano, onde os filmes mostram a edição. A aba **Temas** fica no lugar de Gêneros e junta os temas dos documentários de filmes e de séries.

## Podcasts (D2)

Agora, **pasta local**: os episódios chegam por outro programa (no padrão Baú) e o Croma só exibe. Depois, **plugin próprio no servidor** que assina os feeds e baixa os episódios (`PLANO.md`, Etapa 4). Descartado: plugins de canal de terceiros (dependência externa, progresso ruim).

## TV ao vivo (fora do escopo)

Decisão do usuário (07/11/2026): não será feita por enquanto. O manual continua com ela, e a barra vermelha fica reservada. No `croma-web`, um interruptor (`cromaFeatures.liveTv = false`, `src/constants/cromaFeatures.ts`) esconde a seção do painel de administração (sem sintonizador o servidor nunca devolve a visão de TV ao vivo) e as fileiras e opções da tela inicial. Para voltar: `liveTv: true`.

## Modelo no servidor (D4)

O subtipo é **um dado da biblioteca no próprio servidor** (decisão do usuário, 07/11/2026: boas práticas, mesmo mudando o núcleo).

- **Por que não as preferências de exibição:** são gostos do usuário; o subtipo é um fato da biblioteca, igual para todos, e precisa de validação no servidor.
- **Por que não tipos novos de biblioteca:** o tipo diz **como o servidor lê os arquivos** (resolvedores, provedores); o subtipo diz **o que é o conteúdo**. Tipos novos repetiriam o comportamento de um tipo existente em dezenas de pontos do servidor.
- **Desenho implementado (07/11/2026):** catálogo de seções e subtipos no código do servidor; campo `LibraryOptions.Subtype` (gravado no `options.xml`, sem migração); recusa de subtipo incompatível com o tipo; padrão por tipo quando não há escolha; subtipo e seção nas visões do usuário (`BaseItemDto.LibrarySubtype` e `LibrarySection`); `GET /Library/Subtypes` com o catálogo. Nomes na API: subtipos `Movies`, `Series`, `Documentaries`, `Music`, `Podcasts`, `Audiobooks`, `Books`, `Comics`, `Manga`, `Photos`; seções `Audiovisual`, `Audio`, `Reading`, `Photos`. O `croma-web` estende os tipos do `@jellyfin/sdk` num arquivo próprio.
- **Descoberta:** o agrupamento de bibliotecas do usuário (juntar várias de filmes numa visão) só considera as de subtipo padrão, senão os documentários `movies` entrariam em Filmes.
- **Núcleo ou plugin:** muda-se o núcleo quando muda o modelo de dados ou um comportamento central; funcionalidade independente que o Jellyfin prevê como extensão vira plugin (como a assinatura de podcasts).

## Decisões

- **D1 Cores:** uma barra por seção (acima). **D2 Podcasts:** pasta local agora, plugin próprio depois. **D3 Documentários:** bibliotecas próprias. **D4 Mapa de seções:** subtipo como campo da biblioteca no servidor (todas de 07/11/2026).
- **D5 (adiada) Vídeos caseiros e clipes** (`homevideos`, `musicvideos`): vídeos caseiros em Fotos (como "memórias") ou numa seção própria com o ciano; clipes em Audiovisual ou em Músicas. As bibliotecas Vídeos e Galeria do acervo do usuário não entram no Croma (09/11/2026); a D5 trata só de como o Croma exibe esses tipos em geral.
