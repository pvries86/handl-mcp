import os

from dotenv import load_dotenv

# Load values from .env if the file exists.
load_dotenv()


def get_api_base_url() -> str:
    """Read the Handl API base URL from the environment."""
    base_url = os.getenv("HANDL_API_BASE_URL")
    if not base_url:
        raise RuntimeError("Missing HANDL_API_BASE_URL")
    return base_url


def get_api_token() -> str:
    """Read the Handl API token from the environment."""
    token = os.getenv("HANDL_API_TOKEN")
    if not token:
        raise RuntimeError("Missing HANDL_API_TOKEN")
    return token
