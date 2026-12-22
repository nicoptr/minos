import logging

from minos.config import Settings

log = logging.getLogger("minos")


def main() -> None:
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s"
    )
    settings = Settings.from_env()
    log.info("Minos started, polling %s", settings.polibench_api_url)


if __name__ == "__main__":
    main()
