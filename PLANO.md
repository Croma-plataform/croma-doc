# Plano de desenvolvimento

Atualizado em 10/11/2026. Este é o roteiro do Croma, organizado em **etapas por plataforma** e, dentro delas, em **módulos**. Cada módulo diz o que entrega, de que depende e **quais testes o fecham**. As especificações de cada funcionalidade ficam em `specs/`; o mapa do código, em `CROMA.md`.

- **Etapa atual: 1 — Desktop** (decisão do usuário, 10/11/2026). As outras plataformas já estão planejadas abaixo e começam quando o desktop fechar.
- **Decisão do usuário (05/12/2026): web completo primeiro, depois o app de celular em Dart.** O Croma web vira o aplicativo inteiro, **totalmente responsivo no desktop e no celular**: todas as interfaces e todos os fluxos (muitos ainda não existem) são criados, revisados e testados no web. Só quando o web estiver bem definido e testado vem o **app de celular nativo em Dart**, que segue as telas e os fluxos aprovados no web. Com isso, a revisão do celular (Etapa 3) deixa de esperar o fim do desktop e anda junto com ele, no web. O que isso muda nas outras etapas (TV, app desktop, `croma-android`) ainda vai ser conversado: veja "Futuro: em conversa" na Etapa 3.
- **"Desktop"** aqui é a interface web no layout de desktop (no navegador e no app) mais a casca `croma-desktop` (Qt WebEngine com mpv), para Windows.
- Marque as tarefas feitas neste arquivo. Marcas: `[x]` feito, `[ ]` a fazer, `[?]` a conferir contra o manual.

## Onde paramos (05/12/2026)

- **Decisão: web completo primeiro, depois app de celular em Dart** (05/12, usuário). O web vira o aplicativo inteiro, responsivo no desktop e no celular, com todos os fluxos; o app nativo em Dart vem depois e segue o web (Etapa 3; pontos ainda em conversa listados lá).
- **Anotado para fazer: revisão da experiência no celular** (05/12, pedido do usuário; Etapa 3, "Revisão da experiência no celular"). Tamanhos desencontrados nos controles, e o "Tocando agora" com a capa menor no centro e o analisador mais baixo.
- **Anotado para fazer** (05/12, pedido do usuário): as abas Coleções, Resumo e Gêneros do cabeçalho dependem da última biblioteca aberta e devem seguir o subtipo escolhido na barra lateral (D01, "Abas de apoio presas ao subtipo").
- **Sessão leve** (05/12, a pedido do usuário: nada que gaste muita memória, sem compilar o servidor nem fazer build do web): feito o **U** da falha do `PlaybackInfo` (D03; `fetchPlaybackKind` em `detailFooter.ts`, lint e Vitest do módulo passando) e a atualização das tabelas de situação (este plano e o `CLAUDE.md`). **Não conferido:** o build do web e o ponta a ponta do detalhe do filme (`test_detalhe_filme.py`); rodar o `verificar.sh` quando houver memória livre.
- **Uso no web e no celular** (21/11, pedidos do usuário usando o Croma): listas de músicas em linhas (capa pequena, título, duração; artista só quando a lista mistura artistas) em coleções, playlists, aba Músicas, busca e "Mais disso"; tocar uma faixa continua nas seguintes e respeita o aleatório ligado; página da música sem imagem de fundo. Celular (390 px): detalhe empilhado, abas que rolam, sem índice alfabético, cabeçalho curto (só o nome da seção, uma linha com tocar/aleatório/contagem/"Opções de exibição", recolhe ao rolar) e "Tocando agora" em uma coluna. E2E: 237 passaram (novo `test_lista_musicas.py`); unidade 534. Publicado no serviço (8096); a interface anterior ficou em `~/.local/share/croma/web.anterior`. Commits `1f19b21471`, `62b980844c` e `ecb9b12800` no `croma-web`. Nada visto num celular de verdade nem no acervo real (a conta `teste` não entra mais no servidor real).
- **Croma em uso** (20/11): o usuário vai usar a versão web por um tempo antes da etapa da TV (Tizen). O servidor roda como serviço (`croma.service`, sobe com o computador; `croma-servidor/croma/scripts/instalar-servico.sh`) e pelo Tailscale (`https://fedora.tail9af647.ts.net:10000`). Feito também: criar biblioteca por seção e tipo, e temas dos documentários como gêneros.
- **E2E do desktop verde** (20/11): 224 passaram na rodada inteira; as 4 falhas que sobravam eram os testes (e o `ferramentas/tags_v1.py`) mandando o `Trickplay` de volta ao salvar um item pela API, corrigido e conferido (17 passam em `test_tags` e `test_detalhe_filme`). O visual do Início e a aba Imagem passaram.
- **S08 podcasts e livros** feitos no servidor (veja S08); **S09 Tailscale** feito. Servidor real publicado com o S08 e religado.
- **Próximo:** o usuário cria a biblioteca Livros no servidor real (a de Podcasts já existe); depois, no web, a aba Temas e a etiqueta do tema dos documentários (D05), o D13 com dados reais (grades por série, `VOL. · P.`, leitor de EPUB e PDF) e o D20 (app). A etapa da TV (Tizen) vem depois do período de uso. Adiado: migrar o Tailscale para um nome por serviço (`CROMA.md`, "Acesso pelo Tailscale").
- **Ainda sem fazer no D11 a D13:** mini player no layout da prancha (a velocidade ao lado da pausa no falado), `FLAC 24/96` na página do álbum, playlists por faixa do espectro (aguarda a regra), leitor de EPUB e PDF (prancha 27, temas Escuro e Papel), miniaturas e "Próximo volume" no leitor de HQ, `VOL. · P.` nos cartões. D16: tela de servidor (prancha 32) depende do app (D20). Brilho, contraste e saturação da aba Imagem dependem do mpv (D20).
- **Depende do usuário:** conferir o acesso pelo 4G (S09); `/usage`; remount `ro` do disco do acervo; avatar da organização no GitHub; `jellyfin-ffmpeg` (opcional); padrões de HQs e mangás no DL_HERMES (P24, P25), a regra das playlists por faixa do espectro, MusicBrainz/TheAudioDB na biblioteca de músicas e o `FLAC 24/96` do álbum.

## Onde estamos

| Área | Situação |
|---|---|
| Repositórios, identidade v0.1 "Barras" | Feitos. Pranchas novas 40 a 53 aprovadas (I01); o I03 (teste dos geradores) está em parte |
| Servidor (`croma-servidor`) | Fork do Jellyfin v12.4 **em uso** no Linux como serviço (`croma.service`), com as bibliotecas reais e acesso pelo Tailscale. Feitos: S01 a S04, S08 e S09; S05 decidido (Intro Skipper, trickplay fora do acervo); S06 (Windows) e S07 (rebase) a fazer |
| Interface (`croma-web`) | Usada no navegador do computador e do celular desde 20/11. Seções, Audiovisual (filmes, séries, documentários, player), Áudios (músicas e falado), Leitura (Resumo, leitor de HQ e mangá), Fotos, busca, coleções, tags, entrada, ajustes, espera e erro, painel. Faltam, entre outros: leitor de EPUB e PDF, aba Temas dos documentários, conferências com as pranchas (V) |
| App desktop, TV, Android | `croma-desktop` só com a marca mínima (D07, ainda não compilado); `croma-tizen` e `croma-android` sem mudanças. Nada foi visto na TV de verdade |
| Testes | Unidade (Vitest e xUnit), componente, ponta a ponta (Playwright), visuais e de servidor, todos pelo `ferramentas/verificar.sh` (21/11: 534 de unidade no web e 237 de ponta a ponta). Nada roda sozinho (GitHub Actions desligado) |

## Como o plano funciona

### Etapas

| Etapa | Plataforma | Situação |
|---|---|---|
| 1 | **Desktop:** web no layout de desktop e app `croma-desktop` | **em andamento** |
| 2 | **TV:** Samsung QN90B (`croma-tizen`, layout de TV) | planejada |
| 3 | **Celular:** web no layout móvel e `croma-android` | planejada |
| 4 | **Depois:** podcasts por feed, qualidade dos arquivos | planejada |

O servidor (módulos **S**) e a identidade (módulos **I**) servem a todas as etapas e entram quando um módulo de plataforma depende deles.

### O que o desktop já deixa pronto para as outras

A interface é a mesma nas três plataformas. Para a TV e o celular não virarem retrabalho:

- a regra de cada módulo fica em funções puras em `src/components/croma/<módulo>/` (como já é hoje), separada do desenho da tela; a TV e o celular reaproveitam a regra e mudam só a apresentação;
- o CSS do Croma já nasce compatível com o **Chromium 85** da TV (sem `inset`, `:not(a, b)` nem `aspect-ratio`), cobrado por verificação automática (D00);
- todo módulo do desktop passa por um **teste de fumaça no modo TV** do navegador (abre, navega com as setas, não quebra). O acabamento da TV é da etapa 2.

### Camadas de teste

| Sigla | Camada | Ferramenta | O que prova |
|---|---|---|---|
| **U** | Unidade | Vitest (`croma-web`), xUnit (`croma-servidor`), CTest (`croma-desktop`) | a regra, sem tela |
| **C** | Componente | Vitest com Testing Library | o componente React desenha e reage certo |
| **E** | Ponta a ponta | Playwright, em `ferramentas/e2e/`, contra um servidor de teste | o fluxo inteiro na tela, com verificação |
| **V** | Visual | captura de referência comparada a cada mudança | a tela continua igual à aprovada e à prancha |
| **S** | Servidor | xUnit de integração | API, gravação e varredura |
| **M** | Manual | lista de conferência versionada | o que só o aparelho de verdade mostra (mpv, TV, instalador) |

### Um módulo está pronto quando

