import logging
from logging.handlers import RotatingFileHandler

def setup_logger(name: str, log_file: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s %(name)s %(levelname)s %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
        c_handler = logging.StreamHandler()
        c_handler.setFormatter(formatter)
        f_handler = RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=3)
        f_handler.setFormatter(formatter)
        logger.addHandler(c_handler)
        logger.addHandler(f_handler)
    return logger

if __name__ == "__main__":
    log = setup_logger("vnias.submissions", "app.log")
    log.info("Manuscript submitted: VNIAS-2026-0001")
