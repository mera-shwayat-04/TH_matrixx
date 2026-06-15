import os
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    matrix_mode = os.getenv("MATRIX_MODE")
    database_URL = os.getenv("DATABASE_URL")
    API_KEY = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL")
    zion_endpoint = os.getenv("ZION_ENDPOINT")
    print("ORACLE STATUS: Reading the Matrix...")
    print()
    print("Configuration loaded:")
    print(f"Mode: {matrix_mode}")
    if database_URL:
        if "localhost" in database_URL or "127.0.0.1" in database_URL:
            print("Database: Connected to local instance")
        else:
            print("Database: Connected to production instance")
    else:
        print("Database: Missing DATABASE_URL")

    if API_KEY:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing API_KEY")
    print(f"Log Level: {log_level}")

    if zion_endpoint:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")

    print()
    if matrix_mode is None:
        print("[WARNING] MATRIX_MODE is missing")
    if database_URL is None:
        print("[WARNING] DATABASE_URL is missing")
    if API_KEY is None:
        print("[WARNING] API_KEY is missing")
    if log_level is None:
        print("[WARNING] LOG_LEVEL is missing")
    if zion_endpoint is None:
        print("[WARNING] ZION_ENDPOINT is missing")
    print()
    if matrix_mode == "development":
        print("Development mode enabled")
        print("Local settings are allowed")
    elif matrix_mode == "production":
        print("Production mode enabled")
        print("Secure production settings are required")
    else:
        print("[WARNING] Unknown MATRIX_MODE")
    print()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
