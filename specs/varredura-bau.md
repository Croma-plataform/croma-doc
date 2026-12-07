# Varredura do padrão Baú

O acervo do usuário já é organizado num padrão próprio, o **Baú**, documentado no repositório **DL_HERMES** (`~/Documentos/Projetos/Codes/DL_HERMES`). Cada item guarda os seus dados ao lado do arquivo de mídia: `metadata/metadata.json`, `metadata/images/` e `metadata/subs/`. O Croma lê esse padrão direto, sem depender da identificação pela internet.

- **Fonte da verdade:** o padrão é definido no DL_HERMES. Este documento só diz como o servidor lê o padrão. Se os dois divergirem, vale o DL_HERMES, e o leitor precisa ser corrigido.
- **Situação:** implementados **Filmes** e **Séries** (08/11/2026), **Músicas** (12/11/2026), **Podcasts**, **Livros** e **Documentários** (20/11/2026), todos no `schema_version` 2 dos documentos de `docs/bibliotecas/` do DL_HERMES. Audiolivros, HQs e Mangás ainda são propostas no DL_HERMES (sem acervo). Vídeos e Galeria ficam fora do Croma (decisão do usuário, 09/11/2026): por privacidade, terão uma aplicação dedicada.
- **O servidor só lê:** nada é gravado nas pastas do acervo. Quem escreve nelas são os scripts e pipelines do Baú.

## Filmes

Biblioteca do tipo `movies` apontando para `Filmes/movies/` (como no Plex). Cada `movies/Título (Ano)/` tem o vídeo e `metadata/`.

| O que | De onde | Para onde (servidor) |
|---|---|---|
| Título, título original, ano, sinopse | `title`, `original_title`, `year`, `description` | nome, título original, ano, sinopse |
| Lançamento | `release_date` | data de estreia |
| Classificação | `content_rating` (`L`, `10`…`18`) | `BR-14` etc. (mesma forma do provedor TMDB; o servidor já tem a tabela do Brasil) |
| Idioma original | `original_language` | idioma original |
| Gêneros e tags | `tags` (uma lista só, D29) | os gêneros de filme do TMDB em pt-BR viram **gêneros**; o resto (`Super Herói`, `Marvel`, `De época`…) vira **tags** |
| Direção, roteiro, elenco | `directors`, `writers`, `cast` | pessoas (elenco na ordem do arquivo, com o personagem) |
| Produtoras, países | `studios`, `countries` | estúdios, locais de produção (nome do país) |
| IDs | `uuid`, `imdb_id`, `tmdb_id`, `tmdb_collection.id` | IDs externos `Bau`, `Imdb`, `Tmdb`, `TmdbCollection` |
| Saga do TMDB | `tmdb_collection.name` | nome da coleção do TMDB (usada pela opção "agrupar filmes em coleções automaticamente", se ligada) |
| Pôster, fundos | `metadata/images/poster.*`, `background.*`, `extra.*` (`.jpg`, `.png`, `.webp`) | imagem principal; fundo e, se houver, um segundo fundo |
| Legendas | `metadata/subs/<Título (Ano)>_subtitle_<idioma>.srt` | legenda externa com o idioma (`pt-br` vira Português (Brasil)); `_forced` no fim marca forçada |

- **Prioridade:** o leitor "Baú" roda antes dos provedores da internet. O que o JSON tem prevalece; o TMDB só completa campos vazios (nota da crítica, slogan) e acrescenta IDs e fotos às pessoas que o JSON já lista. Com os IDs do JSON, o TMDB nunca identifica o filme errado. Quem quiser o acervo 100% local desliga os provedores da internet nas opções da biblioteca.
- **Listas completas:** gêneros, tags, produtoras e países do JSON são a lista inteira. Por padrão o servidor **soma** as listas de todos os provedores (o TMDB acrescentaria as palavras-chave dele, em inglês, às tags). Para isso foi criada a interface `IAuthoritativeMetadataProvider` no núcleo: um leitor local declara quais listas estão completas, e nem a internet nem os dados antigos do item acrescentam nada a elas.
- **Conferência:** se o JSON tiver `files`, ele precisa listar o vídeo; senão é ignorado (proteção contra uma pasta com o JSON de outro filme). JSON inválido ou de outra `schema_version` é ignorado e registrado no log.
- **Atualização:** quando o `metadata.json` muda, a próxima varredura relê o filme sozinha.

