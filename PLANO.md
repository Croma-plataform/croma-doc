# Plano de desenvolvimento

Roteiro do Croma, em **etapas por plataforma** e, dentro delas, em **módulos**. Cada módulo diz o que entrega e **quais testes o fecham**. Especificações em `specs/`; mapa do código em `CROMA.md`. Revisado e enxugado em 05/12/2026: o texto completo de antes, com o detalhe de cada item feito, está em `legado/PLANO-ate-2026-12-05.md`, e os registros das sessões em `legado/historico-sessoes.md`.

Marcas: `[x]` feito, `[~]` em parte, `[ ]` a fazer, `[?]` a conferir contra o manual, `[-]` guardado (não entra agora).

## Rumo (decisões do usuário)

- **Desktop primeiro** (10/11/2026): a etapa atual é a 1. "Desktop" é a interface web no layout de desktop (navegador e app) mais a casca `croma-desktop` (Qt WebEngine com mpv), para Windows.
- **Croma em uso** (20/11/2026): o usuário usa a versão web no computador e no celular antes da etapa da TV. Correções de uso entram quando ele pede.
- **Web completo primeiro, depois o app de celular em Dart** (05/12/2026): o `croma-web` vira o aplicativo inteiro, **totalmente responsivo no desktop e no celular**, com todas as interfaces e fluxos (muitos ainda não existem) criados, revisados e testados. Só depois vem o **app de celular nativo em Dart**, seguindo o web. A revisão do celular anda junto com o desktop, no web. O que isso muda na TV, no `croma-desktop` e no `croma-android` está em "Futuro: em conversa" (Etapa 3).

## Onde paramos (05/12/2026)

- **Último trabalho no código (05/12):**
  - teste da falha do `PlaybackInfo` (D03);
  - abas presas ao subtipo (D01, opção A);
  - aba Temas e etiqueta do tema (D05);
  - levantamento do celular e "Tocando agora" da música no celular (Etapa 3).

  **`verificar.sh` completo passou em 05/12/2026**, depois de duas correções nas ferramentas:
  - os dois testes de servidor descartável falavam com o mesmo servidor quando rodavam juntos; agora cada um usa `servidor_teste.instancia`;
  - o `resvg_py` e o `git-filter-repo` faltavam no Python 3.15 (`CROMA.md`, "Ferramentas").

  Resultado: Vitest 546, `dotnet test` sem falhas, E2E 241 e servidor descartável 33. O pico de memória foi de 6,3 GB, no build de produção; para iterar, o build de desenvolvimento gasta ~2,6 GB, mas muda as capturas **V**. O `dist/` tem o build de produção e **ainda não foi publicado no serviço**.
- **Próximo, no web:**
  1. revisão da experiência no celular (Etapa 3): o "Tocando agora" da música foi feito; seguem o player falado e os achados do levantamento, na ordem combinada com o usuário;
  2. D13 com dados reais (grades por série, `VOL. · P.`, leitor de EPUB e PDF).
  Depois, o app (D07 e D20).
- **Pendente do D11 ao D13:** mini player no layout da prancha (com a velocidade ao lado da pausa no falado), `FLAC 24/96` no álbum, playlists por faixa do espectro (aguarda a regra), leitor de EPUB e PDF, miniaturas e "Próximo volume" no leitor de HQ, `VOL. · P.` nos cartões. Dependem do app (D20): tela de servidor (D16) e brilho, contraste e saturação da aba Imagem (D06).
- **Depende do usuário:**
  - criar a biblioteca Livros no servidor real (a de Podcasts já existe);
  - conferir o acesso pelo 4G (S09);
  - remontar o disco do acervo só leitura;
  - trocar o avatar da organização no GitHub;
  - atualizar os metadados dos 4 filmes "Estendida" e do *Twin Peaks* ("Procurar por metadados ausentes"; se a tag não aparecer, "Substituir metadados existentes", **nunca as imagens**);
  - liberar a pasta Coleções para a conta `teste`;
  - `jellyfin-ffmpeg` (opcional).
