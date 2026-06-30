import requests
import pytest

BASE_URL = "https://reqres.in/api"

def test_check_server_is_alive():
    """Проверка доступности API (статус 200)"""
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200

def test_create_new_employee():
    """Проверка метода POST: создание пользователя"""
    payload = {"name": "Ilya", "job": "QA Engineer"}
    response = requests.post(f"{BASE_URL}/users", json=payload)
    
    assert response.status_code == 201
    assert response.json()["name"] == "Ilya"

def test_user_not_found():
    """Проверка негативного сценария: несуществующий пользователь"""
    response = requests.get(f"{BASE_URL}/users/999")
    assert response.status_code == 404