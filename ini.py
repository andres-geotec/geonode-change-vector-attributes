import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os

load_dotenv('.env')  # Carga el archivo .env en las variables de entorno

valor = os.getenv("USERNAME")

# Crear sesión con manejo automático de cookies
session = requests.Session()

# 1. Obtener CSRF del login form
login_url = f"{os.getenv("IDE")}/account/login/"
login_page = session.get(login_url)
soup = BeautifulSoup(login_page.text, "html.parser")
csrf_token = soup.find("input", {"name": "csrfmiddlewaretoken"})["value"]

print(csrf_token)

# 2. Login con Referer
login_headers = {
  "Referer": login_url
}
login_data = {
  "login": os.getenv("USERNAME"),
  "password": os.getenv("PASSWORD"),
  "csrfmiddlewaretoken": csrf_token
}
login_response = session.post(login_url, data=login_data, headers=login_headers)
print("Login status:", login_response.status_code)

# 3. PATCH con CSRF en el encabezado
patch_url = f"{os.getenv("IDE")}/api/v2/datasets/4926/"
patch_data = {
  "title": "PIT13 Manzanas Hidalgo Resumen del Sistema  de Consulta  de Información Censal 2010",
}
patch_headers = {
  "Referer": patch_url,
  "Content-Type": "application/json",
  "X-CSRFToken": session.cookies.get('csrftoken')  # Obtener CSRF de la cookie
}

patch_response = session.patch(patch_url, json=patch_data, headers=patch_headers)

print("PATCH status:", patch_response.status_code)
# print("Respuesta:", patch_response.json())
