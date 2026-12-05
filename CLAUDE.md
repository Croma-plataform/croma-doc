# CLAUDE.md — Croma

Responda sempre em português do Brasil.

## O que é

O **Croma** é a versão pessoal do Jellyfin do usuário: um servidor de mídia organizado em seções: **Audiovisual** (filmes, séries, documentários), **Áudios** (músicas, podcasts, audiolivros), **Leitura** (livros, HQs, mangás) e **Fotos**. A **TV ao vivo está fora do escopo** por enquanto: segue documentada, mas sai da interface (`specs/secoes.md`). É para uso pessoal, com identidade visual própria.

- **Plataformas iniciais:** desktop e TV Samsung **QN90B** (2022, Tizen 6.5, Chromium 85). Android, Android TV e outras ficam para depois.
- **Web completo primeiro, depois app em Dart (decisão do usuário, 05/12/2026):** o `croma-web` vira o aplicativo inteiro, totalmente responsivo no desktop e no celular, com todas as interfaces e fluxos criados, revisados e testados. Depois disso vem o app de celular nativo em **Dart**, seguindo o web. Ainda em conversa: o destino do `croma-android`, o alcance do app em Dart e onde ficam a TV e o `croma-desktop` (`PLANO.md`, Etapa 3).
- **Plano de desenvolvimento:** `PLANO.md`, em etapas por plataforma e módulos, cada módulo com os seus testes (revisão de 10/11/2026). **Etapa atual: 1 — Desktop** (web no layout de desktop e app `croma-desktop`); TV e celular já estão planejados e vêm depois. Desde 21/11/2026 o usuário também usa o web no celular, e as correções de uso no celular entram quando ele pede.
- **Visão geral, repositórios, versões e mapa do código:** `CROMA.md`. Leia esse arquivo antes de mexer nos repositórios.

## Repositórios

Esta pasta é o **hub**, a documentação do projeto (repositório `Croma-plataform/croma-doc`; a pasta local se chama `Croma-plataform`): só documentação geral (`CLAUDE.md`, `CROMA.md`, `README.md`) e especificações (`specs/`). Todos os repositórios ficam na organização **`Croma-plataform`** do GitHub (o usuário é admin). Cada subpasta abaixo é um repositório git próprio, fica no `.gitignore` do hub e é privado (só o `croma-doc` e o `.github` são públicos):

| Pasta | Repositório | O que é | Branch |
|---|---|---|---|
| `croma-identidade/` | `Croma-plataform/croma-identidade` | Identidade visual, logos e scripts geradores | `main` |
| `croma-servidor/` | `Croma-plataform/croma-servidor` | Fork do servidor do Jellyfin (tag `v12.4`); scripts e documentação do Croma em `croma/` | `croma` |
| `croma-web/` | `Croma-plataform/croma-web` | Fork do jellyfin-web `release-12.z` (v12.4): a interface | `croma` |
| `croma-desktop/` | `Croma-plataform/croma-desktop` | Fork do jellyfin-desktop `master` (Qt WebEngine + mpv) | `croma` |
| `croma-tizen/` | `Croma-plataform/croma-tizen` | Fork do jellyfin-tizen `master` | `croma` |
| `croma-android/` | `Croma-plataform/croma-android` | Fork do jellyfin-android `master` (v2.7.1); criado, ainda não implementado | `croma` |
| `croma-v1/` | `Croma-plataform/croma-v1` | Croma v1, **arquivado** no GitHub (só leitura) | `main` |
| `croma-org/` | `Croma-plataform/.github` | Página de perfil da organização (`profile/README.md`), com logo copiado do `croma-identidade` | `main` |
| `jellyfin-server/` | jellyfin/jellyfin, tag `v12.4` | Clone de referência antigo; **não é mais necessário** (o código está no `croma-servidor`) e pode ser apagado | — |

- Os forks são repositórios comuns (não forks do GitHub), com o Jellyfin como remote `upstream` e a organização como `origin`. O GitHub Actions está desativado nos forks.
- O `croma-identidade` e o `croma-servidor` têm `CLAUDE.md` próprios.
- **Clonar tudo numa máquina nova:** `CROMA.md`, seção "Clonar os repositórios".
- **Git:** só faça commit ou push quando o usuário pedir. Cada commit vai para o repositório da pasta em que foi feito; confira com `git -C <pasta> status` antes.

## Arquitetura

O desktop e o Tizen rodam a **mesma interface web**. A marca nasce no `croma-identidade` e é aplicada no `croma-web`:

