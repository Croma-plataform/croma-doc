# Gestão das mídias

**Situação: estrutura aprovada pelo usuário em 06/12/2026; implementação ainda não marcada** ("deixa só documentado porque a gente não vai implementar isso ainda"). O usuário quer **gerir todas as mídias por dentro do Croma**: ver o estado do acervo, a integridade dos arquivos e corrigir o que está errado, num lugar separado da navegação de assistir e ouvir.

**Alcance desta spec (decisão do usuário, 06/12/2026):** o detalhe vale só para **as mídias que já existem** no acervo. Tudo que **traz mídia de fora** (captura pela fonte, arquivos novos escolhidos à mão) fica **só no alto nível** (última seção) e continua em `fluxo-de-entrada.md`, para detalhar depois.

## Onde fica

**Decisão do usuário (06/12/2026): dentro do Painel**, por enquanto, junto do que o Painel já faz com as bibliotecas (adicionar, editar, escanear). O menu do Painel ganha uma seção **"Acervo"** (como as seções "Servidor", "Dispositivos" e "Avançado" que ele já tem, em `apps/dashboard/components/drawer/sections/`), com as páginas em `/dashboard/acervo/...`.

- **Só administradores**, como o resto do Painel.
- **Plataformas:** desktop e celular (o Painel já é responsivo). A TV não abre o Painel.
- **Visual:** o tema Croma do Painel (sem cor de seção). Dados, tempos, tamanhos e caminhos em IBM Plex Mono, como no manual.
- Uma página própria fora do Painel (um botão na barra lateral) fica para depois, se a gestão crescer.

## Processos por tipo de mídia

Cada tipo de mídia tem processos próprios: a música tem **letra**; o filme e a série não têm letra, mas têm **legenda** e **faixas de áudio**, que são outra coisa. Por isso, primeiro o mapa dos processos.

**Processos comuns a todos os tipos** (mesmo nome e mesma posição em toda página):

| Processo | O que confere | O que corrige |
|---|---|---|
| **Arquivos** | o arquivo existe, não mudou, abre, decodifica inteiro, o `sha256` não mudou sozinho; formato e qualidade acima do piso do tipo | só mostra (baixar de novo é da entrada de mídia) |
| **Metadados** | os campos obrigatórios do tipo e os identificadores externos | o editor de metadados no campo que falta; identificar de novo |
| **Imagens** | a capa (e, no audiovisual, o fundo e o logo) existe e tem tamanho bom | a escolha de capas do Baú (já feita) |
| **Padrão Baú** | pastas, nomes, os `.json` do padrão e o `BAU_UUID` | só mostra, até o usuário liberar correções no acervo |
| **Duplicados** | o mesmo item duas vezes (identificador externo, título e ano, impressão digital do áudio) | só mostra |

**Processos de um tipo só:**

| Processo | Tipos | O que confere |
|---|---|---|
| **Letras** | músicas | tem letra; sincronizada (`.lrc`) ou simples; idioma |
| **Legendas** | filmes, séries, documentários | idiomas exigidos; embutida ou externa; forçada e para surdos |
| **Faixas de áudio** | filmes, séries, documentários | idioma original presente; dublagem; formato (estéreo, 5.1) |
| **Capítulos** | filmes, documentários, audiolivros | tem capítulos; têm nome |
| **Episódios** | séries, documentários (séries), podcasts | episódios faltando, numeração, especiais |
| **Volumes** | livros, HQs, mangás | a sequência de volumes e as lacunas da coleção |
| **Dados da foto** | fotos | data, local e orientação (EXIF) |

**O mapa:**