- **Decisões do usuário em aberto:**
  - coleções da seção inteira (D01);
  - regra das playlists por faixa do espectro;
  - padrões de HQs e mangás no DL_HERMES (P24, P25);
  - MusicBrainz/TheAudioDB na biblioteca de músicas;
  - `FLAC 24/96` do álbum;
  - volta do GitHub Actions nos forks;
  - tiles da TV (I03);
  - D5, vídeos caseiros e clipes (adiada; `specs/secoes.md`);
  - os pontos de "Futuro: em conversa" (Etapa 3).
- **Adiado pelo usuário:** migrar o Tailscale para um nome por serviço (`CROMA.md`, "Acesso pelo Tailscale").

## Onde estamos

| Área | Situação |
|---|---|
| Identidade v0.1 "Barras" | Oficial. Pranchas 40 a 53 aprovadas (I01); I03 em parte |
| Servidor (`croma-servidor`) | Fork do Jellyfin v12.4 **em uso** no Linux como serviço (`croma.service`), com as bibliotecas reais e acesso pelo Tailscale. Feitos S01 a S04, S08 e S09; S05 decidido; S06 e S07 a fazer |
| Interface (`croma-web`) | Usada no computador e no celular. Seções, Audiovisual (filmes, séries, documentários com Temas, player), Áudios (músicas e falado), Leitura (Resumo, leitor de HQ e mangá), Fotos, busca, coleções, tags, entrada, ajustes, espera e erro, painel. Faltam: leitor de EPUB e PDF, revisão do celular, conferências com as pranchas (V) |
| Apps | `croma-desktop` com a marca mínima (compila no Linux; não conferido com janela e servidor); `croma-tizen` e `croma-android` sem mudanças. Nada visto na TV de verdade |
| Testes | Unidade (Vitest, xUnit), componente, ponta a ponta (Playwright), visuais e de servidor, pelo `ferramentas/verificar.sh` (21/11: 534 de unidade no web, 237 de ponta a ponta). Nada roda sozinho (GitHub Actions desligado) |

## Como o plano funciona

| Etapa | Plataforma | Situação |
|---|---|---|
| 1 | **Desktop:** web no layout de desktop e app `croma-desktop` | **em andamento** |
| 2 | **TV:** Samsung QN90B (`croma-tizen`, layout de TV) | planejada |
| 3 | **Celular:** web responsivo agora; app nativo em Dart depois | revisão do web antecipada (05/12/2026) |
| 4 | **Depois:** podcasts por feed, fluxo de entrada da mídia | ideias registradas |

O servidor (módulos **S**) e a identidade (módulos **I**) servem a todas as etapas.

**Para a TV e o celular não virarem retrabalho:** a regra de cada módulo fica em funções puras em `src/components/croma/<módulo>/`, separada do desenho da tela; o CSS do Croma nasce compatível com o **Chromium 85** da TV (sem `inset`, `:not(a, b)` nem `aspect-ratio`, cobrado pelo `stylelint`); todo módulo passa por um **teste de fumaça no modo TV** (abre, anda com as setas, não quebra).

**Camadas de teste:** **U** unidade (Vitest, xUnit, CTest) · **C** componente (Vitest com Testing Library) · **E** ponta a ponta (Playwright em `ferramentas/e2e/`, contra o servidor de teste) · **V** visual (captura de referência) · **S** servidor (xUnit e `ferramentas/e2e_servidor/`) · **M** manual (lista de conferência no aparelho).

**Um módulo está pronto quando:** as entregas estão conferidas contra o manual; os testes listados passam no `verificar.sh` junto com os anteriores; a fumaça no modo TV passa; o `CROMA.md` e este plano estão atualizados; o usuário viu e aprovou, e o trabalho está em commits por funcionalidade.

---

## Etapa 1 — Desktop

| Módulo | O quê | Situação |
|---|---|---|
| D00 | Base de testes e ambiente | pronto; faltam 3 ações de ambiente |
| D01 | Seções e navegação | em parte |
| D02 | Componentes comuns | em parte |
| D03 | Filmes: fecho | em parte |
| D04 | Séries e episódios | em parte |
| D05 | Documentários | em parte |
| D06 | Player de vídeo: complementos | em parte |
| D07 | App desktop: primeira versão | em parte |
| D08 | Início | em parte |
| D09 | Busca | em parte |
| D10 | Coleções | feito (13/11/2026) |
| D11 | Músicas | em parte |
| D12 | Falado: podcasts e audiolivros | em parte |
| D13 | Leitura | em parte |
| D14 | Fotos | feito (falta comparar com a prancha 24) |
| D15 | Tags | feito |
| D16 | Entrada e conta | em parte |
| D17 | Ajustes e calibração | em parte |
| D18 | Espera e erro | em parte |
| D19 | Painel de administração | feito |
| D20 | App desktop: versão final | a fazer |
| D21 | Fechamento do desktop | em parte |

