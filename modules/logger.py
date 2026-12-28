import logging
from pathlib import Path

def setup_logger():

    project_dir = Path(__file__).resolve().parent.parent
    log_dir = project_dir / "logs"

    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / "mantix.log"

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )

    return logging.getLogger("MANTIX")


if __name__ == "__main__":


    logger = setup_logger()

    logger.info("MANTIX Logging System Started")

    print("MANTIX Logger Initialized Successfully!")