| Tipo | Processos (em ordem) |
|---|---|
| Filmes, Documentários (filmes) | Arquivos · Metadados · Imagens · Legendas · Faixas de áudio · Capítulos · Padrão Baú · Duplicados |
| Séries, Documentários (séries) | Arquivos · Metadados · Imagens · **Episódios** · Legendas · Faixas de áudio · Padrão Baú · Duplicados |
| Músicas | Arquivos · Metadados · Imagens · **Letras** · Padrão Baú · Duplicados |
| Podcasts | Arquivos · Metadados · Imagens · **Episódios** · Padrão Baú |
| Audiolivros | Arquivos · Metadados · Imagens · **Capítulos** · Padrão Baú |
| Livros, HQs, Mangás | Arquivos · Metadados · Imagens · **Volumes** · Padrão Baú · Duplicados |
| Fotos | Arquivos · **Dados da foto** · Duplicados |

Ideias para depois, fora do mapa por enquanto: transcrição dos podcasts, sincronização das legendas, miniaturas da linha do tempo (trickplay).

## Estrutura: conteúdo por fora, processo por dentro

O usuário preferiu abas por processo, mas os processos mudam conforme a mídia, e ele perguntou se não ficaria melhor por conteúdo. **Aprovado pelo usuário (06/12/2026):** juntar os dois.

- **No menu do Painel, o conteúdo:** a seção "Acervo" tem **Visão geral**, as quatro seções (Audiovisual, Áudios, Leitura, Fotos), que abrem os subtipos embaixo (como "Bibliotecas" já abre itens embaixo no menu do Painel), e **Conferências** (as tarefas: rodando, na fila, histórico, agenda e "rodar agora").
- **Dentro de cada subtipo, as abas são os processos** daquele tipo, na ordem do mapa, mais um **Resumo** no começo. Uma página nunca mostra uma aba que não serve ao tipo (Músicas não tem "Legendas"), e as abas comuns ficam sempre no mesmo lugar.
- **Cada aba de processo** tem a fila de problemas daquele processo (agrupada por tipo de problema, do mais grave ao mais leve) e a tabela dos itens com as colunas do processo (em Legendas: idiomas, embutida ou externa; em Letras: sincronizada ou não). A biblioteca entra como filtro. No celular, a tabela vira uma lista.
- **A Visão geral é a vista por processo:** uma matriz com os tipos nas linhas e os processos nas colunas, e o número de problemas em cada célula. Clicar numa célula abre aquele processo daquele tipo. É assim que se responde "como está a integridade de tudo" sem ter abas vazias.
- **Ao abrir um item:** os arquivos (caminho, tamanho, formato, faixas), o resultado de cada processo com data, os metadados e as capas, com as ações.

**Por que não o processo por fora:** uma aba "Letras" só serve às músicas e uma "Legendas" só ao audiovisual; dentro de cada processo seria preciso escolher o tipo de novo, e as colunas e os filtros mudam por tipo de qualquer jeito (os metadados de um filme têm TMDB; os de uma faixa têm artista e álbum). Com o conteúdo por fora, cada página é coerente, e a matriz da Visão geral devolve a vista por processo.

## O que se confere

Cada conferência dá um resultado por item: **passou**, **aviso**, **reprovou** ou **pendente**, com a data. Reprovar vira um **problema**; aviso fica visível, mas não entra na contagem principal. As conferências **só leem o acervo**.

### Nível 1: o que o servidor já sabe (sem mudar o servidor)

A API de itens do servidor já filtra parte disso (`HasOverview`, `HasTmdbId`, `HasImdbId`, `IsMissing`, `ImageTypes`, `HasSubtitles`, campos `Path` e `MediaSources`), e o resto sai dos campos que já vêm na resposta:

- **Metadados faltando**, por tipo: sinopse, ano, gênero, identificador externo (TMDB e IMDb no filme e na série), número da faixa e do disco, artista, autor;
- **Capa faltando** (o item não tem imagem principal) e capa pequena demais;
- **Episódios faltando** na temporada (o servidor marca como ausentes);
- **Legendas:** filmes e episódios sem legenda no idioma escolhido;
- **Formato:** codec, resolução, taxa de bits e HDR do vídeo; codec e taxa de bits do áudio; o que ficou abaixo de um piso definido pelo usuário vira aviso;
- **Duplicados prováveis:** mesmo identificador externo, ou mesmo título e ano, em dois itens.

### Nível 2: os arquivos (conferência nova, no servidor)