## Séries

Biblioteca do tipo `tvshows` apontando para `Series/shows/`. Cada `shows/Título (Ano)/` tem as pastas `Season NN` e `Specials` (temporada 0) e `metadata/`. O JSON da série descreve também os episódios.

| O que | De onde | Para onde (servidor) |
|---|---|---|
| Título, título original, ano, sinopse | `title`, `original_title`, `year`, `description` | nome, título original, ano, sinopse |
| Estreia | `first_air_date` | data de estreia |
| Situação | `status` | `returning` e `in_production` → em exibição; `ended` e `canceled` → encerrada; `planned` e `pilot` → não lançada |
| Classificação, idioma original | `content_rating`, `original_language` | `BR-14` etc., idioma original |
| Gêneros e tags | `tags` | os gêneros de série do TMDB em pt-BR (`Drama`, `Ficção científica e fantasia`, `Ação e aventura`…) viram **gêneros**; o resto (`Ficção científica`, `StarWars`…) vira **tags** |
| Emissora, produtoras | `network`, `studios` | estúdios, com a emissora primeiro (como faz o provedor do TMDB) |
| Criadores, elenco | `creators`, `cast` | pessoas do tipo criador; elenco na ordem do arquivo, com o personagem |
| Países | `countries` | locais de produção |
| IDs | `uuid`, `imdb_id`, `tmdb_id` | `Bau`, `Imdb`, `Tmdb` |
| Pôster, fundos | `metadata/images/poster.*`, `background.*`, `extra.*` | como nos filmes |
| Pôster da temporada | `metadata/images/season_NN.*` | imagem principal da temporada (os especiais usariam `season_00`) |
| Episódio | `episodes[]`, achado pelo `file` (caminho do vídeo relativo à pasta da série) | título, temporada, número e o `uuid` do episódio como ID `Bau` |
| Legendas | `metadata/subs/SNNENN_subtitle_<idioma>.srt` (na pasta da série) | legenda externa do episódio; `_forced` marca forçada |

- Mesma prioridade e listas completas dos filmes: o JSON manda, e o TMDB completa os campos vazios. Nos episódios, a sinopse, a data e a imagem vêm do TMDB.
- Um vídeo que o `episodes` não lista fica sem os dados do Baú (registrado no log), e o servidor usa o nome do arquivo e o TMDB.
- Os campos `seasons`, `numbering_source`, `episode_titles_source` e os dados técnicos de `files` não são lidos.
- Coleções de séries: `Series/collections/` (vazia por enquanto), com o mesmo funcionamento das de filmes, só que os `items` são `uuid` de séries.

## Músicas (12/11/2026)

Formato em `docs/bibliotecas/musicas.md` do DL_HERMES. A biblioteca aponta para a pasta `Musicas/`; cada pasta de coleção (uma playlist, uma trilha sonora ou um artista) tem `tracks/<id>.mp3` e `metadata/playlist.json`. As pastas que começam com `_` e as `metadata/` têm `.ignore`, então a varredura padrão não entra nelas; os leitores abaixo leem os arquivos pelo caminho.

- **Faixa** (`BauAudioProvider`, `ILocalMetadataProvider<Audio>`): acha a entrada de `tracks[]` cujo `file` é o nome do MP3. Preenche título, artista, álbum, ano (texto ou número) e o UUID da faixa (`ProviderIds.Bau`). MP3 que não está na lista segue as tags do próprio arquivo. O Jellyfin **une** os artistas da tag com os do arquivo; no acervo os dois coincidem (o `tags.py` grava a tag a partir do JSON).
- **Capa da faixa** (`BauImageProvider`): `metadata/covers/<id>.jpg` (ou `.png`, `.webp`) vira a imagem principal.
- **Coleção** (`BauCollectionsPostScanTask`): cada `playlist.json` vira uma coleção (BoxSet) travada, achada pelo `uuid`, com título, descrição, o `type` como tag (`playlist`, `soundtrack`, `artist`), a capa `metadata/cover.<ext>` e as faixas na ordem do arquivo; as regras são as de filmes e séries (item posto à mão sai na varredura, arquivo que some não apaga a coleção). Música usa BoxSet e não Playlist do Jellyfin porque a playlist pertence a um usuário; a coleção pertence à biblioteca (S04, `specs/colecoes.md`).
- **Artista e álbum:** os artistas vêm das tags das faixas, como sempre; não há leitor próprio, porque o Baú não tem arquivo de artista nem de álbum.
- **Pastas (06/12/2026):** a pasta `tracks/` de uma coleção é uma **pasta comum**, não um álbum, e a pasta da coleção não é um artista (`MusicAlbumResolver`, com `BauLayout.IsMusicTracksFolder`). Antes, o Jellyfin tratava cada playlist como um álbum com o nome e a capa de uma das faixas (a `classicos` virava o álbum "A Man Without Love", com 36 álbuns dentro) e a pasta da coleção como artista: 53 álbuns e 53 artistas falsos no acervo real. O álbum de cada faixa continua no campo `Album`; agrupar os álbuns de verdade pela tag fica para depois. No web, a aba Músicas é a lista de faixas (`specs/secoes.md`).
- **Testes:** `BauMusicTests` (unidade) e `ferramentas/e2e_servidor/test_bau.py` (varredura de uma pasta de mentira, coleção, capa, `_management` ignorada e pasta da mídia intacta). Conferido também com uma cópia da coleção `avicii` do acervo real (8 faixas, capas e coleção lidas).

