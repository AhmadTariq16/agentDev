from fastapi import FastAPI

from src.app.api.router import api_router
from src.app.core.config import get_settings
from src.app.core.logging import configure_logging


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
    )

    app.include_router(api_router)
    return app


app = create_app()