1. as entregas estão feitas e conferidas contra o manual da identidade;
2. os testes listados existem e passam no `ferramentas/verificar.sh`, junto com todos os anteriores;
3. o teste de fumaça no modo TV passa;
4. o mapa do código (`CROMA.md`, atualizado em 13/11/2026 até o D10 e o S04) e este plano estão atualizados;
5. o usuário viu a tela e aprovou, e o trabalho está em commits por funcionalidade.

Tamanho: **P** (pequeno), **M** (médio), **G** (grande). É só para comparar os módulos entre si.

---

## Etapa 1 — Desktop

| Módulo | O quê | Depende de | Tamanho | Situação |
|---|---|---|---|---|
| D00 | Base de testes e ambiente | — | M | **pronto**, faltam só 3 ações de ambiente |
| D01 | Seções e navegação | D00 | M | em parte |
| D02 | Componentes comuns | D00 | G | em parte |
| D03 | Filmes: fecho | D01, D02 | P | em parte |
| D04 | Séries e episódios | D02, D03 | M | em parte |
| D05 | Documentários | D01, D04 | P | em parte |
| D06 | Player de vídeo: complementos | D04 | M | em parte |
| D07 | App desktop: primeira versão | D00 | M | em parte (falta compilar) |
| D08 | Início | D01, D02 | M | em parte |
| D09 | Busca | D01, D02 | M | em parte |
| D10 | Coleções | D01, S04 | M | feito (13/11/2026) |
| D11 | Músicas | D02, D07 | G | em parte |
| D12 | Falado: podcasts e audiolivros | D11, I01 | G | em parte |
| D13 | Leitura | D02, I01 | G | em parte |
| D14 | Fotos | D02 | M | feito (falta comparar a grade com a prancha 24) |
| D15 | Tags | — | M | feito (falta revisar a spec) |
| D16 | Entrada e conta | D02 | M | em parte |
| D17 | Ajustes e calibração | D02 | M | em parte |
| D18 | Espera e erro | D02 | M | em parte |
| D19 | Painel de administração | D02 | P | feito |
| D20 | App desktop: versão final | D07 e os demais | M | a fazer |
| D21 | Fechamento do desktop | todos | M | em parte |

A ordem da tabela é a ordem sugerida. O **D07 entra cedo** de propósito: o app toca com o mpv, não com o player do navegador, e isso muda o comportamento do player, das legendas e do áudio. É melhor descobrir agora do que no fim.

### D00 · Base de testes e ambiente

Tudo o que os outros módulos usam para provar que funcionam. Como usar: `CROMA.md`, seção "Ferramentas".

- [x] `ferramentas/verificar.sh`: eslint, stylelint, tipos, testes e build do `croma-web`; testes e formatação do `croma-servidor`; ponta a ponta. `--rapido` roda só o que mudou (10/11/2026).
- [x] **Mídia de teste gerada por script** (`ferramentas/midia_teste.py`), fora do acervo e sem direitos de terceiros: 5 filmes (H.264, HEVC, 2 áudios e 2 legendas, capítulos, com pôster), uma série de 2 temporadas, um filme e uma série documentais, 2 álbuns, um podcast, um audiolivro com capítulos, um EPUB, um PDF, uma HQ e um mangá em CBZ, 7 fotos. 28 MB em 4 s; o repositório guarda o script, não os arquivos (10/11/2026).
- [x] **Servidor de teste** (`ferramentas/servidor_teste.py`): outra pasta de dados, porta 8097, uma biblioteca por subtipo, contas `admin`, `leitor` e `tocador`, **sem provedores da internet** (só `EnableInternetProviders` não bastava: o TMDB "identificou" um documentário de teste; é preciso deixar vazias as listas de provedores de cada tipo) (10/11/2026).
- [x] **Ponta a ponta** em `ferramentas/e2e/` (Playwright com pytest), nos dois layouts: fumaça, detalhe do filme, seções, player, painel de legendas e áudio, tela de carregando, e navegação por setas no modo TV. Falha também com erro de JavaScript na página. 40 casos (10/11/2026).
- [x] **Capturas de referência** e comparação automática (`ferramentas/e2e/visual.py`), com 3 telas (detalhe do filme nos dois layouts e grade de filmes); as outras entram junto com o módulo de cada tela (10/11/2026).
- [x] **Testes de componente:** Testing Library no `croma-web`, com `SectionTabs` (5 casos) e `SectionLinks` (4 casos) (10/11/2026).
- [x] **Chromium 85:** regra no `stylelint` que recusa `inset`, `aspect-ratio` e `:not(a, b)` em `src/components/croma/` e `src/themes/croma/`; o `escheck` (ES5) está no build do `verificar.sh` (10/11/2026).
- [x] **Fumaça no modo TV:** `test_navegacao_tv.py` abre 5 telas com `layout=tv` e anda só com as setas (10/11/2026).
- [x] **Referência** (10/11/2026): a verificação completa passou inteira, sem nenhuma falha herdada do Jellyfin: eslint do repositório todo (59 s), stylelint, tipos, Vitest, build com `es-check` (57 s), `dotnet test` do servidor inteiro (105 s), `dotnet format` (47 s) e 40 casos de ponta a ponta (189 s). Qualquer falha daqui em diante vem de uma mudança nova.
- [ ] **Navegador com H.264** nos testes (Chrome do sistema no lugar do Chromium do Playwright), para testar a reprodução direta; hoje o servidor converte em quase tudo.
- [ ] **Ambiente (ações do usuário):** remontar o **acervo só leitura** (`sudo mount -o remount,ro /dev/sdb1`; em 10/11/2026 estava em `rw`) e baixar o `jellyfin-ffmpeg` para `croma-servidor/ffmpeg/`.
- [ ] Decidir se o GitHub Actions volta a rodar nos forks só com os testes do Croma.

Testes do próprio módulo:

- [x] **E** fumaça: entrar, ver o Início, abrir um filme e tocar, no desktop e no modo TV (`test_fumaca.py`).
- [x] O `verificar.sh` falha de propósito com um erro plantado em cada camada: lint, tipo, teste, CSS proibido e ponta a ponta reprovaram (10/11/2026).

Pronto quando: um comando só diz se o projeto está inteiro.

### D01 · Seções e navegação

Feito: barra lateral com as seções, cabeçalho com abas, Resumo do Audiovisual, seção destacada no detalhe.

- [x] Cabeçalho da seção como no manual: rótulo mono `λ 580 nm · 5 FILMES · 1 SÉRIES`, nome em Archivo Expandida e o quadrado na cor (11/11/2026). Fotos fica sem λ (o magenta não é espectral). Código em `features/sections/counts.ts` e `useSectionCounts.ts`.
- [x] **Gêneros da seção inteira**, com a contagem por subtipo em cada gênero (`SectionGenresView`, `genres.ts`). Gêneros iguais de bibliotecas diferentes se juntam, sem contar acento ou caixa.
- [ ] **Coleções da seção inteira.** Depende da decisão do usuário sobre o dono das coleções (`specs/colecoes.md`); hoje a aba mostra as da biblioteca aberta.
- [ ] **Abas de apoio presas ao subtipo** (pedido do usuário, 05/12/2026; acontece em todas as seções). Hoje Resumo, Coleções e Gêneros do cabeçalho mostram os itens da **última biblioteca aberta**, que vem do `topParentId` da URL (`SectionTabs.tsx`, `getHeaderTabs`). Exemplo em Áudios: abrir Músicas e depois Coleções mostra as playlists de música; abrir Podcasts e depois Coleções mostra as coleções dos podcasts. A mesma aba muda de conteúdo conforme o caminho, sem nada na tela que indique isso. **O que o usuário quer:** desacoplar essas abas. O conteúdo vem do subtipo escolhido na barra lateral (Áudios › Músicas: só coleções de música; Áudios › Podcasts: só de podcast), e não do histórico de navegação. Ao implementar, confirmar com o usuário o desenho das abas: só as do subtipo escolhido ou as da seção com o subtipo indicado. Liga com o item anterior (coleções da seção inteira). Testes: **U** em `getHeaderTabs` e **E** abrindo Coleções a partir de cada subtipo.
- [?] Barra lateral: 240 px, barra de 4 px e fundo Grafite na ativa, subtipos com ícone sem cor. Conferido na captura (240 px, barra amarela, subtipos com ícone); falta medir a barra e a cor.
- [x] A lista de seções e subtipos do web confere com o catálogo do servidor (`test_catalogo.py`).
- [x] Editar o subtipo de uma biblioteca que já existe, pela tela: o campo já existia no editor; agora há teste (`test_subtipo_biblioteca.py`).
- [x] O cartão da biblioteca no painel mostra o subtipo ("Mangás") e não só o tipo do Jellyfin ("Livros") (13/11/2026; `LibraryCard.tsx`, teste em `test_painel.py`).

Testes:

- [x] **U** contagens do cabeçalho, gêneros somados e filtrados por letra (`counts.test.ts`, `genres.test.ts`). `getHeaderTabs` está exportada, falta o caso dedicado.
- [x] **U/E** seções do web contra o catálogo do servidor de teste.
- [x] **C** `SectionTabs` (agora com o rótulo), `SectionLinks`. `SectionSummaryView` (fileira vazia some, recomendações dos filmes).
- [x] **E** abas e cabeçalho das quatro seções, gêneros da seção, conta com uma só biblioteca (`test_acesso.py`), troca de subtipo.
- [x] **V** cabeçalho e barra lateral de cada seção (`cabecalho-*`).

### D02 · Componentes comuns

O que todas as seções usam. Fazer antes delas evita refazer.