```
croma-identidade (manual, logos, ícones)
   └─ copiado para → croma-web (fork jellyfin-web, release-12.z / v12.4)
                       ├─ build → croma-servidor serve via --webdir → croma-desktop (carrega a UI do servidor)
                       ├─ build → croma-tizen empacota o dist/ no .wgt
                       └─ (futuro) croma-android carrega a UI do servidor
```

- **Versões casadas:** a versão do web precisa bater com a do servidor (v12.4).
- **Base do web:** use o `jellyfin-web`, não o `jellyfin-vue`. Só o `jellyfin-web` tem layout de TV (`.layout-tv`, `layoutManager.tv`) e a integração com o Tizen.
- **Licença:** o código é GPL, e o nome e o logo "Jellyfin" não podem ser usados no produto.
- **Máquinas:** o projeto roda em mais de uma máquina.
  - **CintraMan (Windows):** servidor portátil instalado. A conexão é lenta: downloads grandes levam dezenas de minutos, então prefira espelhos rápidos e `curl -C -` para retomar. O .NET SDK não está instalado.
  - **Linux (Fedora, usuário `cintra_man`, pasta `~/Documentos/Projetos/Codes/Croma-plataform`):** tem `gh` (logado como Cintriano), Node 24 instalado como `node-24`/`npm-24`, mas `node` ainda aponta para o 22 (`sudo dnf swap nodejs22-bin nodejs24-bin` resolve; o `croma-web` v12.4 exige Node 24 e npm 11), git, Chrome, o .NET SDK 10.0.403 em `~/.dotnet` (o pacote do Fedora é antigo demais para o Jellyfin; use `export DOTNET_ROOT=$HOME/.dotnet PATH=$HOME/.dotnet:$PATH`) e o `git-filter-repo` (em `~/.local/bin`, instalado com `pip --user`). O git global está como "Your Name": cada repositório do projeto tem `user.name Cintriano` e o e-mail do usuário configurados localmente; faça o mesmo num clone novo. O servidor ainda não foi instalado aqui. A conexão é razoável (os clones completos levaram poucos minutos).

## Identidade visual oficial: v0.1 "Barras"

**Decisão do usuário (05/11/2026):** a identidade oficial do Croma é a **v0.1 "Barras", como está**. O manual é a fonte da verdade: `croma-identidade/v0.1-barras/MANUAL.md`. Confira toda proposta visual contra ele.

Resumo das regras:
- **Logotipo:** "CR▭MA", em que o "O" é a moldura 16:9 com a faixa de 7 barras. Arquivos em curvas em `croma-identidade/v0.1-barras/logos/`.
- **Formas:** cantos vivos em tudo, e a moldura grossa emoldura imagens. A única curva é a máscara de ícone do sistema.
- **Cores:**
  - **neutros:** Sinal `#0B0B0C` (fundo), Grafite `#17181A`, Linha `#2A2B2E`, Cinza médio `#8A8B8E`, Névoa `#A3A3A0`, Fósforo `#F2F2F0`;
  - **barras de 75%, uma por seção** (decidido em 07/11/2026; o manual ainda fala em bibliotecas e será revisado): Início `#C0C0C0`, Audiovisual `#C0C000`, Áudios `#00C000`, Fotos `#C000C0`, Leitura `#0000C0` (use `#3B3BFF` em elementos pequenos), TV ao vivo `#C00000` (reservado, fora do escopo), ciano `#00C0C0` livre).
  - A cor da biblioteca só aparece em sinais pequenos. O foco é sempre Fósforo.
- **Tipografia:** Archivo Expandida 800 em títulos, Archivo na interface, IBM Plex Mono em dados, tempos e rótulos (estes em caixa alta).
- **TV:** escala 2×, margem segura de 96 px nas laterais e 54 px em cima e embaixo, foco com borda Fósforo de 8 px.
- **Itens sem arte** usam a "capa gerada", descrita no manual.

