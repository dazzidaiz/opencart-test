import pytest

# Configuración global para todos los tests
@pytest.fixture(scope="function")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        # Carpeta donde se guardan los videos
        "record_video_dir": "test-results/videos/",
        # Tamaño del video (HD)
        "record_video_size": {"width": 1280, "height": 720}
    }

