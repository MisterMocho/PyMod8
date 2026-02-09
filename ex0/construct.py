"""
This script detects the current Python environment and guides the user
on how to set up a virtual environment (The Construct) if they are
currently in the global system.
"""

import sys
import os
import site


def get_venv_name() -> str:
    """
    Retrieves the name of the virtual environment.
    Tries to get it from the VIRTUAL_ENV environment variable,
    otherwise infers it from the directory path.
    """
    try:
        venv_path = os.environ.get('VIRTUAL_ENV')
        if venv_path:
            return os.path.basename(venv_path)
        return os.path.basename(sys.prefix)
    except Exception:
        return "Unknown"


def get_site_packages() -> str:
    """
    Retrieves the path to the site-packages directory.
    """
    try:
        packages = site.getsitepackages()
        if packages:
            return packages[0]
        return "Unknown"
    except AttributeError:
        for path in sys.path:
            if path.endswith("site-packages"):
                return path
        return "Unknown"


def main() -> None:
    """
    Main function to detect environment and print the status.
    """
    try:
        in_venv: bool = sys.prefix != sys.base_prefix
        if in_venv:
            venv_name = get_venv_name()
            site_pkg = get_site_packages()
            print(
                "\nMATRIX STATUS: Welcome to the construct\n"
                f"\nCurrent Python: {sys.executable}\n"
                f"Current Environment: {venv_name}\n"
                f"Environment Path: {sys.prefix}\n"
                "\nSUCCESS: You're in an isolated environment!\n"
                "Safe to install packages without affecting\n"
                "the global system.\n"
                "\nPackage installation path:\n"
                f"{site_pkg}"
            )
        else:
            print(
                "\nMATRIX STATUS: You're still plugged in\n"
                f"\nCurrent Python: {sys.executable}\n"
                "Virtual Environment: None detected\n"
                "\nWARNING: You're in the global environment!\n"
                "The machines can see everything you install.\n"
                "\nTo enter the construct, run:\n"
                "python -m venv matrix_env\n"
                "source matrix_env/bin/activate # On Unix\n"
                "matrix_env\n"
                "Scripts\n"
                "activate   # On Windows\n"
                "\nThen run this program again."
            )
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
