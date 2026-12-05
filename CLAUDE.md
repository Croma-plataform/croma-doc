# CLAUDE.md — Croma

Responda sempre em português do Brasil.

## O que é

O **Croma** é a versão pessoal do Jellyfin do usuário: um servidor de mídia organizado em seções: **Audiovisual** (filmes, séries, documentários), **Áudios** (músicas, podcasts, audiolivros), **Leitura** (livros, HQs, mangás) e **Fotos**. A **TV ao vivo está fora do escopo** (`specs/secoes.md`). É para uso pessoal, com identidade visual própria.

- **Plataformas:** desktop e TV Samsung **QN90B** (2022, Tizen 6.5, Chromium 85). O usuário já usa o web no computador e no celular (desde 20–21/11/2026).
- **Rumo (decisão do usuário, 05/12/2026):** o `croma-web` vira o aplicativo inteiro, **totalmente responsivo no desktop e no celular**, com todas as interfaces e fluxos criados, revisados e testados. Depois vem o **app de celular nativo em Dart**, seguindo o web.
- **Onde estamos, o que vem e o que depende do usuário:** `PLANO.md`, seções "Rumo" e "Onde paramos". Leia antes de começar.
- **Repositórios, versões, servidor em uso, ferramentas e mapa do código:** `CROMA.md`. Leia antes de mexer nos repositórios.
- **Histórico:** registros das sessões e versões antigas da documentação ficam em `legado/` (só consulta).

## Repositórios

Esta pasta é o **hub** (repositório público `Croma-plataform/croma-doc`; a pasta local se chama `Croma-plataform`): só documentação (`CLAUDE.md`, `CROMA.md`, `PLANO.md`, `GUIA.md`, `README.md`), especificações (`specs/`), o histórico (`legado/`) e as ferramentas de teste (`ferramentas/`). **Não ponha segredos nem dados pessoais aqui: o repositório é público.** Cada subpasta abaixo é um repositório git próprio e privado da organização **`Croma-plataform`** (o usuário é admin), fora do git do hub:

| Pasta | O que é | Branch |
|---|---|---|
| `croma-identidade/` | Identidade visual, logos e scripts geradores | `main` |
| `croma-servidor/` | Fork do servidor do Jellyfin (tag `v12.4`); o que é do Croma fica em `croma/` | `croma` |
| `croma-web/` | Fork do jellyfin-web `release-12.z` (v12.4): a interface | `croma` |
| `croma-desktop/` | Fork do jellyfin-desktop (Qt WebEngine + mpv) | `croma` |
| `croma-tizen/` | Fork do jellyfin-tizen | `croma` |
| `croma-android/` | Fork do jellyfin-android, sem mudanças; o destino dele está em conversa (app em Dart) | `croma` |
| `croma-v1/` | Croma v1, **arquivado** (só referência) | `main` |
| `croma-org/` | Perfil da organização (`Croma-plataform/.github`, público) | `main` |
| `jellyfin-server/` | Clone de referência antigo; não é mais necessário e pode ser apagado | — |

- Os forks são repositórios comuns, com o Jellyfin como `upstream` e a organização como `origin`; o GitHub Actions está desativado neles.
- O `croma-identidade` e o `croma-servidor` têm `CLAUDE.md` próprios.
- **Git:** só faça commit ou push quando o usuário pedir. Cada commit vai para o repositório da pasta em que foi feito; confira com `git -C <pasta> status` antes.

## Arquitetura

O desktop e o Tizen rodam a **mesma interface web**. A marca nasce no `croma-identidade` e é aplicada no `croma-web`, que o servidor serve pelo `--webdir` (navegador e `croma-desktop`) e o `croma-tizen` empacota no `.wgt`.

- **Versões casadas:** web e servidor na mesma versão (v12.4).
- **Base do web:** `jellyfin-web`, não `jellyfin-vue` (só o `jellyfin-web` tem o layout de TV e a integração com o Tizen).
- **Licença:** o código é GPL, e o nome e o logo "Jellyfin" não podem aparecer no produto.
- **Máquinas:**
  - **Linux (Fedora, usuário `cintra_man`, pasta `~/Documentos/Projetos/Codes/Croma-plataform`):** máquina principal; o servidor roda aqui como serviço. Tem `gh` (logado como Cintriano), Node 24 como `node-24`/`npm-24` (o `node` ainda é o 22; o `verificar.sh` resolve, e `sudo dnf swap nodejs22-bin nodejs24-bin` acerta de vez), Chrome, o .NET SDK 10 em `~/.dotnet` (`export DOTNET_ROOT=$HOME/.dotnet PATH=$HOME/.dotnet:$PATH`; o do Fedora é antigo demais) e o `git-filter-repo`. O git global está como "Your Name": cada repositório tem `user.name Cintriano` e o e-mail do usuário configurados localmente; faça o mesmo num clone novo.
  - **CintraMan (Windows):** binário oficial v12.4, pasta ainda no layout antigo (migração em `CROMA.md`, "Máquina CintraMan"). Conexão lenta: prefira espelhos rápidos e `curl -C -`. Sem .NET SDK.

