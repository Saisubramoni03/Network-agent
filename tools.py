
import requests
import os

BASE_URL = os.getenv(
    "API_BASE_URL",
    f"http://127.0.0.1:{os.getenv('PORT', '8000')}"
)

# Tool 1: Get one tower's status
def get_tower_status(tower_id):
    try:
        response = requests.get(
            f"{BASE_URL}/towers/{tower_id}",
            timeout=5
        )

        if response.status_code == 404:
            return None

        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        return {"error": str(error)}


# Tool 2: Get all towers
def get_all_towers():
    try:
        response = requests.get(
            f"{BASE_URL}/towers",
            timeout=5
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        return {"error": str(error)}


# Tool 3: Find weak towers
def find_weak_towers():
    try:
        response = requests.get(
            f"{BASE_URL}/towers/weak",
            timeout=5
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        return {"error": str(error)}


# Tool 4: Find down towers
def find_down_towers():
    try:
        response = requests.get(
            f"{BASE_URL}/towers/down",
            timeout=5
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        return {"error": str(error)}


# Tool 5: Get network health summary
def get_network_health():
    try:
        response = requests.get(
            f"{BASE_URL}/network/health",
            timeout=5
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        return {"error": str(error)}
