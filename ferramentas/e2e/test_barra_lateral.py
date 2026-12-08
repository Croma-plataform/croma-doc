"""Barra lateral enxuta (pedidos do usuário, 06/12/2026): topo só com o logo, mais estreita e recolhível para os ícones."""
import pytest

GAVETA = '.MuiDrawer-docked .MuiDrawer-paper'


@pytest.fixture(autouse=True)
def so_desktop(layout):
    if layout == 'tv':
        pytest.skip('a TV ainda usa o menu de bibliotecas do Jellyfin (módulo T03)')


def largura(pagina) -> float:
    return pagina.locator(GAVETA).first.bounding_box()['width']


def test_topo_so_com_o_logo(pagina, ir, estado):
    ir('home')
    topo = pagina.locator(GAVETA).first.locator('a[aria-label="Croma"]')
    assert topo.count() == 1
    assert topo.inner_text().strip() == ''                  # sem nome do servidor nem versão
    assert topo.locator('img').count() == 1


def test_barra_mais_estreita_que_a_do_jellyfin(pagina, ir):
    ir('home')
    assert largura(pagina) < 240


def test_nenhum_nome_da_barra_aberta_fica_cortado(pagina, ir, biblioteca):
    """Mede a barra com todas as seções abertas: nada pode passar da largura (o texto mais longo é "Documentários (séries)")."""
    ir('home')
    botoes = pagina.locator(GAVETA + ' [role="button"][aria-expanded="false"]')
    assert botoes.count() >= 2, 'a barra deveria ter ao menos duas seções fechadas'
    while botoes.count():                   # cada clique tira o botão da lista dos fechados
        botoes.first.click()
    paper = pagina.locator(GAVETA).first
    cortados = paper.evaluate("""el => [...el.querySelectorAll('.MuiListItemText-root')]
        .filter(t => t.scrollWidth > t.clientWidth + 1 || t.getBoundingClientRect().right > el.getBoundingClientRect().right)
        .map(t => t.textContent)""")
    assert cortados == [], cortados


def test_recolher_deixa_so_os_icones_e_a_escolha_fica_guardada(pagina, ir, biblioteca):
    ir('home')
    aberta = largura(pagina)
    pagina.locator('.cromaDrawerToggle').click()
    pagina.wait_for_timeout(300)

    assert largura(pagina) < aberta / 2
    # os nomes continuam no DOM (leitor de tela), mas não aparecem
    audiovisual = pagina.locator(GAVETA + ' [role="button"]', has_text='Audiovisual').first
    assert audiovisual.get_attribute('title') == 'Audiovisual'
    assert audiovisual.bounding_box()['width'] <= largura(pagina)
    # o conteúdo ocupa o espaço que sobrou
    main = pagina.locator('main').first.bounding_box()
    assert abs(main['x'] - largura(pagina)) <= 1

    ir('home')                                               # recarrega: a escolha foi guardada
    assert largura(pagina) < aberta / 2

    pagina.locator('.cromaDrawerToggle').click()
    pagina.wait_for_timeout(300)
    assert abs(largura(pagina) - aberta) <= 1
    pagina.evaluate("localStorage.removeItem('croma-drawer-collapsed')")


def test_recolhida_a_secao_ainda_abre_os_subtipos_embaixo(pagina, ir):
    ir('home')
    pagina.locator('.cromaDrawerToggle').click()
    try:
        pagina.locator(GAVETA + ' [role="button"]', has_text='Audiovisual').first.click()
        filmes = pagina.locator(GAVETA + ' a[title="Filmes"]')
        assert filmes.count() == 1
        assert filmes.first.bounding_box()['width'] <= largura(pagina)
    finally:
        pagina.evaluate("localStorage.removeItem('croma-drawer-collapsed')")