Uma **tarefa agendada** nova no servidor (o mecanismo de tarefas do próprio Jellyfin, que também aparece no Painel), que percorre os arquivos das bibliotecas **sem gravar nada no acervo**:

- **Existe e não mudou:** o arquivo ainda está no caminho, com o mesmo tamanho e a mesma data. Hoje um arquivo que some só é notado na próxima varredura, que tira o item da biblioteca; a conferência avisa antes;
- **Abre:** o cabeçalho é lido pelo `ffprobe` (duração, faixas) e o resultado bate com o que o servidor guardou;
- **Decodifica inteiro** (conferência pesada): o `ffmpeg` lê o arquivo do começo ao fim e anota os erros. Roda de madrugada, com limite de CPU e em lotes que podem parar e continuar;
- **Impressão digital do arquivo:** o `sha256` de cada arquivo, guardado na primeira conferência. Nas seguintes, um hash diferente com a mesma data e o mesmo tamanho indica **corrupção silenciosa** (o disco estragou o arquivo). Primeiro um hash rápido (início, meio e fim do arquivo); o completo, de madrugada;
- **Livros:** o EPUB abre (estrutura e índice) e o PDF abre e tem páginas.

### Nível 3: o padrão Baú

Confere se o acervo segue o padrão descrito em `varredura-bau.md`, só lendo:

- pastas e nomes no lugar do padrão, para cada tipo;
- capas onde o padrão manda (`metadata/cover`, `metadata/covers/<faixa>`, `metadata/images/poster`), a mesma tabela de "Capas no acervo";
- `playlist.json` e `book.json` legíveis e de acordo com os arquivos da pasta (faixa listada sem arquivo, arquivo sem estar na lista);
- `BAU_UUID` presente nas tags e sem repetição (decisão D24 do DL_HERMES).

## Onde ficam os resultados

Seguindo a regra de "boas práticas, sem gambiarras": o resultado de uma conferência **pertence ao arquivo do item no servidor**, então fica **no servidor**, numa tabela do Croma ligada ao item e ao caminho do arquivo (o código em `croma-servidor/croma/`, com a migração do banco), exposta por uma API do Croma só para administradores. Não fica no navegador nem em arquivos ao lado da mídia (o acervo é só leitura).

## Ações

As ações se dividem pelo que elas tocam, e a tela deixa isso claro antes de cada uma:

| Grupo | Exemplos | Toca o acervo? | Regra |
|---|---|---|---|
| **Só o banco do Croma** | editar metadados (com os campos travados), identificar de novo, atualizar metadados sem substituir imagens, escanear uma pasta, marcar um aviso como aceito | não, desde que os gravadores de NFO e de imagens continuem desligados | confirmar no código que a ação não grava arquivo antes de ligá-la na gestão |
| **Grava no acervo, já liberado** | escolher, enviar ou trocar a capa (a gravação de capas de 06/12/2026, que cria um arquivo com nome novo e renomeia, sem apagar) | sim, só nas pastas de imagem do padrão | o que já vale em "Capas no acervo" |
| **Grava no acervo, ainda não liberado** | gravar tags, corrigir nomes de pasta, mover arquivos, apagar | sim | **fica fora** até o usuário decidir cada uma; quando entrar: simular antes, mostrar o que muda, confirmar, registrar cada gravação e testar numa cópia do acervo |

- **Apagar mídia fica escondido na gestão.** A ação "Excluir" do Jellyfin apaga o arquivo do disco; o incidente de 08/11/2026 (`varredura-bau.md`) vale aqui também. Antes de qualquer tela oferecer exclusão, conferir no código o que ela apaga e quem tem a permissão.
- Cada correção sai do problema para a ação certa: "sem capa" abre a escolha de capas; "metadados faltando" abre o editor no campo que falta; "arquivo ilegível" mostra o erro do `ffmpeg` e o caminho, porque a correção (baixar de novo) é da entrada de mídia.

## Etapas de implementação

