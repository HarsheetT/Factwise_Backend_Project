from api.utils.constants import (
    MAX_NAME_LENGTH,
    MAX_DESCRIPTION_LENGTH
)


def validate_name(name):
    if not name:
        raise ValueError("Name cannot be empty.")

    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(
            f"Name cannot exceed {MAX_NAME_LENGTH} characters."
        )


def validate_display_name(display_name):
    if not display_name:
        raise ValueError("Display name cannot be empty.")

    if len(display_name) > MAX_NAME_LENGTH:
        raise ValueError(
            f"Display name cannot exceed {MAX_NAME_LENGTH} characters."
        )


def validate_description(description):
    if description is None:
        return

    if len(description) > MAX_DESCRIPTION_LENGTH:
        raise ValueError(
            f"Description cannot exceed {MAX_DESCRIPTION_LENGTH} characters."
        )