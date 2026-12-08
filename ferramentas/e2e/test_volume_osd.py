"""O volume aparece só no controle do player: o medidor de canto do Jellyfin (`volumeosd`) foi removido (07/12/2026)."""
import pytest

pytestmark = pytest.mark.usuario('tocador')


def test_mudar_o_volume_nao_mostra_o_medidor_do_canto(pagina, tocar, osd):
    tocar('Movie', 'Barras Capitulos (2004)')
    osd()

    pagina.evaluate("""() => {
        const slider = document.querySelector('.osdVolumeSlider');
        slider.value = slider.value > 30 ? 20 : 80;
        slider.dispatchEvent(new Event('input', { bubbles: true }));
        slider.dispatchEvent(new Event('change', { bubbles: true }));
    }""")
    pagina.wait_for_timeout(800)

    assert pagina.locator('.volumeOsd').count() == 0
