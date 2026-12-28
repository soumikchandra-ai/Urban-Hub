"""Temporary home page."""
from nicegui import run, ui

from app.config import settings
from app.database import connection

# Static preview; these will come from the database later.
SERVICE_AREAS = {
    "Home Maintenance": "AC and appliance repair, electrical, plumbing, "
    "carpentry, painting and cleaning.",
    "Laundry & Garment Care": "Wash and fold, ironing, dry cleaning, "
    "stain removal and alterations.",
}


def register_home_page() -> None:
    @ui.page("/")
    async def home() -> None:
        # Run the blocking check in a thread so the UI stays responsive.
        connected = await run.io_bound(connection.check_database)

        with ui.column().classes("w-full max-w-xl mx-auto p-6 gap-4"):
            ui.label(settings.app_name).classes("text-4xl font-bold")
            ui.label("Home care and garment care, booked in one place.").classes(
                "text-lg"
            )
            for title, description in SERVICE_AREAS.items():
                with ui.card().classes("w-full"):
                    ui.label(title).classes("text-xl font-bold")
                    ui.label(description)
            if connected:
                ui.label("Database connected").classes("text-positive")
            else:
                ui.label(
                    "Database unavailable. Check that PostgreSQL is running "
                    "and that .env is correct."
                ).classes("text-negative")