O D07 entra cedo de propósito: o app toca com o mpv, e isso muda o player, as legendas e o áudio.

### D00 · Base de testes e ambiente

Feito (10/11/2026): `verificar.sh` (um comando verifica tudo; `--rapido`), mídia de teste gerada por script, servidor de teste sem provedores da internet, ponta a ponta nos dois layouts, capturas de referência, testes de componente, regra do Chromium 85 no `stylelint` e `es-check`, fumaça no modo TV, e o `verificar.sh` reprovando erros plantados em cada camada. Como usar: `CROMA.md`, "Ferramentas".

- [ ] **Navegador com H.264** nos testes (Chrome do sistema no lugar do Chromium do Playwright), para testar a reprodução direta.
- [ ] Ações do usuário: remontar o acervo só leitura; baixar o `jellyfin-ffmpeg` para `croma-servidor/ffmpeg/`.
- [ ] Decidir se o GitHub Actions volta a rodar nos forks só com os testes do Croma.

### D01 · Seções e navegação

Feito: barra lateral com as seções, cabeçalho com abas e o rótulo `λ 580 nm · 5 FILMES`, Resumo, gêneros com contagem por subtipo, conferência com o catálogo do servidor, subtipo no editor e no cartão da biblioteca. Testes U, C, E e V feitos.

- [x] **Abas presas ao subtipo** (pedido do usuário e desenho escolhido por ele, opção A, 05/12/2026). O cabeçalho mostra só as abas do subtipo escolhido na barra lateral: Resumo, a grade do subtipo, Coleções e Gêneros (Temas nos documentários). Os outros subtipos se trocam pela barra lateral. Resumo e Gêneros passaram a ser do subtipo; antes eram da seção inteira. Os documentários de tipos diferentes continuam juntos numa aba. Código: `getSubtypeViews` (`sections.ts`), `getHeaderTabs` e `PageTabContent`. Testes: **U** em `sections.test.ts` e `SectionTabs.test.tsx`; **E** em `test_secoes.py` (as abas seguem o subtipo e Coleções abre a da biblioteca), `test_documentarios.py`, `test_subtipo_biblioteca.py`, `test_falado.py` e `test_leitura.py`; **V** dos cabeçalhos regravadas.
- [ ] **Coleções da seção inteira.** Depende da decisão do usuário sobre o dono das coleções (`specs/colecoes.md`); liga com o item anterior.
- [?] Barra lateral: 240 px, barra de 4 px e fundo Grafite na ativa, subtipos com ícone sem cor. Falta medir a barra e a cor.

### D02 · Componentes comuns

Feito (11 a 13/11/2026): capa gerada (2:3 e 1:1, SVG que escala com o cartão), avisos rápidos (até 3, durações do manual), carregando e cartões-esqueleto, vazio, alternar grade e lista, variáveis de movimento com `prefers-reduced-motion`, e nos cartões o visto, o progresso na cor da seção, a etiqueta `+2` e a moldura de foco. No tema: botões, foco, campos, alternância, abas e título em Névoa nos vistos.

- [~] Cartões: falta o botão de assistir ao passar o mouse.
- [~] Tema contra o manual: falta conferir na página de mostruário e o seletor de passo; alternância sem o texto "Ligado/Desligado".
- [~] Vazio: falta passar o ícone e a ação em cada tela. Movimento: falta aplicar nas telas antigas.
- [~] **C** falta o restante do tema. **E** falta biblioteca vazia. **V** mostruário (`#/mostruario`): falta comparar com a prancha 35 e acrescentar seletor de passo e alternância.

### D03 · Filmes: fecho

Feito: grade com filtros (inclusive resolução), detalhe completo (prancha 28), etiqueta da edição e da classificação, teste da falha do `PlaybackInfo` (05/12/2026).

