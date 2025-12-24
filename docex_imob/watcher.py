import logging, time, pathlib
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from docex_imob.config import Config

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

class Handler(FileSystemEventHandler):
    def __init__(self, cfg: Config):
        self.cfg = cfg

    def on_created(self, event):
        if event.is_directory: return
        p = pathlib.Path(event.src_path)
        if p.suffix.lower() not in {".pdf", ".doc", ".docx"}: return
        log.info(f"Novo arquivo detectado: {p.name}")

def iniciar(cfg: Config):
    handler = Handler(cfg)
    observer = Observer()
    observer.schedule(handler, str(cfg.pasta_monitorada), recursive=False)
    observer.start()
    log.info(f"Monitorando pasta: {cfg.pasta_monitorada}")
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt:
        log.info("Parada solicitada.")
        observer.stop()
    observer.join()