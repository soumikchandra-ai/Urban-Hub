
"""Urban Hub homepage."""

from nicegui import ui


def register_home_page():
    """Register the homepage route."""

    @ui.page("/")
    def home_page():

        # Page styling
        ui.colors(
            primary="#2563EB",
            secondary="#0F172A",
            accent="#10B981"
        )

        ui.query("body").style(
            "background-color: #F8FAFC; margin: 0;"
        )

        # Navigation bar
        with ui.row().classes(
            "w-full items-center justify-between px-8 py-4 "
            "bg-white shadow-sm"
        ):
            ui.label("URBAN HUB").classes(
                "text-2xl font-bold text-blue-600"
            )

            with ui.row().classes("items-center gap-6"):
                ui.link("Home", "/").classes(
                    "text-gray-700 font-medium"
                )

                ui.link("Register", "/register").classes(
                    "text-gray-700 font-medium"
                )

        # Main hero section
        with ui.column().classes(
            "w-full items-center justify-center text-center "
            "px-6 py-24"
        ):

            ui.label("Welcome to Urban Hub").classes(
                "text-5xl font-bold text-slate-900"
            )

            ui.label(
                "Your trusted platform for finding "
                "and booking everyday services."
            ).classes(
                "text-lg text-gray-600 mt-4 max-w-2xl"
            )

            # Action buttons
            with ui.row().classes(
                "gap-4 mt-8 justify-center"
            ):

                ui.button(
                    "Get Started",
                    on_click=lambda: ui.navigate.to("/register")
                ).props("color=primary unelevated").classes(
                    "px-8 py-3"
                )

                ui.button(
                    "Explore Services",
                    on_click=lambda: ui.notify(
                        "Services section coming soon!"
                    )
                ).props("outline color=primary").classes(
                    "px-8 py-3"
                )

        # Features section
        with ui.column().classes(
            "w-full items-center px-6 py-12 bg-white"
        ):

            ui.label("Why Choose Urban Hub?").classes(
                "text-3xl font-bold text-slate-900"
            )

            with ui.row().classes(
                "w-full max-w-5xl justify-center gap-6 mt-8"
            ):

                with ui.card().classes(
                    "w-72 p-6 shadow-sm"
                ):
                    ui.icon(
                        "search",
                        size="3rem"
                    ).classes("text-blue-600")

                    ui.label("Find Services").classes(
                        "text-xl font-bold mt-3"
                    )

                    ui.label(
                        "Discover suitable service providers "
                        "for your requirements."
                    ).classes("text-gray-600")

                with ui.card().classes(
                    "w-72 p-6 shadow-sm"
                ):
                    ui.icon(
                        "calendar_month",
                        size="3rem"
                    ).classes("text-blue-600")

                    ui.label("Easy Booking").classes(
                        "text-xl font-bold mt-3"
                    )

                    ui.label(
                        "Book services through a simple "
                        "and convenient process."
                    ).classes("text-gray-600")

                with ui.card().classes(
                    "w-72 p-6 shadow-sm"
                ):
                    ui.icon(
                        "verified_user",
                        size="3rem"
                    ).classes("text-blue-600")

                    ui.label("Trusted Platform").classes(
                        "text-xl font-bold mt-3"
                    )

                    ui.label(
                        "Connect with service providers "
                        "through one organised platform."
                    ).classes("text-gray-600")

        # Footer
        with ui.column().classes(
            "w-full items-center py-6 bg-slate-900"
        ):
            ui.label(
                "© 2026 Urban Hub. All rights reserved."
            ).classes("text-white text-sm")