- [~] Lista de edições: lista fechada no web (`editions.ts`); vir do servidor fica para depois.
- [~] **E** faltam: com progresso, com mais de uma versão, sem fundo.
- [~] **V** falta comparar a grade e o detalhe com as pranchas 09 e 28.

### D04 · Séries e episódios

Feito: fita de episódios, kicker, etiqueta `+N`, faixa de baixo do episódio, detalhe do episódio (prancha 29). Testes em `test_series.py` e `episodeStrip.test.ts`.

- [ ] Biblioteca de Séries do acervo criada e varrida.
- [~] Galeria de séries (prancha 10): falta o formato 16:9 do manual (o cartão sem arte sai quadrado; a capa gerada só tem 2:3 e 1:1).
- [ ] Resto do detalhe da série e a página da temporada no visual do manual.
- [~] Detalhe do episódio: falta a lista com o episódio atual em Grafite.
- [~] **E** falta o episódio novo depois da última vez que a pessoa assistiu. **V** falta comparar com as pranchas 10 e 29.
- [-] **Música tema na tela da série** (ideia do usuário, 14/11/2026, guardada): tocar baixinho o tema ao abrir a série, com fade, e parar ao sair ou dar play. Base no Jellyfin: `enableThemeSongs` e `components/themeMediaPlayer.js`. Falta decidir de onde vem o `theme.mp3` (o padrão Baú não prevê; perguntar ao DL_HERMES).

### D05 · Documentários

Feito: aba Documentários que junta filmes e séries documentais com a etiqueta FILME ou SÉRIE, novidades no Resumo, testes U e E.

- [x] **Aba Temas** (no lugar de Gêneros) e **etiqueta do tema** ao lado do ano, onde os filmes mostram a edição (05/12/2026). O tema é o primeiro gênero (`getMainTheme`, `utils/editions.ts`), na grade junta e na grade de uma biblioteca de documentários (opção `showThemeLabel` do cartão). Testes: **U** em `editions.test.ts` e `SectionTabs.test.tsx`; **E** em `test_documentarios.py`; **V** `grade-documentarios` regravada. Falta conferir com a prancha 51.
- [ ] **S** documentários não entram nas visões agrupadas de filmes.

### D06 · Player de vídeo: complementos

Feito: OSD (pranchas 11 e 12), painel de legendas e áudio (36) com tamanho, fundo e atraso, carregando (38), próximo episódio (37), pular abertura (com o Intro Skipper do S05), aba Imagem com Proporção e Restaurar (pranchas 52 e 53), miniatura na linha do tempo. Testes em `test_player.py`, `test_painel_faixas.py` e `test_proximo_episodio.py`.

- [~] Próximo episódio: falta o vídeo encolher para a moldura; a contagem usa o tempo do Jellyfin (30 a 40 s), não 8 s.
- [~] Aba Imagem: brilho, contraste e saturação só com o mpv do app (D20).
- [ ] Miniatura na busca: depende do trickplay fora do acervo (S05).
- [~] **E** falta a conversão só do áudio (precisa de mídia com áudio que o navegador não toca).

### D07 · App desktop: primeira versão

Objetivo: o Croma abrindo no app, com o player tocando pelo mpv, o quanto antes. Feito: marca mínima (nome, logotipo e cores na tela de conexão, sem aviso de atualização) e build no Linux (`ctest` 4 de 4).

- [~] Falta o ícone do app (`resources/`, `deployment/`) e abrir o app com janela e servidor.
- [ ] Conferir o player com o `mpvVideoPlayer.js`: eventos `waiting` e `playing`, trechos carregados, chips ("Reprodução direta" deve ser a regra), estilo e atraso da legenda (quem desenha é o mpv: aplicar no mpv ou esconder as opções), troca de faixas.
- [ ] **U** CTest continua passando. **M** conectar, entrar, tocar um HEVC 4K com HDR e áudio de vários canais, trocar legenda e áudio, buscar, tela cheia, sair e voltar no ponto. O que o mpv fizer diferente vira item do D06, D11 ou D20.

### D08 · Início

Feito: sem "Minha mídia" no desktop, "Continuar" e "A seguir" primeiro com o rótulo de tipo na cor da seção, novidades na ordem das seções, capa gerada, opções da tela inicial sem as fileiras que saíram.