## Podcasts e Livros (20/11/2026, S08)

Formatos em `docs/bibliotecas/podcasts.md` e `livros.md` do DL_HERMES (aplicados no acervo em 15/11/2026). Diferente de Filmes e Séries, a biblioteca é a **pasta inteira** (`Cosmos/Podcasts`, `Cosmos/Livros`), do tipo `books` com o subtipo Podcasts ou Livros, e as coleções ficam **dentro** dela, em `collections/<slug>/collection.json`.

- **Episódio** (`BauPodcastProvider`, `ILocalMetadataProvider<AudioBook>`): `programa/episodes/<id>.mp3`, achado pelo `file` em `episodes[]` do `programa/metadata/program.json`. Título, notas, data de publicação (`PremiereDate` e ano), número sem a letra da parte (`028a` → 28, em `IndexNumber`), temporada, participantes como artistas (o Jellyfin une com o `TPE1` da tag, que é o autor), o programa como álbum, o autor como estúdio e o `uuid` do episódio (o que as coleções citam; o `BAU_UUID` do MP3 é o do arquivo). Episódio sem data fica sem `PremiereDate` (os 8 de RPG do NerdCast, decisão do usuário de 20/11/2026) e vai para o fim da lista. Os capítulos do JSON ainda não são lidos (nenhum episódio do acervo tem).
- **Programa** (o mesmo provedor, `ILocalMetadataProvider<Folder>`): a pasta `programa/` com `metadata/program.json` ganha título, descrição, autor (estúdio), tags e `uuid`; é a pasta que o web abre como página do programa.
- **Livro** (`BauBookProvider`, `ILocalMetadataProvider<Book>`): `autor/titulo/titulo.epub` com `metadata/book.json` ao lado. Título, título original, subtítulo (`Tagline`), série e posição (`SeriesName` e `IndexNumber`; posição fracionária fica sem número), ano, sinopse, tags, editora (estúdio), autores e tradutores (pessoas `Author` e `Translator`), ISBN e `uuid`. O arquivo precisa estar em `files`.
- **Imagens** (`BauImageProvider`): capa do episódio em `metadata/covers/<id>.*` (como a faixa de música), do programa e do livro em `metadata/cover.*`.
- **Coleções** (`BauCollectionsPostScanTask`): nas bibliotecas `books`, lidas de `collections/` dentro da biblioteca, com episódios e livros como itens. A pasta `collections/` não vira item da biblioteca (`BauCollectionsIgnoreRule`, no `Emby.Server.Implementations`), senão apareceria como um programa ou uma estante vazia.
- **Testes:** `BauPodcastAndBookTests` (unidade) e `ferramentas/e2e_servidor/test_bau.py` (pastas de mentira com os nomes do acervo real, coleções, capas, `collections/` fora da biblioteca e a pasta intacta depois de varrer).

## Documentários (20/11/2026)

Formato em `docs/bibliotecas/documentarios.md` do DL_HERMES. Uma biblioteca só, hoje do tipo `movies`, lida pelo `BauMovieProvider` como os filmes. Diferença: os `themes` viram os **gêneros** do item, na ordem do arquivo e com os nomes da lista fechada (`ciencia` → Ciência), e as `tags` ficam todas como tags (decisões do usuário, 20/11/2026; testes em `BauMovieProviderTests`). Quando chegar a primeira série documental (`series/`), o leitor precisa ler as duas pastas na mesma biblioteca.