- [x] **Capa gerada** (11/11/2026, `components/croma/generatedCover/`, ligada em `Media.tsx`; SVG que escala com o cartão; filmes, séries, temporadas, coleções, álbuns e livros; episódios mantêm o ícone). Era: 2:3 e 1:1, quadrado na cor da seção, título, autor em mono, faixa de 7 barras, com visto e progresso por cima.
- [~] **Cartões** (11/11/2026, `themes/croma/theme.scss`, `CardImageContainer.tsx` define `--croma-card-cor` pela seção do item): feitos o visto (quadrado na cor da seção com ✓ em Sinal), o progresso na cor da seção (era azul do Jellyfin), a etiqueta `+2` em mono e a borda Fósforo de 4 px ao passar o mouse. Faltam o título em Névoa nos vistos, a etiqueta de tipo (FILME/SÉRIE, módulo D05) e o botão de assistir ao passar o mouse.
- [x] **Avisos rápidos** (11/11/2026, `components/toast/toast.ts` reescrito sobre `components/croma/toast/toastQueue.ts`; callers antigos seguem como informação de 6 s): sucesso, informação e erro, com as durações do manual, até 3 empilhados.
- [x] **Carregando** geral (`components/loading/`: faixa do espectro com trecho aceso a 1,8 s, só depois de 300 ms, parada a 60% com movimento reduzido) e **cartões-esqueleto** (`components/croma/states/CardSkeletons.tsx`, usados no Resumo e nos Gêneros da seção; as outras telas ainda usam só o carregando geral) (11/11/2026).
- [x] **Vazio** (`components/croma/states/EmptyState.tsx`, aplicado pelo `NoItemsMessage`): moldura apagada, ícone do subtipo, "0 ITENS" e a ação principal. Falta passar o ícone e a ação em cada tela (11/11/2026).
- [x] **Alternar grade e lista** (11/11/2026, `apps/modern/features/libraries/components/ViewModeToggle.tsx`): seleção segmentada visível na barra da biblioteca (o escolhido em Fósforo com texto Sinal); o menu de configurações do Jellyfin continua com as opções de imagem e cartão.
- [~] Tema contra o manual (11/11/2026, `themes/croma/theme.scss`): feitos botões (principal, secundário, terciário com contorno de 2 px), foco em botão (fundo Fósforo e contorno de 4 px afastado 4 px), campos (contorno `#4A4B4F` sobre Sinal, rótulo mono), alternância (trilho Fósforo/Linha), abas (barra de 4 px) e título em Névoa nos vistos (`data-played` no `CardBox`). Falta conferir tudo na página de mostruário (V) e o seletor de passo; alternância sem o texto "Ligado/Desligado" ao lado.
- [x] **Movimento** (variáveis `--croma-dur-*` e `--croma-ease-enter` no tema, zeradas com movimento reduzido; falta aplicar nas telas antigas): durações e curva do manual como variáveis; tudo respeita `prefers-reduced-motion`.

Testes:

- [x] **U** capa gerada (proporção por tipo, título longo, cor da seção, sem autor); fila de avisos (limite de 3, durações, erro fica até a pessoa agir).
- [~] **C** cada componente nos estados (capa, avisos, esqueletos, vazio, alternador: feitos; falta o restante do tema).
- [~] **E** feitos (13/11/2026: `test_cartoes_foco.py`, moldura de foco inteira nos quatro lados e etiqueta de quantidade em Fósforo; a moldura é uma camada `::after` por dentro do cartão): capa gerada, alternador, aviso aparece e some (máx. 3, erro fica), movimento reduzido zera as durações. Falta biblioteca vazia.
- [~] **V** página de mostruário em `#/mostruario` (`apps/modern/routes/mostruario/`; botões, campo, avisos, capas, esqueletos e vazio) com referência `mostruario.png`. Falta comparar com a prancha 35 e acrescentar seletor de passo e alternância.

### D03 · Filmes: fecho

Feito: grade com filtros, detalhe completo (prancha 28), etiqueta da edição.

- [x] Galeria (prancha 09): colunas de 160 px no desktop (`themes/croma/theme.scss`), indicadores do D02 (11/11/2026). A TV (216 px) fica no T04.
- [x] Filtro por **resolução** (SD, HD, 4K, 3D; o painel ganhou o nome "Resolução"), além de gênero, ano e visto (11/11/2026).
- [x] Detalhe: etiqueta de classificação (número em mono sobre Fósforo) (11/11/2026).
- [~] Lista de edições: `editions.ts` ganhou Diretor, Versão do diretor, Sem cortes, Remasterizada e Final; ainda é lista fechada no web (vir do servidor fica para depois).

Testes:

- [~] **E** feitos: edição e classificação, sem elenco, favoritar e marcar como visto, filtros de resolução, largura da galeria. Faltam: com progresso, com mais de uma versão, sem fundo.
- [x] **U** falha do `PlaybackInfo` na ficha do arquivo (05/12/2026, `fetchPlaybackKind` em `detailFooter.ts`): o servidor falhar, não responder ou não trazer a versão só deixa a linha de reprodução escondida.
- [~] **V** grade e detalhe têm referências próprias; falta compará-las com as pranchas 09 e 28.

### D04 · Séries e episódios

Feito: fita de episódios e kicker no detalhe da série. O leitor do Baú para séries já existe no servidor.

- [ ] Biblioteca de Séries do acervo criada e varrida.
- [~] Galeria de séries (prancha 10): a etiqueta `+N` já aparece (11/11/2026). Falta o formato 16:9 do manual: hoje o cartão sem arte sai quadrado e a capa gerada só tem 2:3 e 1:1.
- [ ] Resto do detalhe da série e a página da temporada no visual do manual.
- [-] **Música tema na tela da série** (ideia do usuário, 14/11/2026, **guardada: não entra na esteira agora**; é como o Plex faz): ao abrir a tela inicial de uma série específica, toca baixinho o tema dela, com entrada e saída suaves, e para ao sair da página ou ao dar play. O Jellyfin já tem a base: o ajuste "Tocar músicas tema" (`enableThemeSongs`, **desligado por padrão**) e `components/themeMediaPlayer.js`, que usa o `theme.mp3` da pasta da série. A fazer: ligar por padrão no Croma; volume baixo e fade; não tocar quando já há algo tocando; deixar o botão de silenciar na página; decidir de onde vem o arquivo do tema (o padrão Baú ainda não prevê `theme.mp3`: perguntar ao DL_HERMES). Teste e2e: abre a página da série e o tema começa; dar play o silencia.
- [~] **Detalhe do episódio** (prancha 29, 11/11/2026): kicker `EPISÓDIO · T1 E02`, imagem 16:9 na moldura e "Mais da temporada". Falta a lista com o episódio atual em Grafite.
- [x] Faixa de baixo (ficha técnica e arquivo) para o episódio (11/11/2026; sem "Parecidos na biblioteca").

Testes:

- [x] **U** fita com especiais e com temporada sem episódios (`episodeStrip.test.ts`, 10 testes; 13/11/2026).
- [~] **E** feitos (`test_series.py`): série sem nada visto, pela metade e toda vista; "Próximo: T1 E02"; kicker e arquivo do episódio. Falta o episódio novo depois da última vez que a pessoa assistiu.
- [~] **V** referências `grade-series`, `detalhe-serie` e `detalhe-episodio`; falta compará-las com as pranchas 10 e 29.

### D05 · Documentários

- [x] Aba **Documentários** que junta as bibliotecas de filmes e de séries documentais numa grade só, com a etiqueta FILME ou SÉRIE (11/11/2026: `sections/components/GroupedItemsView.tsx`, parâmetro `group=documentaries` na URL; a barra lateral ainda lista as duas bibliotecas; a etiqueta é o `showKindLabel` dos cartões, reaproveitável na busca e no Início).
- [x] Novidades de documentários no Resumo (uma fileira "Novidades" por biblioteca documental, já vinda do D01).

Testes:

- [x] **U** junção e ordenação das duas bibliotecas (`grouped.test.ts`); aba única (`sections.test.ts`).
- [ ] **S** já existe: documentários não entram nas visões agrupadas de filmes.
- [x] **E** `test_documentarios.py`: uma aba só, filme e série com etiqueta, filme documental fora de Filmes, visual.

### D06 · Player de vídeo: complementos

Feito: OSD (pranchas 11 e 12), painel de legendas e áudio (36), tela de carregando (38).

- [~] **Próximo episódio** (prancha 37, 11/11/2026, `components/upnextdialog/` + `components/croma/upNext/`): cartão em Sinal com a moldura Fósforo, kicker `PRÓXIMO · T2 E01`, barra de contagem na cor da série que esvazia, "Assistir agora" em foco. Falta o vídeo encolher para a moldura e a contagem usa o tempo que o Jellyfin dá (30 a 40 s), não 8 s.
- [~] **Pular abertura** (11/11/2026, `components/playback/skipsegment.ts` + `components/croma/skip/`): botão claro em Fósforo, já em foco também no desktop, some 1 s depois do fim da abertura. As marcações vêm do plugin Intro Skipper (S05, confirmado em 13/11/2026 no servidor real). O botão sobe acima da linha do tempo quando a barra do player está aberta (`skip-button-container-osd`); teste e2e da posição feito (14/11/2026); o teste simula a resposta do servidor.
- [~] **Aba Imagem** do painel (15/11/2026, pranchas 52 e 53 aprovadas; `components/croma/trackPanel/`): abas "Legendas e áudio" e "Imagem" (a ativa leva a barra amarela); a aba tem **Proporção** (`Original · Preencher · Esticar`, as proporções que o player oferece) e **Restaurar** (terciário, contorno de 2 px). Brilho, contraste e saturação **não foram feitos**: só o mpv do app muda a imagem de verdade (decisão do I02); entram quando o app expuser isso (D20). Testes: `trackPanel.test.ts` e `test_painel_faixas.py` (troca a proporção, confere o `object-fit` do vídeo, restaura).
- [ ] Miniatura na busca: depende do trickplay fora do acervo (S05).