- [~] Falta o cabeçalho de cada fileira com o quadrado da seção, a fileira "Continuar ouvindo" (D12) e a conferência com a prancha 15.
- [~] **U** falta: nunca pôster e capa quadrada na mesma fileira (combinar com o usuário o que testar: a capa gerada já é recortada para o formato do cartão). **E** falta conta nova (Início vazio) e itens pela metade de três seções. **V** falta comparar com a prancha 15.

### D09 · Busca

Feito: resultados agrupados por seção, `Ctrl K`, campo de 72 px, tela sem resultados. Testes U e E.

- [~] Falta separar por subtipo (documentários, podcasts), que a busca ainda não sabe. **V** falta comparar com a prancha 33.

### D10 · Coleções

Feito (13 e 14/11/2026): coleção com dono (S04), aba Coleções por biblioteca, criar e adicionar respeitando o dono, "Exibir como" Pôster, Miniatura ou Quadrado, coleções de músicas quadradas. Testes U e E.

- [ ] **S** gravação, validação e consulta por dono; migração numa cópia do banco.

### D11 · Músicas

Feito: página do álbum (prancha 17) com a lista de faixas, Resumo de Áudios, galeria e artista (pranchas 20 e 21), Tocando agora (18), analisador de espectro (no navegador), linha do tempo em espectro, capas de playlist geradas, listas de músicas em linhas e fila que continua (21/11/2026).

- [~] Página do álbum: faltam as playlists por faixa do espectro (aguarda a regra) e o `FLAC 24/96` (o servidor não dá o formato do álbum).
- [~] Analisador: no app falta a ponte com o mpv (decidir depois do D07). Mini player: falta o layout da prancha.
- [ ] **C** mini player e linha de faixa nos estados. **E** falta trocar de faixa, fila e o mini player ao navegar. **M** no app: som pelo mpv, teclas de mídia, analisador. **V** pranchas 17, 18, 20 e 21.

### D12 · Falado: podcasts e audiolivros

Feito (15/11/2026): galeria e página do programa, player falado (pulos, velocidade, temporizador), "Continuar ouvindo" no Resumo de Áudios. Testes em `spoken.test.ts` e `test_falado.py`. Audiolivros seguem sem acervo (P22).

- [ ] Fileira "Continuar ouvindo" no Início (D08).
- [~] **E** falta sair e voltar no ponto e o temporizador pausar na hora (precisa de relógio falso).

### D13 · Leitura

Feito (15/11/2026): Resumo de Leitura, leitor de HQ e mangá (mangá da direita para a esquerda pelo subtipo, página dupla). Testes em `comics.test.ts` e `test_leitura.py`.

- [~] Resumo: faltam `VOL. 3 · P. 45 DE 180` nos cartões e as grades agrupadas por série (dependem de a obra trazer série e número: P23 a P25).
- [ ] Leitor de EPUB e de PDF (prancha 27): temas Escuro e Papel, coluna de 1040 px, progresso azul com página e tempo restante.
- [ ] Leitor de HQ: miniaturas e "Próximo volume".
- [~] **E** falta virar páginas, fechar e voltar na mesma página, e o EPUB e o PDF. **V** pranchas 26 e 27.

### D14 · Fotos

Feito: grade justificada por mês (prancha 24), favorita, etiqueta de vídeo, visualizador (prancha 25). O Croma serve fotos e vídeos com a varredura padrão do Jellyfin; as bibliotecas Vídeos e Galeria do acervo ficam fora.

- [~] **V** falta comparar com a prancha 24 e fazer a 25.

### D15 · Tags

Feito (13 a 15/11/2026): decisões em `specs/tags.md`, lógica portada do v1, filtro qualquer/todas, editor em massa e de um item, trava do campo Tags, script de backup e importação do v1 (`ferramentas/tags_v1.py`). Testes U, S e E.

### D16 · Entrada e conta

Feito: abertura (prancha 30), avatares e perfis (31), Quick Connect com a barra de validade. Testes em `avatar.test.ts`, `validity.test.ts`, `test_entrada.py` e `test_abertura.py`.

- [ ] **Servidor** (prancha 32): escolher e adicionar, com a varredura de servidores. Depende do app (D20).
- [~] **E** falta trocar de perfil e o primeiro acesso. **V** pranchas 30, 31 e 32.

### D17 · Ajustes e calibração

