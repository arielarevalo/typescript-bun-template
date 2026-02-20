"""Pre-generation hook for cookiecutter template."""

import re
import sys


def validate_project_name(project_name: str) -> None:
    """Validate that project name follows the required pattern.

    Args:
        project_name: The project name to validate

    Raises:
        ValueError: If project name doesn't match the required pattern
    """
    pattern = r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$"
    if not re.match(pattern, project_name):
        raise ValueError(
            f"Invalid project name: '{project_name}'\n"
            "Project name must:\n"
            "  - Start with a lowercase letter\n"
            "  - Contain only lowercase letters, numbers, and hyphens\n"
            "  - Not start or end with a hyphen\n"
            "  - Not contain consecutive hyphens\n"
            f"Pattern: {pattern}"
        )


if __name__ == "__main__":
    project_name = "{{ cookiecutter.project_name }}"

    try:
        validate_project_name(project_name)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
