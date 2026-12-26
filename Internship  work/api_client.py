import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"


class APIError(Exception):
    """Custom exception: the API request failed."""


class UserNotFoundError(APIError):
    """Custom exception: no user has this ID."""

def get_user(user_id):
   
    if not 1 <= user_id <= 10000:
        raise ValueError("User ID must be from 1 to 10000.")

    try:
        response = requests.get(f"{BASE_URL}/{user_id}", timeout=10)
        if response.status_code == 404:
            raise UserNotFoundError(f"No user found with ID {user_id}.")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        raise APIError("The server took too long to reply.")
    except requests.exceptions.ConnectionError:
        raise APIError("Could not connect. Check your internet.")
    except requests.exceptions.RequestException as error:
        raise APIError(f"Request failed: {error}")