## Identidade visual oficial: v0.1 "Barras"

**Decisão do usuário (05/11/2026):** a identidade oficial é a **v0.1 "Barras", como está**. O manual é a fonte da verdade: `croma-identidade/v0.1-barras/MANUAL.md`. Confira toda proposta visual contra ele.

- **Logotipo:** "CR▭MA", em que o "O" é a moldura 16:9 com a faixa de 7 barras (`croma-identidade/v0.1-barras/logos/`).
- **Formas:** cantos vivos em tudo; a moldura grossa emoldura imagens. A única curva é a máscara de ícone do sistema.
- **Cores:**
  - neutros: Sinal `#0B0B0C` (fundo), Grafite `#17181A`, Linha `#2A2B2E`, Cinza médio `#8A8B8E`, Névoa `#A3A3A0`, Fósforo `#F2F2F0`;
  - barras de 75%, **uma por seção**: Início `#C0C0C0`, Audiovisual `#C0C000`, Áudios `#00C000`, Fotos `#C000C0`, Leitura `#0000C0` (`#3B3BFF` em elementos pequenos), TV ao vivo `#C00000` (reservado), ciano `#00C0C0` livre;
  - a cor da seção só aparece em sinais pequenos; o foco é sempre Fósforo.
- **Tipografia:** Archivo Expandida 800 em títulos, Archivo na interface, IBM Plex Mono em dados, tempos e rótulos (rótulos em caixa alta).
- **TV:** escala 2×, margem segura de 96 px nas laterais e 54 px em cima e embaixo, foco com borda Fósforo de 8 px.
- **Itens sem arte** usam a "capa gerada" do manual.
- **Conceitos do usuário:** barras de cor das TVs antigas; moldura da National Geographic, mas horizontal, como uma tela de TV; "croma" como luz e espectro (comprimentos de onda).
- **CAPRA:** o Croma deixou de seguir a marca da CAPRA; a v0.2 (`croma-identidade/v0.2-capra/`) fica arquivada. **Não altere o repositório da CAPRA** (https://github.com/Cintriano/Capra) sem pedido.
- **Canvas de design:** https://claude.ai/artifact/AUKTY2yvnHh4ZYk1c7qpLi (páginas "v0.1 Barras" e "v0.2 Direções CAPRA"). Antes de publicar nele, leia `croma-identidade/v0.1-barras/fontes/canvas.json`. No Windows, use caminhos longos (`C:\Users\<usuário>\...`): o caminho curto (`CINTRA~1`) é bloqueado.

## Convenções

- **Boas práticas, sem gambiarras (decisão do usuário, 07/11/2026):** implemente do jeito certo, mesmo que exija mudar o núcleo do servidor ou do web. Um dado que pertence a um objeto do servidor (como o subtipo de uma biblioteca) fica no modelo desse objeto, não em configurações paralelas dos clientes. Plugin é usado quando é o mecanismo certo, não para evitar mexer no núcleo. Nos forks, mudanças pequenas, isoladas e em commits por funcionalidade, para o rebase continuar viável.
- **Plano:** o `PLANO.md` é o roteiro; marque as tarefas feitas lá e mantenha o "Onde paramos" curto e atual (o histórico vai para `legado/historico-sessoes.md`). Um módulo só está pronto com os testes dele passando. **Especificações** ficam em `specs/`, uma por assunto; o que foi descartado ou superado vai para `legado/`. Detalhes de implementação ficam no README do repositório onde o código mora; o mapa do código, no `CROMA.md`.
- **Identidade:** convenções e scripts no `croma-identidade/README.md`. Arquivos gerados por script não são editados à mão.
- **Croma v1:** só referência; leve as funções para o v2, não o evolua (`npm install` e `npm run dev` dentro da pasta).
- **O acervo do usuário é intocável (incidente de 08/11/2026, `specs/varredura-bau.md`):** antes de indicar qualquer ação do servidor que grave ou apague arquivos (substituir imagens, salvar NFO, trickplay, legendas), confirme no código o que ela faz e teste numa cópia, nunca no acervo real. Durante o desenvolvimento o disco do acervo fica montado só leitura.
- **Conta do usuário:** o agente não usa a conta de administrador do usuário nem cria ou registra a senha dele. Para testar, use o servidor de teste (`ferramentas/servidor_teste.py`, porta 8097).