Cada etapa separa a parte **leve** (código, testes de unidade, lint, `tsc`) da **pesada** (build, compilar o servidor, E2E, conferência no navegador, publicar), que roda quando o usuário escolher.

| Etapa | O que entrega | Onde | Servidor muda? |
|---|---|---|---|
| **G0 · Decisões** | as respostas da seção "Decisões do usuário" | — | — |
| **G1 · Casca** | a seção "Acervo" no menu do Painel, as páginas por subtipo com as abas de processo do mapa, a Visão geral com as contagens que a API já dá | web | não |
| **G2 · Processos do nível 1** | as abas Metadados, Imagens, Legendas, Faixas de áudio, Capítulos, Episódios, Volumes e Duplicados com o que a API atual já dá, a página do item e os atalhos para o editor de metadados e as capas | web | não |
| **G3 · Arquivos, nível 2 (leve)** | a tarefa agendada (existe, não mudou, abre), a tabela de resultados, a API do Croma, a aba Arquivos e a página Conferências | servidor e web | sim |
| **G4 · Arquivos, nível 2 (pesado)** | decodificar inteiro e o `sha256`, de madrugada, em lotes, com limite de CPU; alerta de corrupção silenciosa | servidor | sim |
| **G5 · Padrão Baú e Letras** | as conferências do padrão, por tipo, e a aba Letras (ler as letras guardadas pede o servidor) | servidor e web | sim |
| **G6 · Ações novas** | só as que o usuário liberar, uma de cada vez, com simulação e registro | servidor e web | conforme a ação |

G1 e G2 rodam só no web, só leem e usam o que o servidor já tem. São a forma mais rápida de ter a tela em uso e decidir o resto com ela na mão. G3 em diante mexe no servidor (precisa de aval para compilar) e é testado no servidor de teste com uma cópia pequena da mídia de teste, nunca no acervo.

**Testes:** Vitest das funções puras (o mapa de processos por tipo, classificar o estado, agrupar problemas, montar as colunas por processo); testes do servidor para a tarefa e a API (com arquivos de teste truncados e corrompidos de propósito); E2E na mídia de teste: a conta `admin` vê a seção Acervo no Painel, Músicas tem a aba Letras e não tem Legendas, um item sem capa aparece em Imagens, e a correção leva à escolha de capas.

## Decisões do usuário

**Tomadas (06/12/2026):**

- a gestão fica **no Painel**, por enquanto;
- **mapear os processos antes**, porque eles mudam conforme a mídia (seção "Processos por tipo de mídia");
- **a estrutura:** conteúdo no menu do Painel, processos nas abas de cada subtipo e a matriz tipo × processo na Visão geral (seção "Estrutura").

**Pendentes:**

1. **O mapa:** faltam ou sobram processos em algum tipo? (revisar quando a implementação for marcada)
2. **O que reprova e o que só avisa,** por processo (por exemplo: falta de legenda em português é aviso; arquivo ilegível reprova), e os pisos de formato (taxa de bits mínima da música, resolução mínima do filme).
3. **A frequência das conferências pesadas** (decodificar inteiro e `sha256`): todo o acervo de uma vez e depois só o que mudou, ou uma fração por noite.
4. **Quais ações do grupo "ainda não liberado"** entram primeiro, se alguma.

## Entrada de mídia nova (só o alto nível)

Fica para detalhar depois, em `fluxo-de-entrada.md`. Na gestão, ela entra como uma página **"Entrada"** a mais na seção Acervo do Painel, que acompanha o que está chegando:

- **Pela fonte:** os pendentes de cada fonte (Spotify primeiro), a captura agendada ou por botão, a conferência ouvindo, os metadados, a integridade, a aprovação e a entrada no padrão Baú;
- **À mão:** escolher arquivos do computador, que seguem o mesmo caminho (área de espera fora do acervo, conferências, aprovação e gravação no padrão);
- os **mesmos processos** desta spec servem para o que entra, de modo que a gestão e a entrada compartilham as checagens e o banco de resultados;
- o desenho dos serviços, do banco de estados e da nuvem continua o de `fluxo-de-entrada.md`.
