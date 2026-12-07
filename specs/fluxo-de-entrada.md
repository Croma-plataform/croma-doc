# Fluxo de entrada da mídia

**Situação: ideia para o futuro, fora do escopo por enquanto** (pedido do usuário, 05/12/2026). Entra depois do web completo (`PLANO.md`, Etapa 4). As decisões abaixo foram tomadas na conversa de 05/12/2026; o resto fica para o desenho técnico, quando o fluxo entrar no escopo.

## Objetivo

Controlar dentro do Croma **todo o caminho da mídia até o acervo**: descobrir o que falta, buscar, conferir, aprovar e só então gravar. Começa pelas músicas e depois vale para **todas as mídias**. Inclui a verificação da qualidade dos arquivos (pedido de 09/11/2026), que vira a etapa 5.

## Etapas (descritas pelo usuário)

1. **Pendentes:** uma tela consulta a fonte (a API do Spotify ou outro serviço) e mostra o que existe lá e ainda não está no acervo.
2. **Captura:** **agendada** ou disparada **à mão por um botão**.
3. **Conferência:** o usuário **ouve na hora** e vê se é a gravação certa. Se veio errada, ele **cola o link correto** e o Croma tenta de novo.
4. **Metadados:** o usuário confere se batem (título, artista, álbum, capa etc.).
5. **Integridade e qualidade:** o arquivo não está corrompido e não é compactado demais.
6. **Aprovação.**
7. **Entrada no acervo**, no padrão Baú.

## Decisões do usuário (05/12/2026)

- **Tudo dentro do Croma:** a lógica do DAG `pipe_spotify` do Airflow passa a fazer parte do Croma e **deixa de ser Airflow** (não é chamar o DAG; é trazer o que ele faz).
- **Não passa pelo data lake (Baú):** a `landing` e as outras zonas do lake não são usadas para a mídia (essa parte da arquitetura do Baú precisa ser revista no DL_HERMES). O lake vai ter esses dados, mas **levá-los ao lake é responsabilidade do lake**, não do Croma.
- **Serviços separados:** o servidor atual (fork do Jellyfin) continua só **servindo a mídia aos clientes**. Captura, verificações e gravação no acervo rodam em **vários serviços assíncronos**, separados, para um não gargalar o outro.
- **Banco de estados:** um banco dos serviços de entrada controla o estado de cada item em cada etapa. Não é o banco do Jellyfin (que só conhece o que já está numa biblioteca) nem o catálogo do Baú.
- **Linguagem: C# (.NET), a mesma do servidor**, para manter o sistema coerente (o usuário chegou a dizer Python e mudou na mesma conversa). O `pipe_spotify` é reescrito; o código e os 71 testes dele servem de referência do comportamento.
- **Telas dedicadas de gestão** no Croma mostram o status de cada mídia e conduzem a entrada.
- **Aprovação depende do tipo:** **música sempre manual** (o arquivo pode estar bom e ser a gravação errada: outra versão, ao vivo, cover); **filmes e séries automáticos quando todas as checagens passam** (lá é muito difícil vir a obra errada). Podcasts e livros se decidem quando entrarem.
- **Nuvem sem restrição:** nenhuma mídia do acervo é única (tudo pode ser baixado de novo), então arquivos e trechos podem ir para o Google Colab. As verificações pesadas vão para lá (o usuário tem créditos com GPU).

## Gestão das mídias (pedido do usuário, 06/12/2026)

O usuário reforçou que quer **gerir todas as mídias por dentro do Croma**: um lugar para **ver a integridade dos arquivos** e para **injetar arquivos e mídias novas**. Isso amplia o desenho acima em dois pontos, ainda a decidir:

- **Entrada manual:** além da captura pela fonte (etapas 1 e 2), escolher arquivos do computador. Eles seguem o mesmo caminho: área de espera, conferência, metadados, integridade, aprovação e entrada no padrão Baú. É o mesmo princípio das capas: o usuário escolhe o arquivo, e o Croma dá o nome e o lugar do padrão.
- **Integridade do acervo atual:** a pergunta de "Alcance", abaixo, ganha peso. O pedido indica conferir também o que já está no acervo, não só o que entra.

A prioridade continua sendo a do `PLANO.md` (Etapa 4, depois do web completo), até o usuário decidir antecipar.

## Regras que já valem

- **O acervo é intocável** (`CLAUDE.md`, incidente de 08/11/2026). O que chega fica numa **área de espera fora do acervo**; só a etapa 7 grava, e só no padrão Baú do DL_HERMES. Um único componente grava: copia, confere o `sha256` e só então move, para nunca deixar um arquivo pela metade; depois atualiza o padrão (por exemplo, o `playlist.json`) e pede ao servidor que varra só aquela pasta. Sempre testado numa cópia do acervo antes de valer.
- O código que roda na GPU do Colab será Python (é o ambiente de lá); o lado C# só orquestra.

## Ponto de partida

- **`pipe_spotify`** (Airflow, `~/Documentos/Projetos/Codes/Airflow/pipelines/pipe_spotify/`; documentado no DL_HERMES em `docs/bibliotecas/musicas-ferramentas.md`): lê as playlists do Spotify, preenche os `playlist.json`, baixa as faixas que faltam, propõe pares para faixas sem `spotify_id`, grava as tags ID3 e mantém os `BAU_UUID`; roda todo dia ou pela mão. Ao redor dele há um **player de revisão** e um **relatório de pendentes**, e as correções manuais ficam em `decisoes_spotify.csv`.
- **Identidade:** o `BAU_UUID` (decisão D24 do DL_HERMES) identifica coleção, faixa e arquivo e pode ligar o registro da entrada, o arquivo no acervo e o item do Jellyfin.
- **Catálogo do Baú** (DL_HERMES, `docs/bau/arquitetura.md`, não construído): o desenho dele serve de inspiração para o banco de estados, com status por arquivo, resultado de cada checagem (`resultado_qualidade`), execuções e o hash em dois níveis (`quick_hash` e `sha256`).