## Coleções

`Filmes/collections/<Nome>/collection.json` (pasta irmã de `movies/`) vira uma coleção do servidor a cada **varredura da biblioteca** (não na "atualização de metadados", que não roda as tarefas pós-varredura):

- encontrada de novo pelo `uuid`, então renomear a pasta ou o nome não duplica a coleção;
- nome, descrição, tags, pôster e fundo vêm do arquivo;
- os itens são os filmes com os `uuid` de `items`. **O arquivo manda:** um filme posto na coleção à mão sai na próxima varredura;
- a coleção fica **travada**, para o TMDB não trocar nome nem imagens;
- apagar o `collection.json` não apaga a coleção do servidor (apague pela interface).

## Campos com decisão do usuário (08/11/2026)

| Campo | Decisão | Como está |
|---|---|---|
| `favorite` (13 filmes) | **Não importar.** No Croma, favorito é de cada usuário e se marca na tela | O leitor ignora o campo |
| `edition` (`Estendida`, 4 filmes) | **Tag e etiqueta no título** | Servidor: vira a tag `Estendida` (feito). Interface: **feita** (08/11/2026). A etiqueta aparece ao lado do título no detalhe e ao lado do ano nos cartões (o título do cartão corta com reticências). A interface reconhece a edição pela tag, com a lista fechada de `src/utils/editions.ts`; edição nova no JSON precisa entrar nessa lista |
| `metadata/images/extra.*` | É uma foto sem papel definido; imagens a mais podem ser vários pôsteres ou fundos | Entra como **segundo fundo**, depois do `background`. Quando o DL_HERMES definir nomes para vários pôsteres e fundos, o `BauLayout.ImageFiles` ganha esses nomes |
| Dados técnicos de `files` (`sha256`, faixas…) | Não lidos | O servidor já lê o próprio arquivo com o ffprobe. Os hashes servem ao Baú, não à interface |

## Implementação (08/11/2026)

No `croma-servidor`, em `MediaBrowser.Providers/Bau/` (arquivos novos), mais uma mudança no núcleo:

| Arquivo | O quê |
|---|---|
| `BauLayout.cs` | Nomes de pastas e arquivos do padrão; nome das legendas |
| `BauJson.cs`, `BauMovieMetadata.cs`, `BauCollectionMetadata.cs`… | Leitura do JSON (`snake_case`, só `schema_version` 2) |
| `BauMovieProvider.cs` | Leitor de metadados local "Baú" para filmes (aparece nas opções da biblioteca) |
| `BauSeriesProvider.cs`, `BauEpisodeProvider.cs`, `BauSeriesMetadata.cs`, `BauEpisode.cs` | Leitores "Baú" para séries e episódios |
| `BauImageProvider.cs` | Pôster e fundos de `metadata/images/`; pôster das temporadas |
| `BauExternalId.cs` | O `uuid` como ID externo `Bau` |
| `BauCollectionsPostScanTask.cs` | Sincroniza as coleções depois de cada varredura |
| `MediaBrowser.Providers/MediaInfo/MediaInfoResolver.cs` | **Núcleo:** procura legendas também em `metadata/subs/` com o nome do Baú (episódios: na pasta da série, pelo código `S01E03`) |
| `MediaBrowser.Controller/Providers/IAuthoritativeMetadataProvider.cs`, `MediaBrowser.Providers/Manager/MetadataService.cs` | **Núcleo:** listas completas de um leitor local (acima) |

Testes em `tests/Jellyfin.Providers.Tests/Bau/` e `tests/Jellyfin.Providers.Tests/Manager/AuthoritativeMetadataProviderTests.cs`.

## Incidente: fundos apagados (08/11/2026)

A instrução de atualizar os metadados com "Substituir as imagens existentes" fez o Jellyfin apagar do acervo os 160 `metadata/images/background.jpg`. No original, ao substituir os fundos, ele apaga os arquivos antigos, mesmo os que estão na pasta da mídia. O PhotoRec recuperou 7, idênticos pelo `sha256` de `files[]` (*Chumbo Grosso*, *Clube da Luta*, *Gangues de Nova York*, *Herói*, *John Wick – De Volta ao Jogo*, *O Grande Truque*, *Sim Senhor*). Os outros 153 foram sobrescritos. O usuário decidiu deixar como está; os 7 não foram copiados de volta (o disco ficou montado só leitura). Pôsteres, `extra`, legendas, vídeos e JSON ficaram intactos.

