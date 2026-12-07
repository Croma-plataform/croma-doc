"""Rolagem infinita nas listas das bibliotecas (pedido do usuário, 06/12/2026) e o link "Músicas" da barra lateral.

A mídia de teste tem 5 faixas; com o tamanho da leva em 2, a lista chega em 3 levas (2 + 2 + 1) conforme rola.
"""
import pytest

TABS = '.MuiTabs-root [role="tab"]'
FAIXAS = 5


def _leva(pagina, tamanho: int):
    """Põe o tamanho da leva (a preferência `libraryPageSize`, guardada no navegador por conta) e recarrega."""
    pagina.evaluate(
        "n => localStorage.setItem(window.ApiClient.getCurrentUserId() + '-libraryPageSize', String(n))", tamanho)
    pagina.reload()
    pagina.wait_for_load_state('networkidle')


def _inicios_das_buscas(pagina) -> list[int]:
    """Anota o `startIndex` de cada busca de faixas (`IncludeItemTypes=Audio`) feita a partir de agora."""
    inicios: list[int] = []

    def anotar(req):
        url = req.url
        if '/Items?' in url and 'Audio' in url and 'Limit=2' in url.replace('limit=', 'Limit='):
            consulta = dict(p.split('=', 1) for p in url.split('?', 1)[1].split('&') if '=' in p)
            inicios.append(int(consulta.get('startIndex', consulta.get('StartIndex', '0'))))
    pagina.on('request', anotar)
    return inicios


def _rolar_ate_o_fim(pagina, linhas, total: int):
    """Rola até o fim da página até `total` linhas aparecerem (ou desistir depois de algumas voltas)."""
    for _ in range(10):
        if linhas.count() >= total:
            break
        pagina.mouse.wheel(0, 5000)
        pagina.keyboard.press('End')
        pagina.wait_for_timeout(600)
    return linhas.count()


def test_lista_de_musicas_carrega_tudo_rolando_sem_setas_de_pagina(pagina, layout, ir, biblioteca):
    if layout == 'tv':
        pytest.skip('na TV a aba Músicas é a tela antiga (teste abaixo)')
    musicas = biblioteca('Músicas')
    ir(f'music?topParentId={musicas["id"]}&collectionType=music&tab=5')
    inicios = _inicios_das_buscas(pagina)
    _leva(pagina, 2)

    linhas = pagina.locator('.itemsContainer .listItem')
    linhas.first.wait_for()
    assert _rolar_ate_o_fim(pagina, linhas, FAIXAS) == FAIXAS
    # a lista é curta e o fim já aparece: as levas seguintes chegam sozinhas, uma busca por leva
    assert {0, 2, 4} <= set(inicios)
    # as setas de página saíram; a contagem mostra o total da biblioteca
    assert pagina.locator('button[title="Anterior"], button[title="Próximo"]').count() == 0
    assert pagina.get_by_test_id('items-more').count() == 0


def test_tv_aba_de_musicas_carrega_tudo_rolando(pagina, layout, ir, biblioteca):
    if layout != 'tv':
        pytest.skip('a tela antiga da aba Músicas só roda no modo TV')
    musicas = biblioteca('Músicas')
    ir(f'music?topParentId={musicas["id"]}&collectionType=music&tab=5')
    _leva(pagina, 2)

    aba = pagina.locator('.pageTabContent.is-active')
    linhas = aba.locator('.itemsContainer .listItem')
    linhas.first.wait_for()
    assert _rolar_ate_o_fim(pagina, linhas, FAIXAS) == FAIXAS
    assert aba.locator('.btnNextPage, .btnPreviousPage').count() == 0
    assert aba.locator('.cromaInfiniteSentinel:not(.hide)').count() == 0


def test_tamanho_zero_carrega_tudo_de_uma_vez(pagina, layout, ir, biblioteca):
    if layout == 'tv':
        pytest.skip('coberto pelo teste da grade no desktop')
    musicas = biblioteca('Músicas')
    ir(f'music?topParentId={musicas["id"]}&collectionType=music&tab=5')
    _leva(pagina, 0)

    linhas = pagina.locator('.itemsContainer .listItem')
    linhas.first.wait_for()
    pagina.wait_for_timeout(500)
    assert linhas.count() == FAIXAS


def test_musicas_da_barra_lateral_abre_a_lista_de_faixas(pagina, layout, ir, biblioteca):
    if layout == 'tv':
        pytest.skip('a TV ainda usa o menu de bibliotecas do Jellyfin (módulo T03)')
    musicas = biblioteca('Músicas')
    # dentro da seção Áudios, a barra lateral mostra os subtipos
    ir(f'music?topParentId={musicas["id"]}&collectionType=music&tab=1')

    link = pagina.locator('.MuiDrawer-root a', has_text='Músicas').first
    assert 'tab=5' in (link.get_attribute('href') or '')
    link.click()
    pagina.wait_for_url('**tab=5**')
    assert pagina.locator(TABS + '[aria-selected="true"]').inner_text().strip() == 'Músicas'
    pagina.locator('.itemsContainer .listItem').first.wait_for()