Testes:

- [x] **U** código do episódio e barra da contagem (`upNext.test.ts`); janela do botão de pular (`skipWindow.test.ts`).
- [~] **E** `test_player.py` (13/11/2026): tocar, pausar, −10 e +30, capítulo seguinte e anterior, buscar, sair e voltar no ponto (a página mostra "Do início"; o teste baixa `MinResumeDurationSeconds` porque a mídia tem 40 s e limpa o ponto no fim). Painel de legendas e áudio e carregando já tinham testes. O painel já tem tamanho, fundo e atraso das legendas; testes e2e feitos em 14/11/2026 (clicar fora fecha; atraso de 0,1 em 0,1; **achado e corrigido:** o painel mostrava o atraso uma pressão atrás, porque o player aplica com debounce de 100 ms).
- [x] **E** `test_proximo_episodio.py`: cartão do próximo com código e foco, "Assistir agora" abre o próximo, ocultar cancela, pular a abertura (o terceiro episódio da mídia de teste tem 620 s porque o Jellyfin só mostra o cartão em vídeos de 10 min ou mais). Falta o fim natural do episódio.
- [~] **E** chips de reprodução direta (MP4 H.264: selo "Reprodução direta") e de conversão (HEVC: "Convertendo no servidor") feitos em `test_player.py`. Falta a conversão só do áudio (precisa de mídia com áudio que o navegador não toca).

### D07 · App desktop: primeira versão

Objetivo: o Croma abrindo no app, com o player do Croma tocando pelo mpv, o quanto antes.

- [x] Compilar o `croma-desktop` no Linux (feito até 12/11/2026: `build/src/croma-desktop` roda e `ctest` passa, 4 de 4). Falta abri-lo com janela e servidor para conferir (item abaixo). Acervo de Filmes está em `/dev/sdd1` montado `rw`; remontar só leitura: `sudo mount -o remount,ro /dev/sdd1`.
- [~] Marca mínima (11/11/2026, commit `d057f42` do croma-desktop): nome "Croma" (`NameConfiguration.cmake`, `nativeshell.js`), logotipo e cores na tela de conexão. Falta o ícone do app (`resources/`, `deployment/`) e conferir tudo compilado.
- [x] **Desligar o aviso de atualização**: `native/updatePlugin.js` ficou sem consulta (11/11/2026; não compilado ainda).
- [ ] Conferir o player do Croma com o `mpvVideoPlayer.js`:
  - eventos `waiting` e `playing` (tela de carregando) e trechos carregados na linha do tempo;
  - chips e selo: o mpv toca quase tudo direto, então "Reprodução direta" deve ser a regra;
  - **estilo da legenda:** quem desenha a legenda é o mpv, então tamanho e fundo do painel podem não ter efeito; descobrir e decidir (aplicar no mpv ou esconder as opções no app);
  - atraso da legenda e troca de faixas.

Testes:

- [ ] **U** os 4 testes do `croma-desktop` (CTest) continuam passando.
- [ ] **M** lista de conferência no app: conectar, entrar, abrir um filme, tocar um HEVC 4K com HDR e áudio de vários canais, trocar legenda e áudio, buscar, tela cheia, sair e voltar no ponto.
- [ ] O que o mpv fizer diferente do navegador vira item do D06, do D11 ou do D20.

### D08 · Início

- [~] Tela inicial (pranchas 04 e 15) no visual do manual (11/11/2026): sem a fileira "Minha mídia" no desktop (`cromaFeatures.homeLibraryTiles`), "Continuar" e "A seguir" primeiro com o rótulo de tipo na cor da seção (`SÉRIE · DARK · T2 E06`, opção `showTypeLabel` dos cartões, nos dois construtores), novidades na ordem das seções e capa gerada nos itens sem arte. Falta o cabeçalho de cada fileira com o quadrado da seção e a conferência contra a prancha 15.
- [x] Opções da tela inicial (Ajustes) sem as fileiras que saíram: sem TV ao vivo e, no desktop, sem "Minha mídia" (13/11/2026; `homeScreenSettings.js`, teste em `test_inicio.py`).

Testes:

- [~] **U** rótulo de tipo (`typeLabel.test.ts`), ordem das bibliotecas (`sortViewsBySection`), fileira de bibliotecas escondida. Falta: nunca pôster e capa quadrada na mesma fileira.
- [~] **E** `test_inicio.py`: sem Minha mídia, rótulo na cor da seção, ordem das novidades, capa gerada. Falta conta nova (Início vazio) e itens pela metade de três seções.
- [~] **V** referência `inicio.png`; falta comparar com a prancha 15.

### D09 · Busca

- [~] Resultados agrupados por seção (11/11/2026, `apps/modern/features/search/searchGroups.ts` + `SearchGroupHeader`): Audiovisual, Áudios, Leitura, Fotos e o resto; dentro do grupo seguem as fileiras por tipo do Jellyfin (Filmes, Séries, Episódios). Falta separar por subtipo da biblioteca (documentários, podcasts), que a busca ainda não sabe.
- [x] Atalho `Ctrl K` (`useSearchShortcut`, no `AppLayout`) e campo de 72 px com a linha de base Fósforo (11/11/2026).
- [x] Sem resultados: "0" grande, "Nada com “termo”" e chips das seções (`SearchEmpty`, 11/11/2026). As sugestões são só as seções; sugestões de termos ficam para depois.

Testes:

- [x] **U** agrupamento, ordem e "outros" (`searchGroups.test.ts`); atalho (`useSearchShortcut.test.ts`).
- [x] **E** `test_busca.py`: resultados por seção, sem resultado, `Ctrl K`, abrir e voltar.
- [~] **V** referências `busca-resultados` e `busca-vazia`; falta comparar com a prancha 33.

### D10 · Coleções

- [x] **Rever a `specs/colecoes.md` antes** (S04, 12/11/2026): o dono é campo do modelo, não tag reservada.
- [x] Coleção com dono (13/11/2026): aba Coleções lista só as da biblioteca (`GET /Collections?ownerLibraryId=`); "Nova coleção" cria com a biblioteca; "Adicionar à coleção" só lista as do dono do item; coleções do Baú com dono; seletor "Exibir como: Pôster | Miniatura" na página da coleção (só quem gerencia coleções; gravado no servidor); modo por biblioteca na aba Coleções (caixa no editor de bibliotecas, `LibraryOptions.CollectionsUseThumbnails`); a biblioteca "Coleções" global sai das visões do usuário. Capa gerada em 16:9 como último recurso nos cartões horizontais (`getCoverSpec(item, landscape)`; `test_colecao_sem_arte_usa_a_capa_gerada_em_16_9`).

Testes:

- [ ] **S** gravação, validação e consulta por dono; migração numa cópia do banco.
- [x] **U** escolha do formato (pôster ou miniatura) e a ordem de arte de reserva (`collectionDisplay.test.ts`).
- [x] **E** `test_colecoes.py` (lista da biblioteca, itens do dono, recusa de outra biblioteca) passa, inclusive mudar o modo da coleção, gravá-lo e esconder o seletor de quem não gerencia, o modo por biblioteca e a ausência da tela global.

### D11 · Músicas

- [x] **Coleções da biblioteca de músicas em formato quadrado** (14/11/2026, pedido do usuário): a aba Coleções de uma biblioteca de músicas (playlists, trilhas, artistas) usa o cartão quadrado do álbum, com pôster ou miniatura (`getCollectionShape(…, isMusicLibrary)`, `ItemsView.tsx`; teste unitário). Falta conferir no navegador depois do próximo build.
- [x] **Visão quadrada nas coleções** (14/11/2026, pedido do usuário): o controle "Exibir como" de cada coleção ganhou **Quadrado**, além de Pôster e Miniatura, e vem como padrão nas coleções de biblioteca de músicas. Servidor: `CollectionDisplayShape` (`BoxSet.DisplayShape`, `GetCollectionDisplayShape`, `POST /Collections/{id}/DisplayMode?shape=`, `CollectionDisplayShape` no DTO); web: `displaySwitch.ts` e `getCollectionItemsShape`. Testes passando: unitários do web (`collectionDisplay.test.ts`), e2e do servidor (`test_bau.py`, 24, com o padrão quadrado em música) e do web (`test_colecoes.py`, com o botão Quadrado). Servidor publicado em `compilado/` e web com build novo. Sem contador sobre a capa das coleções de músicas.
Nada feito no visual do Croma. O Jellyfin já tem as bibliotecas, a fila e as letras.

