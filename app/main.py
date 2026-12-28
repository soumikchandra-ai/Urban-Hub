
"""Entry point: joins FastAPI and NiceGUI."""

import logging

from fastapi import FastAPI
from nicegui import ui

from app.api.auth import router as auth_router
from app.api.health import router as health_router
from app.config import settings

from app.ui.home import register_home_page
from app.ui.register import register_registration_page


# Configure logging
logging.basicConfig(level=logging.INFO)

# Create FastAPI application
app = FastAPI(title=settings.app_name)

# Register API routers
app.include_router(health_router)
app.include_router(auth_router)

# Register NiceGUI pages
register_home_page()
register_registration_page()

# Start NiceGUI using FastAPI
ui.run_with(app, title=settings.app_name)