Feito: tela de calibração (prancha 03), componentes da prancha 34 (linha de calibrar, seleção segmentada, seletor de passo), menu lateral dos ajustes. Testes em `calibration.test.ts`, `test_calibracao.py` e `test_ajustes_menu.py`.

- [~] Faltam os demais campos no formato da prancha. A prancha tem Áudio, Descanso de tela, Servidor e Sobre, que no Jellyfin ainda ficam dentro de Reprodução e Exibição.
- [~] **V** falta comparar com as pranchas 03 e 34.

### D18 · Espera e erro

Feito: descanso de tela (pranchas 05 e 06), sem sinal (07), textos de erro com a voz do manual. Testes em `bounce.test.ts`, `retry.test.ts`, `test_sem_sinal.py` e `test_descanso.py`.

- [~] **E** falta: o descanso não entra com vídeo tocando.

### D19 · Painel de administração

Feito: tema Croma sem nome nem logo do Jellyfin, campo "Conteúdo" do diálogo de biblioteca, criar biblioteca por seção e tipo (20/11/2026), TV ao vivo escondida. Testes C e E.

### D20 · App desktop: versão final

- [ ] Marca completa: `croma.ico`, instalador do Windows (`bundle/win/JellyfinDesktop.iss.in`), nomes das pastas de dados.
- [ ] Barra de título própria, escura, com o símbolo e o nome do servidor.
- [ ] Tela de conexão no visual do manual.
- [ ] O que o D07 e o D11 deixaram para o app (legenda no mpv, analisador).
- [ ] Teclas de mídia, integração com a barra de tarefas e tela cheia.
- [ ] Build e instalação no Windows (máquina CintraMan), com o servidor do S06.
- [ ] **U** CTest e os testes das mudanças em C++. **M** instalar do zero, conectar, um fluxo de cada seção, desinstalar; atualizar por cima de uma versão anterior.

### D21 · Fechamento do desktop

Feito: licença (GPL publicado, sem nome nem logo do Jellyfin no produto) e o `GUIA.md` (revisar quando o D20 trouxer o instalador).

- [ ] Roteiro de aceitação completo (todos os **E** e **M**) numa instalação limpa.
- [ ] Desempenho com o acervo real: grade, busca e abertura do detalhe.
- [~] Acessibilidade: falta percorrer todas as telas só pelo teclado.
- [~] Textos: falta a revisão da voz do manual.

---

## Servidor (serve a todas as etapas)

| Módulo | O quê | Situação |
|---|---|---|
| S01 | Subtipo da biblioteca | feito |
| S02 | Padrão Baú: filmes e séries | feito |
| S03 | Padrão Baú: músicas | feito |
| S04 | Coleções com dono | feito |
| S05 | Marcações de abertura e trickplay | decidido; falta conferir numa série real |
| S06 | Servidor no Windows (CintraMan) | a fazer |
| S07 | Atualização para uma versão nova do Jellyfin | ensaio a fazer |
| S08 | Padrão Baú: podcasts, livros e documentários | feito |
| S09 | Acesso pelo Tailscale | feito; falta conferir pelo 4G |

O detalhe do que foi feito em cada um está em `specs/varredura-bau.md`, `specs/colecoes.md`, `specs/secoes.md` e no `croma/README.md` do `croma-servidor`.

- **S04** — falta só a migração do banco real, que roda sozinha na próxima varredura.
- **S05** — abertura pelo plugin **Intro Skipper** (instalado no servidor real por `croma/scripts/instalar-plugins.sh`; não grava na pasta da mídia); **trickplay** só na pasta de dados do servidor (`SaveTrickplayWithMedia` travado em falso, com teste), ligado em Filmes e Séries. [ ] Ligar o plugin nas bibliotecas de séries e conferir numa série real. [ ] Comparar o áudio dos episódios exige o `jellyfin-ffmpeg` (chromaprint).
- **S06** — [ ] .NET SDK 10 no Windows, migrar a pasta para o layout novo (`CROMA.md`, "Máquina CintraMan"), compilar, `jellyfin-ffmpeg`, trocar o binário oficial pelo fork. **M** subir, varrer uma biblioteca de teste, tocar.
- **S07** — [ ] ensaiar o rebase da branch `croma` numa versão nova, com o `croma-web` junto, e rodar o `verificar.sh`.
- **S08** — [ ] o usuário cria a biblioteca Livros no servidor real (Leitura → Livros, pasta inteira) e confere na tela. Quando chegar a primeira série documental, o leitor do Baú precisa ler `movies/` e `series/` na mesma biblioteca.
- **S09** — [ ] conferir com o servidor real de um aparelho fora de casa (celular no 4G).