## Desenho a fazer (quando entrar no escopo)

- **Ciclo de estados** comum a todas as mídias, por exemplo `pendente na fonte → capturando → capturado → em conferência → em verificação → aprovado → no acervo`, com as saídas `falhou`, `reprovado` (quarentena) e `corrigir` (link novo, volta para a captura).
- **Checagens por tipo**, cada uma com resultado `passou`, `aviso`, `reprovou` ou `pendente`, num contrato por tipo de mídia. Decidir o que reprova e o que só avisa, e se uma mídia do acervo pode perder a aprovação (por exemplo, se o `sha256` mudar). Primeiras ideias:

| Tipo | Integridade | Qualidade e conferência |
|---|---|---|
| Música | decodifica do começo ao fim sem erro (ffmpeg) | duração igual à da fonte; codec e taxa de bits; **corte do espectro** (um "320 kbps" vindo de 128 corta perto de 16 kHz); clipping e volume; silêncio sobrando; **impressão digital** (Chromaprint/AcoustID) para saber se é a gravação certa; capa e tags coerentes |
| Filme e episódio | decodifica inteiro; faixas legíveis | duração igual à do TMDB; resolução, HDR e taxa de bits compatível; idiomas das faixas; edição certa; detectar gravação de cinema ou upscale (GPU) |
| Podcast | decodifica inteiro | duração igual à do feed; volume |
| Livro | EPUB válido (epubcheck); PDF abre | páginas, capa, `book.json` |

- **Serviços:** a divisão (por exemplo captura, verificações, gravação no acervo), a fila entre eles, o banco (SQLite ou PostgreSQL, conforme quantos gravam ao mesmo tempo), como as telas falam com os serviços e como eles aceitam o login do Croma.
- **Conferência:** o link correto colado vira dado guardado (para não errar de novo) e cada item guarda o histórico de tentativas. Decidir se dá para aprovar músicas em lote e o que acontece com um filme que reprova uma checagem.
- **Nuvem:** o que vai para o Colab (detectar upscale ou gravação de cinema, qualidade do vídeo sem referência, transcrição, idioma das faixas); a impressão digital, o espectro e a decodificação são leves e rodam local. Mandar só o necessário (o áudio, trechos do vídeo) economiza envio e unidades.
- **Alcance:** o status vale só para o que entra daqui em diante ou também para todo o acervo atual, com conferência periódica (o `sha256` revela arquivo corrompido com o tempo)? Fontes além do Spotify; de onde vêm filmes, séries, podcasts e livros; como migrar o `pipe_spotify` e o histórico de `_management/spotify/`; o destino do player de revisão e do relatório de pendentes.

## Referência: como o Fôlego usa o Colab

Lido em 05/12/2026 em `~/Documentos/Projetos/Codes/Folego/folego-oficina/` (só a estrutura da integração com o Colab):

- **Colab CLI oficial** (`google-colab-cli`, login pelo `gcloud auth application-default login`): o orquestrador abre a sessão (`colab new --gpu T4`), instala os pacotes, sobe o código e, por lote, envia um `.tar` com as entradas, roda o `exec` e baixa um `.tar` com as saídas. No fim, com erro ou Ctrl+C, **sempre** `colab stop`, mais um comando `parar` de segurança.
- **Fila em pastas, tolerante a quedas:** `jobs/pendente|andamento|feito|erro/<id>.json`; quem executa manda um **batimento por minuto**, e um lote sem batimento há 20 min volta para a fila; cada lote é **idempotente por item e por etapa**; o fim do lote é confirmado por um **marcador na saída** (o código de saída do `exec` não é documentado).
- **Proteções de gasto:** 3 tentativas por lote; 3 lotes seguidos sem acerto param tudo; **reserva mínima de unidades** (nunca 0: com saldo zerado o Colab volta ao plano grátis, que proíbe a CLI).
- **Confirmação em duas fases:** primeiro uma **estimativa** (unidades previstas, saldo, vale 10 min, uso único), depois o trabalho criado a partir dela; o Colab só dispara pela interface. O custo vem de um modelo com coeficientes medidos (sessão, carga do modelo por lote, taxa por minuto).
- **Executor genérico:** o mesmo worker roda na CPU local ou numa máquina alugada, como alternativa ao Colab.
- **Serviço com tipos de trabalho:** cada tipo declara nome, pista (para não disputar recursos), se consome Colab, se é retomável, `validar`, `estimar` e `executar`; o contexto oferece progresso, log e cancelamento. O app fala só com o servidor, que repassa ao serviço apenas para o administrador.
- **Um único escritor do acervo:** o serviço gera resultados, e outro componente grava, com simulação, cópia do que muda e registro de cada gravação.
- **Testes:** um **Colab falso** que simula a CLI (inclusive a queda da sessão) e testes baratos com a nuvem de verdade (sessão só CPU, custo ~0; teste rápido de GPU, ~0,05 unidade).

Para o Croma: a fila do Fôlego é em pastas e o Croma terá um banco de estados; dá para juntar os dois (estado no banco, entradas e saídas grandes em pastas).