- [x] Abas e Resumo da seção **Áudios** (já vinham do D01; referência `galeria-albuns`).
- [~] **Página do álbum** (14/11/2026, prancha 17): kicker `ÁLBUM · λ 530 nm` com o quadrado verde, título em Archivo Expandida, informações `1973 · 10 faixas · 42:52` em mono, botões Tocar / Aleatório / Rádio do álbum (`isAlbumDetail`, `cromaDetailAudio`). Lista de faixas feita (14/11/2026): número em mono de dois dígitos (`01`), duração em mono, ações só no foco/mouse e a faixa que toca em verde com o mini equalizador (`components/croma/albumTracks`, teste e2e). Falta as playlists por faixa do espectro embaixo da capa e o `FLAC 24/96` (o servidor não dá o formato do álbum). Biblioteca real de músicas criada pelo usuário (54 coleções, 1.339 faixas, conferida: nada gravado no acervo); faixas sem álbum/artista são lacuna conhecida da fonte (Spotify), não bug.
- [x] Galeria e artista (pranchas 20 e 21, 15/11/2026): o **Resumo de Áudios** tem as fileiras Adicionados recentemente, Artistas e Playlists Croma (só bibliotecas do subtipo Músicas; `OwnedCollections` em `useFetchItems`, `summary.ts`). **Capa do artista** sem foto: mosaico com os dois primeiros álbuns separados por um fio Fósforo, ou a capa do álbum quando há um só, com a etiqueta FOTO/MOSAICO/CAPA; sem arte nenhuma, a capa gerada (`components/croma/artistCover/`, preenchida depois pelo `MutationObserver`). **Página do artista**: kicker `ARTISTA · 2 ÁLBUNS · 22 FAIXAS`, botões Tocar tudo / Aleatório / Rádio do artista, **Mais tocadas** (5 faixas por execuções) e **Na biblioteca** (`components/croma/artistPage/`). Testes: `artistCover` e `artistKicker` (unitários), `test_musicas.py` (resumo, fallback, mosaico simulado, página do artista). Falta só a etiqueta FOTO (foto do artista não tem etiqueta ainda) e ver com a biblioteca real.
- [x] **Tocando agora** (prancha 18, 15/11/2026, `components/croma/nowPlaying/`, só nas faixas de música): kicker `MÚSICA · TOCANDO AGORA`, linha `FAIXA 1 DE 3 · ÁLBUM · ANO` em mono, título em Archivo Expandida 800 e artista, analisador com a legenda `GRAVES · 700 nm … AGUDOS · 380 nm`, **A seguir** (as duas próximas faixas) sob a capa, tempo que falta `−4:22 · 6:53`, chips do formato do áudio (`FLAC 24/96` ou `MP3 320`, `Estéreo`, `Reprodução direta`) e a fila de Jellyfin embaixo. Textos puros testados em `nowPlayingText.test.ts`; `test_musicas.py` cobre a tela. O formato da faixa aparece aqui; **o do álbum na página do álbum continua pendente** (a lista de faixas não traz `MediaStreams`).
- [~] **Analisador de espectro** (11/11/2026: `components/croma/analyzer/`, canvas de 32 colunas com cor pela frequência e marca de pico na tela Tocando agora; o `htmlAudioPlayer` agora sempre monta o grafo Web Audio com um `AnalyserNode`). Funciona no navegador; **no app falta a ponte** do mpv. O web não tinha nenhum. No navegador sai do Web Audio; **no app o som passa pelo mpv**, que não entrega as amostras à interface: precisa de uma ponte nativa ou de outra saída (decidir depois do D07).
- [~] **Mini player** fixo embaixo, com o progresso em espectro (11/11/2026: linha do tempo em espectro e volume em Fósforo, sem o azul do Jellyfin, na barra e na tela Tocando agora). Falta o layout da prancha.
- [x] Capas de playlist geradas (14/11/2026, `generatedCover/spectrum.ts`, 7 testes): 7 barras com as cores de uma faixa do espectro a 75% e placa Sinal com o nome e `λ 590–700 nm`. Decisão minha, a confirmar: as faixas do manual (Mix Croma, Graves, Foco, Verde) valem pelo nome; as demais playlists ganham uma faixa de 100 a 200 nm calculada do nome (estável). Vale para `Playlist` e para coleção com a tag `playlist` (só quando o cartão traz `Tags`). Falta decidir como cada faixa musical entra numa "playlist Croma" por faixa do espectro (o bloco embaixo da capa do álbum, prancha 17): não há regra especificada.

Testes:

- [~] **U** cor de cada coluna do analisador pela frequência e o pico (`analyzer.test.ts`); escolha da capa do artista; faixa de espectro de cada playlist.
- [ ] **C** mini player e linha de faixa nos estados (tocando, pausado, sem capa).
- [~] **E** `test_musicas.py`: espectro e Fósforo no player, o analisador desenha. Falta trocar de faixa, fila e o mini player ao navegar.
- [ ] **M** no app: som pelo mpv, teclas de mídia, analisador.
- [ ] **V** pranchas 17, 18, 20 e 21.

### D12 · Falado: podcasts e audiolivros

Pranchas 40 a 44 aprovadas (14/11/2026). **Dados:** o padrão de podcasts foi aplicado no acervo em 15/11/2026 (NerdCast, 53 episódios); o leitor no servidor foi feito em 20/11/2026 (S08). Audiolivros seguem sem acervo (P22).

- [x] **Galeria e página do programa** (15/11/2026, `components/croma/program/`, `ItemsView`, `list.js`): os programas são capas quadradas com `3 episódios · 3 novos`; a pasta de uma biblioteca do subtipo Podcasts abre a **página do programa** (capa na moldura, kicker `PODCAST · ÁUDIOS`, nome, "Ouvir o mais novo") com os episódios do mais novo ao mais antigo (data `12 NOV 2026`, duração `48 MIN`, estado novo / em andamento com barra e "faltam 12 min" / ouvido com ✓ e título em Cinza médio) e "Mostrar episódios antigos" depois de 20. O botão "Seguir" da prancha **não foi feito**: depende do feed por assinatura (Etapa 4). O autor e a descrição vêm dos metadados da pasta (hoje o `program.json` ainda não é lido: P21).
- [x] **Player falado** (15/11/2026, `components/croma/spoken/`, sobre o "Tocando agora", só nos itens `AudioBook`): sem analisador; pulos `−30 s −15 s +15 s +30 s`; velocidade de 0,8× a 2× em passos de 0,1 (menu) com o tempo que falta já corrigido (`1,5× · faltam 32 min`); temporizador (fim do capítulo, 15, 30, 60 min, desligado) com o chip `DORMIR EM 14:20`; capítulos (menu e marcas na linha do tempo); linha `EPISÓDIO 1 DE 3 · PROGRAMA`. Falta o mini player com a velocidade ao lado da pausa e as "notas do episódio" quando não há capítulos.
- [x] **Continuar ouvindo** (prancha 44): fileira no Resumo de Áudios, com os episódios e audiolivros em andamento e `faltam 3 h 12 min` (`SectionType`, `listeningLeft`). Falta a fileira no Início (D08).

Testes:

- [x] **U** tempo restante com a velocidade; temporizador (fim do capítulo, 15, 30 e 60 min); ordem dos episódios; data e duração; contagens do programa (`spoken.test.ts`, 19 testes).
- [~] **E** `test_falado.py` (15/11/2026): controles sem analisador, menu de velocidade e a velocidade do áudio, as cinco opções do temporizador e a contagem, pulo de 15 s, galeria com `3 episódios · 3 novos`, página do programa e "Continuar ouvindo". Falta: sair e voltar no ponto e o temporizador pausar na hora (precisa de relógio falso).

### D13 · Leitura

Pranchas 45 e 46 (leitor de HQ e mangá) aprovadas em 14/11/2026. **Dados:** o padrão de livros foi aplicado no acervo em 15/11/2026 (23 livros, com série no `book.json`); o leitor no servidor foi feito em 20/11/2026 (S08). HQs e mangás seguem como proposta (P24, P25); a interface usa mídia de teste.

- [~] **Resumo de Leitura** (15/11/2026, prancha 48): "Continuar lendo" (livros, HQs e mangás em andamento) e "Adicionados recentemente" de cada biblioteca (`summary.ts`, `getReadingRows`). Falta: o texto `VOL. 3 · P. 45 DE 180` nos cartões e as grades agrupadas por série nas abas (dependem de a obra trazer série e número: P23 a P25).
- [ ] Leitor de EPUB e de PDF (prancha 27): temas Escuro e Papel, coluna de 1040 px, progresso azul com página e tempo restante.
- [x] **Leitor de HQ e mangá** (15/11/2026, `components/croma/comics/` sobre o `comicsPlayer` do Jellyfin): **mangá da direita para a esquerda por padrão** pelo subtipo da biblioteca (o que o usuário escolher para a obra vale); **página dupla** no desktop com a **capa sozinha à direita**; barra de cima com o título e `VOL. 1 · P. 1 DE 6`; barra de baixo com a linha de progresso azul e a marca em Fósforo (invertida no mangá) e `LER ← DA DIREITA` / `LER → DA ESQUERDA`. Falta: miniaturas (fita de páginas), "Próximo volume" no fim, miniatura ao passar na linha e o ajuste à altura ou largura.

Testes:

- [x] **U** direção pelo subtipo; tecla que avança em cada direção; pares da página dupla (capa sozinha); texto do progresso (`comics.test.ts`, 13 testes).
- [~] **E** `test_leitura.py`: HQ abre com `VOL. 1 · P. 1 DE 6` e `LER → DA ESQUERDA`; mangá abre `LER ← DA DIREITA` com `dir=rtl`; Resumo com "Continuar lendo". Falta: virar páginas, fechar e voltar na mesma página, e o EPUB e o PDF (leitor da prancha 27, temas Escuro e Papel).
- [ ] **V** pranchas 26 e 27.

### D14 · Fotos

O Croma serve fotos e vídeos com a varredura padrão do Jellyfin. As bibliotecas Vídeos e Galeria do acervo ficam fora (veja "Fora do escopo").

- [x] Grade justificada com agrupamento por mês (prancha 24), favorita com o quadrado magenta, etiqueta de vídeo "▶ 0:42" (11/11/2026, `apps/modern/features/photos/`; é a aba Fotos da biblioteca e junta os álbuns; a aba de pastas continua). Falta o teste da etiqueta de vídeo (a mídia de teste não tem vídeo na biblioteca de fotos) e a data vem do `DateCreated` do servidor.
- [x] Visualizador (prancha 25, 13/11/2026; linha de dados com data, câmera e EXIF sobre a fita, `getPhotoInfoLine`; barra de baixo com Apresentação, Girar, Informações e Favorita, gravada no servidor): linha "FOTOS · 3 DE 48 · ÁLBUM" com o quadrado magenta e a fita de até 9 miniaturas com a foto atual em Fósforo, que acompanha as setas e leva à foto ao clicar (`components/croma/photoViewer/`, ligado em `components/slideshow/slideshow.js`; só desktop). Falta: a barra de baixo com data, EXIF e os botões (Apresentação, Girar, Informações, Favorita).