## Identidade (serve a todas as etapas)

- **I01** — pranchas novas 40 a 53 (seções, documentários, podcast, player falado, leitor de HQ e mangá, aba Imagem) aprovadas em 14/11/2026 como visual; detalhes se ajustam depois de implementadas. A descrição usada para desenhá-las está em `legado/specs/pranchas-a-desenhar.md`.
- **I02** — decidido: a aba Imagem tem só Proporção e Restaurar no navegador; a prancha 38 fica sem tempo estimado nem velocidade da rede (o servidor não informa).
- **I03** — teste dos geradores (`ferramentas/test_geradores.py`) em parte. **Decidir:** os tiles da TV versionados (`logos/app/tv/tile-*.png`) não são o que o `gerar_icones_app.py` desenha. O `gerar_logotipo.py` fica de fora (precisa da Archivo em TTF e do `fontTools`).

---

## Etapa 2 — TV (planejada)

A TV usa o **layout legado** do `croma-web` (`.layout-tv`): o menu e o Início são feitos de novo nele, e o resto reaproveita a regra do desktop com escala 2×, margens seguras de 96 e 54 px, foco de 8 px e um item em foco por vez.

| Módulo | O quê | Reaproveita |
|---|---|---|
| T00 | Ambiente: Tizen Studio, certificado Samsung, modo desenvolvedor da TV | — |
| T01 | Casca `croma-tizen`: nome, ids (`config.xml`), ícone e tile; empacotar o `dist/` no `.wgt`; fontes do Croma embutidas | — |
| T02 | Base do modo TV: tema, escala, margens, foco, desempenho das animações no Chromium 85 | D02 |
| T03 | Menu no topo com as seções, Início e teclas coloridas | D01, D08 |
| T04 | Audiovisual: grades, detalhes com o menu reduzido, fita de episódios | D03 a D05 |
| T05 | Player na TV de verdade: o que toca direto (HEVC 4K HDR, áudios), OSD, painel, carregando, próximo episódio | D06 |
| T06 | Áudios: tocando agora, analisador, player falado | D11, D12 |
| T07 | Leitura: corpo de 32 px, setas seguindo a direção de leitura | D13 |
| T08 | Fotos: grade e visualizador pelo controle | D14 |
| T09 | Busca com o teclado da TV; formulários com as medidas do manual | D09, D17 |
| T10 | Abertura, perfis, servidor, calibração (ampliada: margem segura, escala de cinzas, teste de áudio esquerdo e direito), descanso de tela e sem sinal | D16 a D18 |
| T11 | Fechamento: roteiro de aceitação na QN90B | todos |

Testes: os roteiros do desktop em 1920×1080 com `layout=tv`, **só com setas, OK e Voltar** (todo elemento alcançável, foco nunca se perde); tentar num Chromium 85 de verdade; capturas de referência contra as pranchas da TV; lista de conferência na QN90B por módulo.

## Etapa 3 — Celular

**Decisão do usuário (05/12/2026):**
1. **Web responsivo completo:** desktop e celular no mesmo `croma-web`, com todas as interfaces e fluxos criados, revisados e testados. Inclui a revisão abaixo.
2. **App de celular em Dart** depois que o web estiver bem definido e testado. Ele implementa as telas e os fluxos do web; o web é a referência de comportamento, e os testes do web são a lista de conferência.

Já feito no web para o celular (21/11/2026): detalhe empilhado, abas que rolam, sem índice alfabético, cabeçalho curto que recolhe ao rolar, "Tocando agora" em uma coluna (`CROMA.md`, "Celular").

### Revisão da experiência no celular (pedido do usuário, 05/12/2026)

Tudo funciona, mas o celular recebe os controles do desktop só reacomodados: há coisas grandes demais e outras pequenas demais.

