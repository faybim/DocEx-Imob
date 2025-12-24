"""Entry-point do DocEx-Imob."""
from docex_imob.config import Config
from docex_imob.watcher import iniciar

if __name__ == "__main__":
    cfg = Config()
    iniciar(cfg)