Testes:

- [x] **U** a conta da grade justificada e o agrupamento por mês (`justified.test.ts`, `months.test.ts`).
- [~] **E** `test_fotos.py`: grade por mês, fileiras fecham a largura, favorita, abrir uma foto. Visualizador e avançar: feitos (`test_fotos.py`).
- [~] **V** referência `galeria-fotos`; falta comparar com a prancha 24 e fazer a 25.

### D15 · Tags

Decisões de `specs/tags.md` tomadas em 13/11/2026: **salvas só no Jellyfin**, **em todas as bibliotecas**, sem níveis. Pode ser implementado. **Níveis: decidido em 13/11/2026, não existem no Croma** (eram do conteúdo do disco Worm Hole, fora do escopo). A spec precisa de revisão: ela se apoiava nas bibliotecas que saíram do Croma.

- [x] Lógica pura portada do v1 para `croma-web/src/components/croma/tags/` (13/11/2026): normalização, sugestões (`tagPicker`), edição em massa (`bulkEdit`), modo "todas" no cliente, URL da pesquisa e trava do campo Tags (`tagsApi.ts`: `withTags` põe `Tags` em `LockedFields`).
- [x] Interface (14/11/2026): **editar tags** no menu da seleção (segurar o botão do mouse sobre um cartão; só administrador): mostra as tags em comum, adiciona/remove para todos, com sugestões e a trava do campo Tags (`components/croma/tags/tagsEditor.js`). **Filtro por tags** com a opção "Ter todas as tags escolhidas" (`Filters.TagsMatchAll`, enviado como `tagsMatchAll`; servidor: `InternalItemsQuery.TagsMatchAll`). [ver abaixo] Falta: sugestões no editor de metadados de um item só (hoje usa a lista padrão do Jellyfin) e o script de backup e importação dos JSONs do v1.

Testes:

- [x] **U** `tags.test.ts` e `tagsApi.test.ts` (18 testes: normalização, sugestões, edição em massa, trava, modo todas/qualquer, URL).
- [x] **S** filtro de tags qualquer/todas e **atualizar metadados com "substituir existentes" não apaga as tags editadas** quando o campo Tags está travado (`e2e_servidor/test_bau.py`, 15/11/2026).
- [x] **E** `test_tags.py`: filtrar por duas tags (qualquer e todas) e editar as tags de dois filmes de uma vez (14/11/2026); o editor de **um item** pergunta a tag com a lista das que já existem (15/11/2026, `tagPrompt.js`, ligado em `metadataEditor.js`).
- [x] **Script de backup e importação do v1** (15/11/2026, `ferramentas/tags_v1.py`, 5 testes em `test_tags_v1.py`): `exportar` guarda as tags do Jellyfin num JSON; `importar --v1 PASTA` mostra o que viria dos `metadados/colecao.json` e `fotos.json` do v1 (nada é gravado) e, com `--aplicar`, junta as tags ao que o item já tem e trava o campo Tags. Conferido num servidor de teste (a pasta do v1 só é lida).

### D16 · Entrada e conta

- [x] **Abertura** (prancha 30, 11/11/2026, `index.html` + `styles/site.scss`): moldura desenhada em 450 ms, barras a cada 100 ms, "CROMA" e status em mono, 1,9 s no total; movimento reduzido mostra o estado final.
- [ ] **Servidor** (prancha 32): escolher e adicionar, com a varredura de servidores.
- [~] Entrar e **perfis** (prancha 31, 11/11/2026): avatar de barras com a inicial (`components/croma/avatar/`), convidado em Grafite. Código de autorização (Quick Connect) em mono grande com barra de validade de 6 px que fica vermelha aos 20% (`components/croma/quickConnect/`, 12/11/2026).

Testes:

- [~] **U** barras do avatar pelo perfil (`avatar.test.ts`) e a validade do código (`validity.test.ts`).
- [~] **E** `test_entrada.py` (avatares, senha errada, entrar e sair) e `test_abertura.py` (sequência de 1,9 s, movimento reduzido). Quick Connect testado (código de 6 dígitos, barra de 6 px). Falta trocar de perfil e o primeiro acesso.
- [ ] **V** pranchas 30, 31 e 32.

### D17 · Ajustes e calibração

- [~] **Ajustes** (prancha 34): alternância com o trilho Fósforo/Linha e botão de calibrar (11/11/2026). Componentes da prancha: linha "Calibrar a tela" com as barras e "Abrir ›" (`CalibrationRow`), seleção segmentada (`SegmentedField`, usada no modo de exibição) e seletor de passo (`StepperField`, usado no tempo do descanso), em `apps/modern/features/preferences/` (12/11/2026). **Menu lateral** (13/11/2026): Perfil, Reprodução, Legendas, Exibição, Tela inicial e Controles, fixo ao lado da barra lateral nas telas de ajustes (`SettingsMenu`, `utils/settingsMenu.ts`, montado no `AppLayout`; só no desktop; testes `settingsMenu.test.ts` e `test_ajustes_menu.py`, referência `ajustes-menu`). A prancha tem também Áudio, Descanso de tela, Servidor e Sobre, que ainda não são telas separadas no Jellyfin (ficam em Reprodução e Exibição). Falta: os demais campos no formato da prancha.
- [x] **Tela de calibração** (prancha 03, 11/11/2026, `apps/modern/features/calibration/` e rota `/calibration`, aberta por "Calibrar a tela" nos ajustes de exibição): Brilho (PLUGE), Contraste e Cor (só azul), com as cores reais do padrão.

Testes:

- [x] **U** os valores das barras e do PLUGE de cada etapa (`calibration.test.ts`).
- [x] **E** `test_calibracao.py`: as três etapas e uma preferência que vale depois de recarregar.
- [~] **E** `test_calibracao.py`: seletor de passo muda o descanso e vale depois de recarregar; linha de calibrar. **V** referências `calibracao-*` e `ajustes-exibicao`; falta compará-las com as pranchas 03 e 34.

### D18 · Espera e erro

- [x] **Descanso de tela** (pranchas 05 e 06, 11/11/2026, `plugins/logoScreensaver/` + `components/croma/screensaver/bounce.ts`): o símbolo cruza a tela, troca para a cor da barra seguinte a cada borda, desvia até 12° com o ângulo entre 25° e 65°, e no canto em cheio a moldura se enche de barras por 2,4 s. É o padrão (antes era desligado) e entra em 5 min; o Jellyfin já não o mostra com vídeo tocando.
- [x] **Sem sinal** (prancha 07, 11/11/2026, `components/croma/states/NoSignal.tsx`, ligado em `ConnectionErrorPage`): estática, linhas de varredura, faixa rolante, painel com a nova tentativa a cada 15 s e "Trocar servidor".
- [x] Textos de erro com a voz do manual (13/11/2026, seção 11): 19 mensagens de reprodução, lista e genéricas reescritas em `strings/pt-br.json` (dizem o que houve e o que fazer; "O servidor Croma não responde" no lugar de "erro de rede"). Teste `components/croma/voice/voz.test.ts` barra jargão, "por favor" e mensagens longas. As demais strings de erro (TV ao vivo, plugins, SyncPlay) ficam para a passada do D21.

Testes:

- [x] **U** movimento do descanso (`bounce.test.ts`) e contagem da nova tentativa (`retry.test.ts`).
- [~] **E** `test_sem_sinal.py` (chamadas do servidor abortadas na página, volta com "Tentar agora") e `test_descanso.py` (entra em 5 min com o relógio falso, anda, cobre a tela, tecla tira). Falta: o descanso não entra com vídeo tocando.

### D19 · Painel de administração

Só existe no desktop.

- [x] Telas do painel com o tema Croma, sem nome nem logo do Jellyfin (teste confere título, cabeçalho, gaveta e imagens; referência visual `painel-bibliotecas`; conferência com pranchas fica para o D21).
- [x] Campo "Conteúdo" do diálogo de biblioteca e a TV ao vivo escondida, cobertos por teste.

Testes:

- [x] **C** o campo (`librarySubtypes.test.ts`, `getCompatibleSubtypes`) "Conteúdo" lista só os subtipos do tipo escolhido.
- [x] **E** (`test_painel.py`, `test_subtipo_biblioteca.py`) subtipos de cada biblioteca, edição pelo diálogo, criação recusada com subtipo incompatível (criar de verdade deixa o item no servidor de teste), varredura; nenhuma entrada de TV ao vivo.

### D20 · App desktop: versão final

- [ ] Marca completa: `croma.ico`, instalador do Windows (`bundle/win/JellyfinDesktop.iss.in`), nomes das pastas de dados.
- [ ] **Barra de título própria**, escura, com o símbolo e o nome do servidor.
- [ ] Tela de conexão no visual do manual.
- [ ] O que o D07 e o D11 deixaram para o app (legenda no mpv, analisador).
- [ ] Teclas de mídia, integração com a barra de tarefas e tela cheia.
- [ ] Build e instalação no Windows (máquina CintraMan), com o servidor do S06.

Testes:

- [ ] **U** CTest, mais os testes das mudanças em C++.
- [ ] **M** roteiro de aceitação no Windows: instalar do zero, conectar, um fluxo de cada seção, desinstalar; atualizar por cima de uma versão anterior.

### D21 · Fechamento do desktop

