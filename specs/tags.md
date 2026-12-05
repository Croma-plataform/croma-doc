# Tags

Tags e editor de tags trazidos do Croma v1 (`croma-v1`, marcos M3, M12 e M13). Implementado no D15 (13 a 15/11/2026). A avaliação original, de 05/11/2026, está em `legado/specs/tags-avaliacao-2026-11-05.md`.

## Decisões do usuário (13/11/2026)

- **Onde ficam:** só no Jellyfin (o campo `Tags` de cada item), sem plugin. Os JSONs do v1 entram por um script de backup e importação.
- **Escopo:** todas as bibliotecas (o Jellyfin já guarda `Tags` em qualquer item).
- **Níveis (`Nivel_N`):** não existem no Croma. Eram do conteúdo do disco Worm Hole, que saiu do escopo.

## Como funciona

- **Filtro:** o Jellyfin filtra por tags no modo "qualquer" (`?tags=`); o modo "todas" é feito no cliente. A lista de tags vem de `/Items/Filters`.
- **Editar:** no menu da seleção (segurar o botão do mouse sobre um cartão; só administrador), com as tags em comum, adicionar e remover para todos e sugestões das tags que já existem. O editor de um item pergunta a tag com a mesma lista. A edição em massa faz um `POST /Items/{id}` por item.
- **Trava:** ao editar, o campo Tags fica travado (`LockedFields`), para uma atualização de metadados não trocar as tags pelas palavras-chave do arquivo ou do TMDB. Testado: "substituir metadados existentes" não apaga as tags editadas.
- **Tags reservadas:** as que começam com `croma-` não aparecem nas telas de tags (`specs/colecoes.md`).
- **Backup e importação do v1:** `ferramentas/tags_v1.py` (`exportar` guarda as tags do Jellyfin num JSON; `importar --v1 PASTA` mostra o que viria dos JSONs do v1 antes de gravar).

## Código

- Lógica pura em `croma-web/src/components/croma/tags/` (normalização, sugestões `tagPicker`, edição em massa `bulkEdit`, modo "todas", URL da pesquisa e trava em `tagsApi.ts`); interface em `tagsEditor.js` e `tagPrompt.js`.
- Testes: `tags.test.ts`, `tagsApi.test.ts`, `ferramentas/e2e/test_tags.py`, `ferramentas/test_tags_v1.py` e o filtro e a trava em `ferramentas/e2e_servidor/test_bau.py`.
