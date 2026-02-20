"""Post-generation hook for cookiecutter template."""

import json
import subprocess
import sys
from pathlib import Path


def select_license() -> None:
    """Rename selected LICENSE file and delete others."""
    license_type = "{{ cookiecutter.open_source_license }}"
    license_files = {
        "MIT": "LICENSE_MIT",
        "Apache-2.0": "LICENSE_APACHE",
        "GPL-3.0": "LICENSE_GPL",
    }

    if license_type == "Not open source":
        # Delete all license files
        for license_file in license_files.values():
            if Path(license_file).exists():
                Path(license_file).unlink()
        print("No license file created (not open source)")
    else:
        # Rename selected license to LICENSE
        selected_file = license_files.get(license_type)
        if selected_file and Path(selected_file).exists():
            Path(selected_file).rename("LICENSE")
            print(f"Created LICENSE file ({license_type})")

        # Delete unused license files
        for lt, lf in license_files.items():
            if lt != license_type and Path(lf).exists():
                Path(lf).unlink()


def fix_license_field() -> None:
    """Patch 'Not open source' to 'UNLICENSED' in package.json."""
    package_json = Path("package.json")
    if not package_json.exists():
        return

    data = json.loads(package_json.read_text())
    if data.get("license") == "Not open source":
        data["license"] = "UNLICENSED"
        package_json.write_text(json.dumps(data, indent="\t") + "\n")
        print("Updated package.json license field to UNLICENSED")


def run_bun_install() -> None:
    """Run bun install to initialize the project, with graceful failure."""
    try:
        print("Running bun install to install dependencies...")
        result = subprocess.run(
            ["bun", "install"],
            capture_output=True,
            text=True,
            check=False,
        )

        if result.returncode == 0:
            print("Dependencies installed successfully!")
        else:
            print(
                "Warning: bun install failed. You may need to run it manually.",
                file=sys.stderr,
            )
            print(f"Error: {result.stderr}", file=sys.stderr)

    except FileNotFoundError:
        print(
            "Warning: bun not found. Please install bun and run 'bun install' manually.",
            file=sys.stderr,
        )
    except Exception as e:
        print(
            f"Warning: Failed to run bun install: {e}. "
            "Please run 'bun install' manually.",
            file=sys.stderr,
        )


if __name__ == "__main__":
    select_license()
    fix_license_field()
    run_bun_install()

    print("\n" + "=" * 60)
    print("Project generated successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("  1. cd {{ cookiecutter.project_name }}")
    print("  2. git init")
    print("  3. git add .")
    print('  4. git commit -m "Initial commit"')
    print("  5. Start coding!")