- [~] **Revisão geral:** percorrer todas as telas em 390×844 e medir controles, textos e alvos de toque (48 px) contra a coluna "Mobile" do manual. Cada tela decide o que mostra, o que esconde e em que tamanho. Falta combinar a ordem das correções com o usuário. **Levantamento de 05/12/2026** (16 telas capturadas com Playwright em 390×844, conta `tocador`, interface de 21/11):
  - **"Tocando agora" (música):** a capa ocupa ~317 dos 390 px e empurra os controles para baixo da dobra; o analisador tem ~105 px de altura; os ícones de fila e de menu ficam por cima de "A SEGUIR".
  - **Player falado:** o rótulo de cima diz "MÚSICA · TOCANDO AGORA"; os pulos aparecem duas vezes (ícones de 10/30 s e botões de −30 a +30 com 35 px de altura).
  - **Página do álbum:** o botão principal "Reproduzir" aparece branco, sem rótulo.
  - **Alvos de toque abaixo de 48 px:** botões de ícone com 40 px, abas com 40 px e avatar com 40 px.
  - **Textos:** alguns rótulos têm 10 ou 11 px; a caixa dos títulos de fileira não é uniforme ("Filmes Recentes · Filmes" e "Filmes recentes").
  - **Capa gerada:** repete o título que já aparece embaixo do cartão.
  - **Barra de cima:** os ícones de SyncPlay e de transmitir ocupam espaço.
  - **Sem problema:** nenhuma tela rola para o lado.
- [~] **"Tocando agora" no celular** (referência do usuário: o player do Spotify; prints dele de 05/12/2026). Feito em 05/12 na música:
  - capa centralizada em 68% da largura (226 px em 390, antes 317);
  - analisador com 56 px de altura (antes 96);
  - **faixa presa embaixo** com três linhas espaçadas (a linha do tempo, os cinco comandos e, por último, a fila e o menu), e o resto da página rola por trás;
  - a fila aberta fica entre a barra de cima e a faixa.

  Código no fim de `nowPlaying.scss`. Teste **E** `test_celular_tocando_agora_comandos_presos_embaixo` (`test_lista_musicas.py`). Faltam: o mesmo para o **player falado** (com o rótulo "MÚSICA" trocado e os pulos duplicados resolvidos), a **V** de referência do celular e conferir com a prancha 19.
- [ ] Testes: **E** com o contexto de 390 px (tamanho da capa e altura do analisador, alvos de toque nas telas revisadas) e **V** capturas de referência do celular.

### Futuro: em conversa (05/12/2026)

- Se o app em Dart substitui o fork `croma-android` (casca que carrega o web numa WebView) e o que fazer com esse repositório.
- Se o app em Dart é Flutter e se cobre só Android ou também iOS, desktop e TV.
- Onde a TV (etapa 2) e o `croma-desktop` (D07, D20) ficam nessa ordem.
- Quais fluxos novos o usuário quer no web (ele disse que muita coisa ainda não foi criada).

## Etapa 4 — Depois

- [ ] **Fluxo de entrada da mídia** (05/12/2026, fora do escopo por enquanto; `specs/fluxo-de-entrada.md`): trazer para o Croma o que o DAG `pipe_spotify` do Airflow faz. Pendentes na fonte, captura agendada ou por botão, conferência ouvindo, correção do link, metadados, integridade e qualidade, aprovação e entrada no acervo; música primeiro, depois todas as mídias. Inclui a **verificação da qualidade dos arquivos** (pedido de 09/11/2026).
- [ ] **Podcasts por assinatura de feed** (plugin próprio no servidor; `specs/secoes.md`, D2).
- [ ] **Usos extras das telas especiais** (ideia de 14/11/2026, sem prazo): varredura da biblioteca com as barras enchendo, fim do temporizador de dormir e página 404 no estilo do "Sem sinal".

## Fora do escopo

- **TV ao vivo** (07/11/2026): documentada no manual e em `specs/secoes.md`, fora da interface; a barra vermelha fica reservada.
- **Android TV e iOS:** sem data (dependem do alcance do app em Dart).
- **Rolagem vertical (webtoon)** no leitor de quadrinhos.
- **Bibliotecas Vídeos e Galeria do acervo** (09/11/2026): por privacidade, terão uma aplicação dedicada. O Croma continua servindo fotos e vídeos com a varredura padrão do Jellyfin.
