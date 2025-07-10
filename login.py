from dotenv import load_dotenv
from bs4 import BeautifulSoup
import requests
from utils import urlLogin
from os import getenv as env

load_dotenv('.env')

def getCsrfToken(page):
  # page = session.get(url)
  soup = BeautifulSoup(page.text, "html.parser")
  return soup.find("input", {"name": "csrfmiddlewaretoken"})["value"]

def login():
  """
  Inicia sesión en GeoNode y devuelve una sesión autenticada.
  """

  # Crear sesión con cookies automáticas
  session = requests.Session()
  login_url = urlLogin()

  # Obtener CSRF token desde el login
  csrf_token = getCsrfToken(session.get(login_url))

  # Login
  payload = {
    "csrfmiddlewaretoken": csrf_token,
    "login": env("USERNAME"),
    "password": env("PASSWORD"),
    "next": "/"
  }

  resp = session.post(login_url, data=payload, headers={ "Referer": login_url })
  # print("Login status:", resp.status_code)

  # Verificación básica
  if resp.status_code == 200 and "logout" in resp.text.lower():
    print("✅ Login exitoso.")
  elif resp.status_code == 302:
    print("✅ Redirigido después del login (posiblemente exitoso).")
  else:
    print(f"⚠️ Fallo al iniciar sesión. Status: {resp.status_code}")
    raise Exception("No se pudo iniciar sesión en GeoNode.")

  return session