- [ ] Roteiro de aceitação completo (todos os **E** e **M**) numa instalação limpa.
- [ ] Desempenho com o acervo real: grade, busca e abertura do detalhe.
- [~] Acessibilidade: foco visível em 20 paradas de Tab na tela inicial testado (`test_textos_acessibilidade.py`); movimento reduzido já testado nos módulos; falta percorrer todas as telas só pelo teclado.
- [~] Textos: nenhum "Jellyfin" nas telas do usuário e do painel (teste); o app se identifica como "Croma Web"; falta a revisão da voz do manual.
- [x] Licença: código GPL publicado, sem nome nem logo do Jellyfin no produto (seção 6 do `GUIA.md`).
- [x] Guia de instalação e uso em `croma-doc` (`GUIA.md`; revisar quando o D20 trouxer o instalador do Windows).

---

## Servidor (serve a todas as etapas)

| Módulo | O quê | Quem depende | Situação |
|---|---|---|---|
| S01 | Subtipo da biblioteca | todos | feito |
| S02 | Padrão Baú: filmes e séries | D03, D04 | feito, testes de ponta a ponta feitos |
| S03 | Padrão Baú: músicas | acervo de música no D11 | feito |
| S04 | Coleções com dono | D10 | feito |
| S05 | Marcações de abertura e trickplay | D06 | decisão |
| S06 | Servidor no Windows (CintraMan) | D20 | a fazer |
| S07 | Atualização para uma versão nova do Jellyfin | todas | ensaio a fazer |
| S08 | Padrão Baú: podcasts, livros e documentários | D05, D12, D13 | feito no servidor (podcasts, livros e temas dos documentários) |
| S09 | Acesso pelo Tailscale | D20, TV, celular | feito |

- **S01** — [x] testes: editar o subtipo (`400` quando não combina) e biblioteca antiga sem o campo, em `ferramentas/e2e_servidor/test_bau.py` (servidor descartável na porta 8098, passa no `verificar.sh`).
- **S02** — testes que faltam: [x] `BauCollectionsPostScanTask` (cria, acha pelo `uuid`, não duplica ao renomear, tira o item posto à mão, não apaga quando o arquivo some; `e2e_servidor/test_bau.py`); [x] `BauEpisodeProvider` (achado pelo `file`, vídeo fora da lista, especiais; `e2e_servidor/test_bau.py`); [x] varredura de uma pasta Baú de mentira de ponta a ponta (filmes e séries); [x] **somente leitura:** (conferido para filmes e séries em `test_bau.py`: a árvore fica idêntica depois de varrer) varrer e atualizar uma cópia e conferir que nenhum arquivo dela mudou.
- **S03** — [x] faixa (`BauAudioProvider`), capas da faixa e da coleção (`BauImageProvider`) e coleções a partir do `playlist.json` (`BauCollectionsPostScanTask`), 12/11/2026. Artista e álbum seguem as tags das faixas (o Baú não tem arquivo próprio deles). Testes: `BauMusicTests` e `e2e_servidor/test_bau.py`; conferido com uma cópia da coleção `avicii`. Detalhes em `specs/varredura-bau.md`.
- **S04** — [x] dono da coleção como campo do modelo (12–13/11/2026): `BoxSet.OwnerLibraryId`, DTO, `POST /Collections?ownerLibraryId=`, recusa (400) de item de outra biblioteca, `GET /Collections?ownerLibraryId=` (lista por dono), modo de exibição por coleção (`POST /Collections/{id}/DisplayMode?useThumbnails=`, `CollectionUseThumbnails` no DTO), Baú preenche o dono e `BoxSetOwnerPostScanTask` dá dono às coleções feitas à mão (biblioteca com a maioria dos itens). Testes em `e2e_servidor/test_bau.py`. Falta só a migração do banco real do usuário, que roda sozinha na próxima varredura.
- **S05** — decidido em 13/11/2026: **abertura pelo plugin Intro Skipper** (automático: capítulos do arquivo primeiro, depois comparação do áudio dos episódios; guarda no banco do servidor). [x] Plugin 12.0.6.0 (ABI 12.2, serve ao 12.4) instalado no servidor real por `croma-servidor/croma/scripts/instalar-plugins.sh` (MD5 conferido; os dados ficam fora do git). [ ] Reiniciar o servidor, ligar o plugin nas bibliotecas de séries e conferir as marcações numa série real. [ ] Comparar o áudio exige o `jellyfin-ffmpeg` (chromaprint) em `croma-servidor/ffmpeg/`. [x] Plugin não grava na pasta da mídia (13/11/2026: análise rodou no acervo real, 0 arquivos novos ou alterados, nenhum EDL; botão "Pular abertura" confirmado pelo usuário). **Trickplay** (miniaturas ao passar o mouse na linha do tempo, nada a ver com o ponto em que parou): obrigatório; `SaveTrickplayWithMedia` é falso por padrão, então as miniaturas ficam na pasta de dados do servidor; [x] opção travada em falso no modelo (`LibraryOptions.SaveTrickplayWithMedia`, com teste). [x] testado (14/11/2026, `e2e_servidor/test_trickplay.py`): mesmo pedindo salvar com a mídia, as miniaturas vão só para a pasta de dados e a pasta da mídia fica idêntica. [x] extração ligada nas bibliotecas Filmes e Séries do servidor real (`EnableTrickplayImageExtraction`; roda pela tarefa agendada, sem mexer na varredura). [x] **Conferido no navegador** (15/11/2026, `test_player.py::test_miniatura_da_linha_do_tempo_aparece_ao_passar_o_mouse`: o servidor de teste gera o trickplay pela tarefa `RefreshTrickplayImages` e a miniatura aparece sobre a linha do tempo com o capítulo e o tempo em mono, no visual do Croma). Falta só a miniatura na busca.
- **S06** — [ ] .NET SDK 10 no Windows, migrar a pasta para o layout novo, compilar, `jellyfin-ffmpeg`, trocar o binário oficial pelo fork. Teste **M**: subir, varrer uma biblioteca de teste, tocar.
- **S08** — padrões aplicados no acervo pelo DL_HERMES em 15/11/2026 (`Cosmos/Podcasts`, `Cosmos/Livros`, `Cosmos/Documentarios`). [x] **Podcasts** (20/11/2026, `BauPodcastProvider`): leitor do `program.json` (título, notas, `published_at`, número, participantes, capítulos, capa do programa e do episódio) e coleções de `Podcasts/collections/` (capítulos ainda não lidos: nenhum episódio do acervo tem); os 8 episódios de RPG ficam com data `null` (decisão do usuário, 20/11) e vão para o fim. [x] **Livros** (20/11/2026, `BauBookProvider`, antes do leitor de EPUB do Jellyfin): leitor do `book.json` (título, série e `series_index`, sinopse, tags, editora, autores, tradutores, ISBN, capa) e coleções. A pasta `collections/` não vira item (`BauCollectionsIgnoreRule`). [x] **Documentários** (20/11/2026): uma biblioteca só (decisão do usuário), hoje do tipo `movies`; `themes` viram gêneros (decisão do usuário, `BauMovieProvider`, testes em `BauMovieProviderTests`). Falta no web a aba Temas e a etiqueta do tema no pôster (D05). [x] **Criar biblioteca por seção e tipo** (20/11/2026, `mediaLibraryCreator`): primeiro a seção, depois o tipo; o tipo do Jellyfin vem do catálogo (teste em `e2e/test_subtipo_biblioteca.py`). [x] Testes: `BauPodcastAndBookTests` e `e2e_servidor/test_bau.py` (32 passando), com a árvore idêntica depois de varrer. Web: autor do programa vem do `program.json` (`getProgramAuthor`). [ ] Criar as bibliotecas Podcasts e Livros no servidor real (Áudios → Podcasts e Leitura → Livros, pasta inteira; depende do usuário, que é o administrador) e conferir na tela.
- **S09** — [x] `tailscale serve` em `https://fedora.tail9af647.ts.net:10000` para a 8096 (20/11/2026; detalhes em `CROMA.md`, "Acesso pelo Tailscale"). Conferido com o servidor de teste (informação pública, `/web/` e login). [ ] Conferir com o servidor real ligado e de um aparelho fora de casa (celular no 4G).
- **S07** — [ ] ensaiar o rebase da branch `croma` numa versão nova, com o `croma-web` junto, e rodar o `verificar.sh`.

## Identidade (serve a todas as etapas)

| Módulo | O quê | Quem depende |
|---|---|---|
| I01 | (descrições em `specs/pranchas-a-desenhar.md`, 13/11/2026; protótipos 40 a 53 gerados em 14/11/2026 e **aprovados pelo usuário** como visual, detalhes depois de implementado) Pranchas novas: páginas das seções com o Resumo, Documentários, página de programa de podcast, player falado, leitor de HQ e mangá | D05, D12, D13 |
| I02 | Decisões de prancha: conteúdo da aba Imagem do painel; prancha 38 sem tempo estimado nem velocidade da rede (o servidor não informa) | D06 |
| I03 | Teste dos geradores: rodar os scripts do zero e conferir que as pranchas saem iguais às versionadas. **Feito em parte** (13/11/2026): `ferramentas/test_geradores.py`, numa cópia temporária, confere os ícones SVG, os PNG dos SVG e os ícones do app (entra no `verificar.sh` completo). **Achado:** os tiles da TV versionados (`logos/app/tv/tile-*.png`: símbolo com a faixa embaixo e a palavra CROMA) não são o que o `gerar_icones_app.py` desenha (7 barras cheias); decidir qual vale. O `gerar_logotipo.py` fica de fora (precisa da fonte Archivo em TTF e do `fontTools`) | — |

---

## Etapa 2 — TV (planejada)

A TV usa o **layout legado** do `croma-web` (`.layout-tv`), então o menu e o Início são feitos de novo nele. O resto reaproveita a regra dos módulos do desktop e muda a apresentação: escala 2×, margens seguras de 96 e 54 px, foco de 8 px, um item em foco por vez.

