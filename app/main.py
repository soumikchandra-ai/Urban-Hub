"""Entry point: joins FastAPI and NiceGUI."""
import logging

from fastapi import FastAPI
from nicegui import ui

from app.api.health import router as health_router
from app.config import settings
from app.ui.home import register_home_page

logging.basicConfig(level=logging.INFO)

app = FastAPI(title=settings.app_name)
app.include_router(health_router)
register_home_page()
ui.run_with(app, title=settings.app_name)