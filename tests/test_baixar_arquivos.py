import os

def test_download_arquivo(page, tmp_path):
    page.goto("https://www.transfernow.net/pt/cld?utm_source=202508103hxk0f6q")
    page.pause()
    with page.expect_download() as download_info:
        page.get_by_role("link", name="Baixar tudo").click()
    download = download_info.value
    caminho_final = fr'C:\Users\Wagner\Automacao_Python\stores\test_importar_arquivo\{download.suggested_filename}'
    download.save_as(caminho_final)
    
    assert os.path.exists(caminho_final)