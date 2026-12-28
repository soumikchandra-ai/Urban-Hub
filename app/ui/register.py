
"""Urban Hub registration page."""

from nicegui import ui

from app.schemas.user import CustomerCreate, ServicemanCreate

from app.services.registration import (
    register_in_new_session,
    EmailAlreadyRegistered,
)


def register_registration_page():

    @ui.page("/register")
    def registration_page():

        ui.query("body").style(
            "background-color: #F8FAFC; margin: 0;"
        )

        with ui.column().classes(
            "w-full items-center py-12 px-4"
        ):

            ui.label("URBAN HUB").classes(
                "text-3xl font-bold text-blue-600"
            )

            ui.label("Create Your Account").classes(
                "text-2xl font-bold mt-6"
            )

            with ui.card().classes(
                "w-full max-w-lg p-8 mt-6"
            ):

                role = ui.select(
                    ["Customer", "Serviceman"],
                    value="Customer",
                    label="Register As",
                ).classes("w-full")

                full_name = ui.input(
                    "Full Name"
                ).classes("w-full")

                email = ui.input(
                    "Email Address"
                ).classes("w-full")

                phone = ui.input(
                    "Phone Number"
                ).classes("w-full")

                password = ui.input(
                    "Password",
                    password=True,
                    password_toggle_button=True,
                ).classes("w-full")

                confirm_password = ui.input(
                    "Confirm Password",
                    password=True,
                    password_toggle_button=True,
                ).classes("w-full")

                experience = ui.number(
                    "Experience (Years)",
                    value=0,
                    min=0,
                    precision=0,
                ).classes("w-full")

                service_area = ui.input(
                    "Service Area"
                ).classes("w-full")

                experience.bind_visibility_from(
                    role,
                    "value",
                    backward=lambda value: value == "Serviceman",
                )

                service_area.bind_visibility_from(
                    role,
                    "value",
                    backward=lambda value: value == "Serviceman",
                )

                def submit_registration():

                    if not all([
                        full_name.value,
                        email.value,
                        phone.value,
                        password.value,
                        confirm_password.value,
                    ]):
                        ui.notify(
                            "Please fill all required fields.",
                            type="warning",
                        )
                        return

                    if password.value != confirm_password.value:
                        ui.notify(
                            "Passwords do not match.",
                            type="negative",
                        )
                        return

                    try:

                        if role.value == "Customer":

                            data = CustomerCreate(
                                full_name=full_name.value.strip(),
                                email=email.value.strip(),
                                phone=phone.value.strip(),
                                password=password.value,
                            )

                        else:

                            if not service_area.value:
                                ui.notify(
                                    "Please enter your service area.",
                                    type="warning",
                                )
                                return

                            data = ServicemanCreate(
                                full_name=full_name.value.strip(),
                                email=email.value.strip(),
                                phone=phone.value.strip(),
                                password=password.value,
                                experience_years=int(
                                    experience.value or 0
                                ),
                                service_area=service_area.value.strip(),
                            )

                        register_in_new_session(data)

                        ui.notify(
                            "Registration successful!",
                            type="positive",
                        )

                        ui.navigate.to("/")

                    except EmailAlreadyRegistered:

                        ui.notify(
                            "Email is already registered.",
                            type="negative",
                        )

                    except Exception:
                        ui.notify(
                            "Registration failed. Please check your details.",
                            type="negative",
                        )

                ui.button(
                    "Create Account",
                    on_click=submit_registration,
                ).classes("w-full mt-6").props(
                    "color=primary unelevated"
                )

                ui.separator()

                ui.link("Back to Home", "/")

