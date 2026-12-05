# Croma — documentação

Servidor de mídia pessoal com identidade visual própria, feito sobre o Jellyfin (v12.4). Reúne filmes, séries e documentários; músicas, podcasts e audiolivros; livros, HQs e mangás; e fotos. Plataformas: desktop e TV Samsung QN90B (Tizen 6.5); a interface web é responsiva e já é usada no celular, e o app de celular será nativo em Dart, depois do web completo.

Este repositório (`croma-doc`) é a **documentação** do projeto, o hub: visão geral, arquitetura e especificações. O código e a marca ficam em repositórios próprios, na organização [`Croma-plataform`](https://github.com/Croma-plataform), clonados dentro desta pasta:

| Repositório | O que é |
|---|---|
| [`croma-identidade`](https://github.com/Croma-plataform/croma-identidade) | Identidade visual (v0.1 "Barras" oficial) |
| [`croma-servidor`](https://github.com/Croma-plataform/croma-servidor) | Servidor (fork do servidor do Jellyfin v12.4) |
| [`croma-web`](https://github.com/Croma-plataform/croma-web) | Interface web, compartilhada pelo desktop e pela TV |
| [`croma-desktop`](https://github.com/Croma-plataform/croma-desktop) | App desktop |
| [`croma-tizen`](https://github.com/Croma-plataform/croma-tizen) | App da TV Samsung |
| [`croma-android`](https://github.com/Croma-plataform/croma-android) | Fork do app Android do Jellyfin, sem mudanças (o app de celular será feito em Dart) |
| [`croma-v1`](https://github.com/Croma-plataform/croma-v1) | Croma v1, arquivado |
| [`.github`](https://github.com/Croma-plataform/.github) | Página de perfil da organização (pasta local `croma-org/`) |

- [`PLANO.md`](PLANO.md): plano de desenvolvimento por plataforma e por módulo, com os testes de cada um.
- [`CROMA.md`](CROMA.md): repositórios, versões, arquitetura, mapa do código e como clonar tudo.
- [`specs/`](specs/): especificações (seções, varredura do padrão Baú, coleções, tags, fluxo de entrada da mídia).
- [`GUIA.md`](GUIA.md): instalação e uso.
- [`legado/`](legado/): documentação superada, guardada para consulta.
