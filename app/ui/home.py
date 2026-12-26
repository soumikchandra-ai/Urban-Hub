"""Temporary home page."""
from nicegui import run, ui

from app.config import settings
from app.database import connection


def register_home_page() -> None:
    @ui.page("/")
    async def home() -> None:
        # Run the blocking check in a thread so the UI stays responsive.
        connected = await run.io_bound(connection.check_database)

        with ui.column().classes("w-full max-w-xl mx-auto p-6 gap-4"):
            ui.label(settings.app_name).classes("text-4xl font-bold")
            ui.label("Rent what you need. Book help at home.").classes("text-lg")
            if connected:
                ui.label("Database connected").classes("text-positive")
            else:
                ui.label(
                    "Database unavailable. Check that PostgreSQL is running "
                    "and that .env is correct."
                ).classes("text-negative")