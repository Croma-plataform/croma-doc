"""Documentários (módulo D05): filmes e séries documentais numa aba só, a aba Temas e o tema no cartão."""
import pytest

TABS = '.MuiTabs-root [role="tab"]'


@pytest.fixture(autouse=True)
def so_desktop(layout):
    if layout == 'tv':
        pytest.skip('a TV entra no módulo T04')


def _ir_aos_documentarios(pagina, ir, biblioteca, aba=1):
    ir(f'movies?topParentId={biblioteca("Documentários (filmes)")["id"]}&collectionType=movies&tab={aba}')
    pagina.locator(TABS, has_text='Documentários').first.wait_for()


def _abrir(pagina, ir, biblioteca):
    _ir_aos_documentarios(pagina, ir, biblioteca)
    pagina.locator(TABS, has_text='Documentários').click()
    pagina.locator('[data-testid="grouped-items"] .card').first.wait_for()


def test_uma_aba_so_para_documentarios_e_temas_no_lugar_de_generos(pagina, ir, biblioteca):
    _ir_aos_documentarios(pagina, ir, biblioteca)
    abas = [t.strip() for t in pagina.locator(TABS).all_inner_texts()]
    assert abas == ['Resumo', 'Documentários', 'Coleções', 'Temas']


def test_a_biblioteca_de_series_documentais_mostra_as_mesmas_abas(pagina, ir, biblioteca):
    ir(f'tv?topParentId={biblioteca("Documentários (séries)")["id"]}&collectionType=tvshows&tab=1')
    pagina.locator(TABS, has_text='Documentários').first.wait_for()
    abas = [t.strip() for t in pagina.locator(TABS).all_inner_texts()]
    assert abas == ['Resumo', 'Documentários', 'Coleções', 'Temas']


def test_filme_e_serie_documentais_na_mesma_grade_com_etiqueta(pagina, ir, biblioteca):
    _abrir(pagina, ir, biblioteca)
    cartoes = pagina.locator('[data-testid="grouped-items"] .card')
    assert cartoes.count() == 2          # 1 filme documental + 1 série documental
    etiquetas = sorted(c.locator('.cardImageContainer[data-kind-label]').get_attribute('data-kind-label') for c in cartoes.all())
    assert etiquetas == ['Filme', 'Série']
    assert pagina.locator(TABS + '[aria-selected="true"]').inner_text().strip() == 'Documentários'


def test_cartao_mostra_o_tema_principal_ao_lado_do_ano(pagina, ir, biblioteca):
    _abrir(pagina, ir, biblioteca)
    filme = pagina.locator('[data-testid="grouped-items"] .card', has_text='Documental Um')
    # gêneros "Documentário;Drama": o primeiro tema é a etiqueta
    assert filme.locator('.cardEdition').text_content().strip() == 'Documentário'   # o CSS põe em caixa alta
    serie = pagina.locator('[data-testid="grouped-items"] .card', has_text='Serie Documental')
    assert serie.locator('.cardEdition').count() == 0     # sem gênero, sem etiqueta


def test_aba_temas_junta_os_temas_dos_documentarios(pagina, ir, biblioteca):
    _ir_aos_documentarios(pagina, ir, biblioteca)
    pagina.locator(TABS, has_text='Temas').click()
    pagina.locator('[data-testid="section-genre"]').first.wait_for()
    pagina.wait_for_function("document.querySelectorAll('[data-testid=section-genre]').length >= 2")
    nomes = {t.strip() for t in pagina.locator('[data-testid="section-genre"] h2').all_inner_texts()}
    assert nomes == {'Documentário', 'Drama'}


def test_filme_documental_nao_aparece_em_filmes(pagina, ir, biblioteca):
    ir(f'movies?topParentId={biblioteca("Filmes")["id"]}&collectionType=movies&tab=0')
    pagina.locator('.card').first.wait_for()
    nomes = ' '.join(pagina.locator('.card .cardText-first').all_inner_texts())
    assert 'Documental' not in nomes


def test_visual_da_aba_documentarios(pagina, ir, biblioteca, conferir):
    _abrir(pagina, ir, biblioteca)
    pagina.wait_for_timeout(500)
    conferir('grade-documentarios')
