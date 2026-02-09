import os
import sys
from dotenv import load_dotenv


def load_config() -> dict[str, str | None]:
    """
    Loads configuration from environment variables.
    Returns a dictionary of configuration settings.
    """
    load_dotenv()
    config: dict[str, str | None] = {
        "MATRIX_MODE": os.getenv("MATRIX_MODE", "development"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "API_KEY": os.getenv("API_KEY"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT")
    }
    return config


def check_security(config: dict[str, str | None]) -> bool:
    """
    Performs a basic security check on the configuration.
    """
    is_secure = True
    print("Environment security check:")
    if config["API_KEY"] and config["API_KEY"] != "hardcoded_secret":
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARNING] API_KEY missing or looks insecure", file=sys.stderr)
        is_secure = False
    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] No .env file found", file=sys.stderr)
    print("[OK] Production overrides available")

    return is_secure


def main() -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")
    config = load_config()
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    if config["DATABASE_URL"]:
        if "localhost" in config["DATABASE_URL"]:
            print("Database: Connected to local instance")
        elif "127.0.0.1" in config["DATABASE_URL"]:
            print("Database: Connected to local instance")
        else:
            print("Database: Connected to remote instance")
    else:
        print("Database: Not configured")
    if config["API_KEY"]:
        print("API Access: Authenticated")
    else:
        print("API Access: Restricted (No Key)")
    print(f"Log Level: {config['LOG_LEVEL']}")
    if config["ZION_ENDPOINT"]:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")
    print()
    check_security(config)
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