| Módulo | O quê | Reaproveita |
|---|---|---|
| T00 | Ambiente: Tizen Studio, certificado Samsung, modo desenvolvedor da TV | — |
| T01 | Casca `croma-tizen`: nome, ids (`config.xml`), ícone e tile; empacotar o `dist/` no `.wgt` e instalar. As fontes do Croma continuam embutidas mesmo com `USE_SYSTEM_FONTS=1` | — |
| T02 | Base do modo TV: tema, escala, margens, foco, desempenho das animações no Chromium 85 | D02 |
| T03 | Menu no topo com as seções, Início e teclas coloridas | D01, D08 |
| T04 | Audiovisual: grades, detalhes com o menu reduzido, fita de episódios | D03 a D05 |
| T05 | Player na TV de verdade: o que toca direto (HEVC 4K HDR, áudios), OSD, painel, carregando, próximo episódio | D06 |
| T06 | Áudios: tocando agora, analisador, player falado | D11, D12 |
| T07 | Leitura: corpo de 32 px, setas seguindo a direção de leitura | D13 |
| T08 | Fotos: grade e visualizador pelo controle | D14 |
| T09 | Busca com o teclado da TV; formulários com as medidas do manual | D09, D17 |
| T10 | Abertura, perfis, servidor, calibração, descanso de tela e sem sinal | D16 a D18 |
| T11 | Fechamento: roteiro de aceitação na QN90B | todos |

Testes da etapa:

- **E** os roteiros do desktop ganham a versão do modo TV: 1920×1080, `layout=tv`, **só com as setas, OK e Voltar**. Cada tela prova que todo elemento é alcançável e que o foco nunca se perde.
- **E** tentar rodar esses roteiros num **Chromium 85** de verdade, além do navegador atual.
- **V** capturas de referência do modo TV contra as pranchas da TV.
- **M** lista de conferência na QN90B por módulo: escala e margens, foco, fontes, teclas do controle, reprodução direta de cada formato do acervo, fluidez.
- **U** e **C** são os mesmos do desktop: a regra é compartilhada.

## Etapa 3 — Celular (planejada)

**Decisão do usuário (05/12/2026): web completo primeiro, depois o app de celular em Dart.** A ordem passa a ser:

1. **Web responsivo completo:** desktop e celular no mesmo `croma-web`, com todas as interfaces e fluxos criados, revisados e testados (inclui a "Revisão da experiência no celular", abaixo). O M01 e o M02 viram trabalho do web, feito junto com a etapa 1.
2. **App de celular em Dart**, depois que o web estiver bem definido e testado. Ele implementa as telas e os fluxos do web; o web é a referência de comportamento, e os testes do web são a lista de conferência.

**Futuro: em conversa (05/12/2026).** Ainda não decidido:
- se o app em Dart substitui o M03 (casca `croma-android`, fork do jellyfin-android que carrega a interface web numa WebView) e o que fazer com o repositório `croma-android`;
- se o app em Dart é Flutter e se ele cobre só Android ou também iOS, desktop e TV;
- onde a TV (etapa 2) e o app desktop (`croma-desktop`, D07 e D20) ficam nessa ordem.


| Módulo | O quê |
|---|---|
| M01 | Web no layout móvel: 5 abas embaixo (Início, Audiovisual, Áudios, Leitura, Mais), subtipos em chips, margens de 20 px e áreas seguras, alvos de toque de 48 px |
| M02 | Telas próprias do celular (prancha 16 e 19): série com as abas de temporada, músicas com o mini player acima das abas, player em retrato |
| M03 | Casca `croma-android`: nome, `namespace`, ícones (já prontos em `logos/app/mobile/`), conexão ao servidor |
| M04 | Fechamento: roteiro de aceitação num aparelho |

### Revisão da experiência no celular (pedido do usuário, 05/12/2026)

O usuário usa o web no celular desde 21/11. Tudo funciona, mas a interface do celular é a do desktop com os mesmos controles e botões, só reacomodados: há coisas grandes demais e outras pequenas demais. Falta ajuste de experiência. Essa revisão adianta parte do M01 e do M02 e entra quando o usuário pedir.

- [ ] **Revisão geral do layout móvel:** percorrer todas as telas em 390×844 e medir o tamanho dos controles, dos textos e dos alvos de toque (48 px) contra as medidas do celular no manual. O celular não herda a densidade do desktop: cada tela decide o que mostra, o que esconde e em que tamanho. Começar por uma lista do que está grande demais e pequeno demais, tela por tela, com capturas, e combinar a ordem com o usuário.
- [ ] **"Tocando agora" no celular** (referência do usuário: o player do Spotify). Capa no centro, **menor do que a de hoje**. O fundo com a capa fica como está. Embaixo, o analisador de espectro (a "onda de som"), que **fica, mas mais baixo**, porque hoje ocupa espaço demais; depois a linha do tempo da música e os controles. Seguir as regras do manual (cantos vivos, moldura na capa, Fósforo no foco), e não o visual do Spotify: a referência é a organização da tela. Vale ver a prancha 19 (músicas no celular) antes.
- [ ] Testes: **E** em `ferramentas/e2e/` com o contexto de celular de 390 px (tamanho da capa e altura do analisador no "Tocando agora", alvos de toque de pelo menos 48 px nas telas revisadas) e **V** capturas de referência do celular.

Testes da etapa:

- **E** os roteiros em 390×844 com toque (emulação do Playwright).
- **U** os testes do `croma-android` (Gradle), `detekt` e o lint do Android.
- **M** lista de conferência num aparelho: gestos, giro da tela, reprodução em segundo plano, notificação de mídia.

## Etapa 4 — Depois

- [ ] Podcasts por assinatura de feed (plugin próprio no servidor; `specs/secoes.md`, decisão D2).
- [ ] **Calibração ampliada na TV** (ideia de 14/11/2026, **só documentada, não implementar por enquanto**): a calibração do desktop (D17, prancha 03) já existe. Para a QN90B, acrescentar a conferência da **margem segura** (96 px nas laterais, 54 px em cima e embaixo), a escala de cinzas e o **teste de áudio** (canal esquerdo e direito). Entra no T10, quando chegar a etapa da TV.
- [ ] Usos extras das telas especiais (ideia de 14/11/2026, sem prazo): varredura da biblioteca com as barras enchendo, fim do temporizador de dormir dos podcasts e página 404 no estilo do "Sem sinal" (prancha 07). O "Sem sinal" e o descanso de tela (pranchas 05 a 07) ficam como estão (D18).
- [ ] **Verificação da qualidade dos arquivos** (pedido do usuário, 09/11/2026; só depois do core): funcionalidades que conferem a qualidade dos arquivos do acervo. O escopo vai ser definido com o usuário e a spec vai para `specs/`. O bloco Arquivo do detalhe do filme já mostra parte desses dados.

---

## Feito até aqui

- **Repositórios** (05–07/11/2026): 9 repositórios na organização `Croma-plataform`, documentação em `croma-doc`, perfil em `.github`.
- **Identidade** (05–08/11/2026): v0.1 "Barras" oficial; manual revisto para as seções (cores, ícones, navegação); ícones copiados para o `croma-web`.
- **Servidor** (07–08/11/2026): fork na tag `v12.4`, build e script de inicialização no Linux; catálogo de seções e subtipos, campo nas opções da biblioteca, validação, visões do usuário e endpoint; padrão Baú para filmes e séries (metadados, imagens, legendas, coleções); correção que impede apagar imagens da pasta da mídia.
- **Web** (07–10/11/2026): tema e marca; TV ao vivo fora da interface (`cromaFeatures.liveTv`); campo "Conteúdo" no diálogo de biblioteca; barra lateral com as seções; cabeçalho com abas; Resumo que junta as bibliotecas; etiqueta da edição; fita de episódios; detalhe do filme completo (prancha 28: kicker, botões, progresso, ficha técnica, arquivo, parecidos); player (pranchas 11 e 12); painel de legendas e áudio (36); tela de carregando (38).
- **Decisões:** seções e subtipos, D1 a D4 (07/11/2026); foco em filmes e web (08/11/2026); campos de Vídeo, Áudio e Legendas fora do detalhe (09/11/2026); desktop primeiro (10/11/2026).

## Fora do escopo

- **TV ao vivo** (07/11/2026): continua documentada no manual e em `specs/secoes.md`, mas sai da interface. A barra vermelha fica reservada.
- **Android TV e iOS:** sem data.
- **Rolagem vertical (webtoon)** no leitor de quadrinhos.
- **Bibliotecas Vídeos e Galeria do acervo do usuário** (09/11/2026): por privacidade, terão uma aplicação dedicada, fora do Croma. O Croma continua servindo fotos e vídeos com a varredura padrão do Jellyfin.

## Decisões e ações do usuário

| O quê | Trava |
|---|---|
| Remontar o acervo só leitura | D00 |
| Aprovar a estrutura das bibliotecas de música no acervo | S03 (as telas não dependem) |
| De onde vêm as marcações de abertura; aceitar trickplay fora do acervo | S05, D06 |
| Conteúdo da aba Imagem do painel; manter ou ajustar a prancha 38 | I02, D06 |
| Legenda no app: aplicar o estilo no mpv ou esconder as opções | D07, D20 |
| Analisador de espectro no app (o mpv não entrega o som à interface) | D11, D20 |
| As três decisões de `specs/tags.md` | D15 |
| D5: vídeos caseiros e clipes (adiada) | D14 |
| Metadados dos filmes "Estendida" e do *Twin Peaks*; pasta Coleções para a conta `teste` | conferência das telas |
| Tizen Studio, certificado e modo desenvolvedor da TV | T00 |
| Escopo da verificação de qualidade dos arquivos | etapa 4 |