**Relação com a CAPRA:** o Croma deixou de seguir as regras de marca expressiva da CAPRA (maluma, paleta pastel, Inter e endosso). A v0.2 (`croma-identidade/v0.2-capra/`) fica arquivada como referência. O repositório da CAPRA (https://github.com/Cintriano/Capra) continua sendo do usuário. Não o altere sem pedido.

**Conceitos do usuário:**
- barras de cor das TVs antigas;
- moldura da National Geographic, mas horizontal, como uma tela de TV;
- "croma" como luz e espectro (espectrometria, comprimentos de onda).

**Canvas de design:** https://claude.ai/artifact/AUKTY2yvnHh4ZYk1c7qpLi (tipo Design; páginas "v0.1 Barras" e "v0.2 Direções CAPRA"; arquivos em `project/` e `project/v02/`).
- Antes de publicar nele, leia o `croma-identidade/v0.1-barras/fontes/canvas.json`.
- No Windows, use caminhos longos (`C:\Users\<usuário>\...`), porque o caminho curto (como `DANILO~1.GAM` ou `CINTRA~1`) é bloqueado.

## Estado atual

| Item | Situação | Onde |
|---|---|---|
| Projeto dividido em repositórios próprios e publicados (privados) | Feito (05/11/2026) | veja "Repositórios" |
| Identidade v0.1 "Barras" | **Oficial** (05/11/2026): manual, logotipo em curvas, ícones do app e pranchas | `croma-identidade/v0.1-barras/` |
| Identidade v0.2 (CAPRA, direções A, B e C) | Arquivada | `croma-identidade/v0.2-capra/` |
| Servidor | `croma-servidor` é fork do Jellyfin (branch `croma` na tag `v12.4`). **Subtipo da biblioteca** (07/11/2026) e **leitura do padrão Baú** (08/11/2026) implementados, com testes. No Linux **está em uso** (20/11/2026): roda como serviço do usuário (`croma.service`, sobe com o computador), com as bibliotecas reais (Filmes, Séries, Música, Podcasts, Coleções), e é acessível pelo Tailscale em `https://fedora.tail9af647.ts.net:10000`. Na máquina CintraMan roda o binário oficial v12.4 (assistente inicial não concluído) | `croma-servidor/` |
| Tema "Croma" e marca no `croma-web` | Feito: paleta, fontes Archivo e IBM Plex Mono, cantos vivos, foco, logos, ícones, nome e textos | commit `e5f1c1a4c` na branch `croma`, publicado |
| Seções e filmes no `croma-web` (primeiro foco, 08/11/2026: **só Filmes, só web**) | Feito (08/11/2026): barra lateral com as seções, cabeçalho Audiovisual com abas Resumo/Filmes/Coleções/Gêneros, etiqueta da edição nos cartões e no detalhe. Também (09–10/11/2026): detalhe do filme completo (prancha 28), player (pranchas 11 e 12), painel de legendas e áudio (36) e tela de carregando (38). Só no desktop e no modo TV do navegador; nada foi testado na TV de verdade | commits `e389b91613` a `39de6c26c6` na branch `croma`, publicados |
| Componentes e telas especiais da v0.1 (capa gerada, calibração, sem sinal, espectro no player) | Feitos no web (novembro de 2026; módulos D02, D11, D17 e D18 do `PLANO.md`). No app, o espectro depende de uma ponte com o mpv (D20) | `croma-web` |
| Coleções por biblioteca e modo de exibição | Feito (12–13/11/2026): dono da coleção no servidor (S04) e interface (D10). Falta decidir as coleções da seção inteira | `specs/colecoes.md` |
| Tags e editor de tags (vindos do v1) | Feito (13–15/11/2026, D15): decisões tomadas, filtro qualquer/todas, edição em massa e script de importação do v1. A spec precisa de revisão | `specs/tags.md` |
| Seções Audiovisual, Áudios e Leitura; TV ao vivo fora do escopo | Estrutura decidida pelo usuário (07/11/2026); D1–D4 decididas (D4: subtipo como campo da biblioteca no servidor, com fork do Jellyfin), D5 adiada; manual revisado (08/11/2026) | `specs/secoes.md` |
| Varredura do padrão Baú (acervo do usuário, documentado no repositório DL_HERMES em `~/Documentos/Projetos/Codes/DL_HERMES`) | **Filmes, séries, músicas, podcasts, livros e documentários implementados** (08 a 20/11/2026): metadados, imagens, legendas e coleções; nos documentários os temas viram gêneros | `specs/varredura-bau.md` |
| Bibliotecas Vídeos e Galeria do acervo | **Fora do Croma** (09/11/2026): conteúdo privado, terão uma aplicação dedicada. O Croma continua servindo fotos e vídeos com a varredura padrão do Jellyfin | `PLANO.md`, "Fora do escopo" |
| `croma-tizen` e `croma-desktop` | `croma-desktop` com a marca mínima (commit `d057f42`, 11/11/2026; ainda não compilado); `croma-tizen` não iniciado | `croma-tizen/`, `croma-desktop/` |
| `croma-android` | Criado (fork sem mudanças), implementação adiada. O app de celular vai ser feito em Dart depois do web (05/12/2026); o destino deste fork está em conversa | `croma-android/` |
| Repositórios na organização `Croma-plataform`, perfil `.github` e hub renomeado para `croma-doc` | Feito (07/11/2026) | veja "Repositórios" |

**Última sessão (21/11/2026, Linux):** o usuário está usando o Croma no navegador do computador e do celular e pediu correções de uso: listas de músicas em linhas (capa pequena, título, duração, artista só se a lista mistura artistas) em todo lugar, tocar uma música da coleção continua nas seguintes (sequencial ou aleatório), página da música só com a capa quadrada, e o celular responsivo (detalhe empilhado, abas que rolam, cabeçalho curto com botão "Opções de exibição" e que recolhe ao rolar, "Tocando agora" em uma coluna). Tudo testado (E2E 237, unidade 534), publicado no serviço (8096) e no GitHub. Para publicar uma versão nova do web no serviço basta trocar `~/.local/share/croma/web` pelo `croma-web/dist` (a anterior fica em `web.anterior`). Detalhes em `PLANO.md`, "Onde paramos", e no mapa do `CROMA.md` ("Lista de músicas" e "Celular").

**Sessão de 20/11/2026 (Linux):** retomada depois da migração do DL_HERMES (documentários, podcasts e livros em 15/11). Feito: leitura do Baú para podcasts, livros e documentários (os temas viram gêneros, decisão do usuário), testes de ponta a ponta verdes, diálogo de criar biblioteca por **seção e depois tipo** (pedido do usuário), Tailscale (porta 10000; as portas 443 e 8443 são do Fôlego) e o servidor como serviço que sobe com o computador (`croma-servidor/croma/scripts/instalar-servico.sh`). Decisões: datas dos 8 episódios de RPG ficam `null`; documentários numa biblioteca só; migrar o Tailscale para um nome por serviço fica para depois (`CROMA.md`, "Acesso pelo Tailscale"). **O usuário vai usar a versão web por um tempo antes da etapa da TV (Tizen).** O estado detalhado fica em `PLANO.md`, "Onde paramos".

**Sessão de 07/11/2026 (máquina Linux):** os repositórios foram transferidos da conta `Cintriano` para a organização `Croma-plataform`, a pasta do projeto passou a se chamar `Croma-plataform` foi criado o `croma-android`, o perfil da organização (`.github`, pasta `croma-org/`) foi publicado e o hub foi renomeado para `croma-doc`. Falta o usuário trocar o avatar da organização pelo site (ícone `croma-identidade/v0.1-barras/logos/app/mobile/icone-1024.png`). Antes (05–06/11) o projeto foi dividido em repositórios próprios (v1 arquivado, forks como repositórios comuns e privados).

**Sessão de 08/11/2026 (Linux):** assistente concluído, biblioteca de Filmes com o acervo real e leitura do padrão Baú no servidor (decisões do usuário: `favorite` não é importado, `edition` vira tag e etiqueta no título, `extra.jpg` vira segundo fundo). Incidente: "Substituir as imagens existentes" apagou os 160 `background.jpg` do acervo; 7 recuperáveis, 153 perdidos (o usuário decidiu deixar como está). Correção no `ItemImageProvider` (commit `78589c079d` do `croma-servidor`).

**Sessão de 08/11/2026 (tarde, Linux):** o usuário fechou o foco em **só Filmes e só a interface web** (as outras bibliotecas ainda passam por aprovação da estrutura; Tizen, desktop e Android ficam para depois). Feito no `croma-web`, tudo publicado: barra lateral das seções, cabeçalho com abas da seção (o Resumo é a aba padrão dos filmes), etiqueta da edição (`Estendida`) e moldura do pôster no detalhe. Detalhes e mapa do código em `CROMA.md` (seções "Mapa do croma-web" e "Ferramentas"). Conferido no código: atualizar metadados nos 5 filmes de edição **não grava no acervo** (biblioteca com `SaveLocalMetadata=false`, sem `MetadataSavers`, disco `ro`); só "Substituir as imagens existentes" apaga, e fica desmarcado.

**Pendências do usuário:** (1) atualizar os metadados dos 4 filmes "Estendida" e do *Twin Peaks* (modo "Procurar por metadados ausentes"; se a tag não aparecer, marcar "Substituir metadados existentes", nunca as imagens); (2) liberar a pasta **Coleções** para a conta `teste` (Painel → Usuários → teste → Acesso às bibliotecas), senão a aba Coleções aparece vazia para ela (a conta só enxerga a biblioteca Filmes; é permissão, não bug); (3) trocar o avatar da organização no GitHub.

**Como retomar (web):** o servidor real já roda como serviço (`systemctl --user status croma`); para passar uma versão nova para ele, `dotnet publish` e build do web, depois `croma-servidor/croma/scripts/instalar-servico.sh`. Para desenvolver, prefira o servidor de teste (`ferramentas/servidor_teste.py subir`, porta 8097); o `iniciar-servidor.sh` usa a porta 8096 do serviço, então pare o serviço antes. Depois, refaça o build do `croma-web` se mexer no código (`CROMA.md`, "Ferramentas") e capturar telas com `ferramentas/web_capturas.py`. Conta de teste do servidor local: `teste` / `123`, sem administrador, só a biblioteca Filmes (o agente não usa a conta de administrador do usuário). A pasta do projeto foi renomeada de `Croma` para `Croma-plataform`: as sessões antigas do Claude Code ficam em `~/.claude/projects/-home-cintra-man-Documentos-Projetos-Codes-Croma/` e foram copiadas para a pasta nova; se o `/resume` não achar uma sessão, o contexto está neste arquivo.

**Próximos passos (decisão do usuário, 10/11/2026: terminar o desktop primeiro):** seguir os módulos da etapa 1 do `PLANO.md`, na ordem: **D00** (base de testes e ambiente: `verificar.sh`, mídia de teste gerada, servidor de teste, ponta a ponta com Playwright), D01 (seções), D02 (componentes comuns), D03 a D06 (Audiovisual e player) e D07 (primeira versão do app, para ver o player com o mpv cedo). Um módulo só fecha com os testes dele passando.

**Próximos passos (geral):** estão no `PLANO.md` (etapas 1 a 4, mais os módulos do servidor S e da identidade I). Na identidade faltam as pranchas novas (módulo I01: páginas das seções, podcast, player falado, leitor de HQ e mangá). Servidor no Linux: `croma-servidor/croma/scripts/iniciar-servidor.sh --ffmpeg /usr/bin/ffmpeg`. Atualizar metadados não roda as tarefas pós-varredura (coleções do Baú): para isso, escanear a biblioteca.

**Na máquina CintraMan:** a pasta antiga ainda tem o layout anterior (`repos/`, `servidor/`, `identidade/`). Para migrar: dê `git pull` no hub, mova `repos/croma-*` para a raiz do hub (ajustando o `origin` para `https://github.com/Croma-plataform/<repo>.git`; o hub também muda de `origin`), renomeie a pasta para `Croma-plataform`, mova `servidor/jellyfin` e `servidor/dados` para dentro do `croma-servidor` e apague `repos/`, `servidor/` e `patches/`. No `croma-servidor`, rode `git config core.longpaths true`, `git fetch` e `git switch croma`; o script passou para `croma/scripts/iniciar-servidor.ps1` (com o binário oficial: `-Servidor jellyfin`).

## Convenções

- **Boas práticas, sem gambiarras (decisão do usuário, 07/11/2026):** implemente do jeito certo, mesmo que exija mudar o núcleo do servidor ou do web. Um dado que pertence a um objeto do servidor (como o subtipo de uma biblioteca) fica no modelo desse objeto, não em configurações paralelas dos clientes. Plugin é usado quando é o mecanismo certo (funcionalidade independente que o Jellyfin prevê como extensão), não para evitar mexer no núcleo. Nos forks, mantenha as mudanças pequenas, isoladas e em commits por funcionalidade, para o rebase nas versões novas do Jellyfin continuar viável.
- **Plano:** o `PLANO.md` é o roteiro; marque as tarefas feitas lá. Um módulo só está pronto com os testes listados nele passando (as camadas e a definição de pronto estão em "Como o plano funciona"). **Especificações** de funcionalidades ficam em `specs/`, no hub, uma por arquivo. Detalhes de implementação ficam no README do repositório onde o código mora.
- **Identidade:** convenções de pastas, scripts geradores e renderização de pranchas estão no `croma-identidade/README.md`. Arquivos gerados por script não são editados à mão.
- **Croma v1 (`croma-v1`):** é só referência. Não o evolua; leve as funções para o v2. Para rodá-lo, entre na pasta, depois `npm install` e `npm run dev`. Os caminhos dele são relativos à raiz dele, inclusive `dados/`.
- **Não altere o repositório CAPRA** sem pedido explícito.
- **O acervo do usuário é intocável (incidente de 08/11/2026, `specs/varredura-bau.md`):** antes de indicar qualquer ação do servidor que grave ou apague arquivos (substituir imagens, salvar NFO, trickplay, legendas), confirme no código o que ela faz e teste numa cópia; nunca no acervo real. Durante o desenvolvimento o disco do acervo fica montado só leitura.