Correção no `croma-servidor` (`ItemImageProvider.cs`, veja o README dele). Regras daqui em diante:

- O servidor nunca apaga nada no acervo, e a varredura não grava nele. A única gravação é a das capas pela edição de imagens, por decisão do usuário de 06/12/2026 (veja "Capas no acervo"): criar arquivos com nome novo e renomear, só nas pastas de imagem do padrão. Toda opção do Jellyfin que mexe em arquivos é verificada no código antes de ser indicada ao usuário.
- Opções destrutivas são testadas antes numa cópia pequena do acervo, nunca no acervo real.
- Enquanto o Croma estiver em desenvolvimento, o disco do acervo fica montado só leitura; o usuário remonta para gravação quando for usar o DL_HERMES.

## Capas no acervo (06/12/2026)

Pedido do usuário: cada item já tem um lugar definido para as capas, então o Croma lista o que está lá e, ao adicionar uma capa de fora, aplica o nome do padrão e põe no lugar certo, sem o usuário escolher caminho. Vale para tudo que tem capa.

**Onde fica cada imagem** (a em uso tem o nome do padrão):

| Item | Pasta | Nome |
|---|---|---|
| Filme, série | `metadata/images/` | `poster` (capa), `background` (fundo) |
| Temporada | `metadata/images/` da série | `season_01`… |
| Coleção de filmes, séries, podcasts ou livros | `collections/<nome>/images/` | `poster`, `background` |
| Coleção de música (playlist) | `<coleção>/metadata/` | `cover` |
| Faixa de música | `<coleção>/metadata/covers/` | o nome do MP3 |
| Programa de podcast, livro | `metadata/` | `cover` |
| Episódio de podcast | `<programa>/metadata/covers/` | o nome do MP3 |

**Decisões do usuário:**

- **Várias capas por item:** as opções levam o mesmo nome com um número no fim: `cover-2.jpg`, `poster-3.png`, `<faixa>-2.jpg`. A em uso continua com o nome do padrão, e o DL_HERMES e outros programas continuam achando a principal. Em `covers/`, o nome de outra faixa não conta como opção (`song-2.jpg` é a capa da faixa `song-2`).
- **Trocar a capa troca os nomes:** a escolhida passa a ter o nome do padrão e a antiga fica com o nome da escolhida (cada uma com a sua extensão). A escolha fica no acervo: vale para outros programas e sobrevive a um banco novo.
- **Gravar no acervo, com regras:** o servidor só cria arquivos com nome novo e renomeia, nas pastas de imagem do padrão. Nunca apaga nem sobrescreve. "Excluir imagem" tira a imagem do item, e o arquivo vira uma opção (`cover.jpg` → `cover-2.jpg`).
- **Todas as mídias de uma vez.**

**Na edição de imagens do Croma:**

- **Procurar:** o provedor "Baú" vem primeiro, com a em uso e as opções (o nome do arquivo aparece no cartão). Escolher uma troca os nomes. Escolher uma imagem da internet para um item do Baú grava no acervo, como uma enviada.
- **Enviar:** aceita vários arquivos. O primeiro fica em uso e os outros ficam como opções. Cada um recebe o próximo nome livre. Só JPEG, PNG e WebP.
- Num item fora do padrão Baú, tudo segue como no Jellyfin.

**Proteções:** o `ImageSaver` do Jellyfin deixou de apagar a imagem anterior quando ela está numa pasta de imagens do Baú. Esse era o mesmo risco do incidente de 08/11, agora também na troca manual. Uma falha no meio de uma troca desfaz as renomeações.

**Atenção:** com o disco do acervo montado só leitura, enviar, escolher ou excluir uma capa de item do Baú dá erro, e nada muda.

Implementação: `croma-servidor/croma/README.md`, "Capas no acervo". Testes: `BauImageStoreTests`, `BauLayoutTests`, `ferramentas/e2e_servidor/test_bau.py` (`test_capas_*`) e `croma-web/src/components/croma/bauImages/bauImages.test.ts`.
