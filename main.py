import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from os import getenv as env

load_dotenv('.env')

# Crear sesión con cookies automáticas
session = requests.Session()

# URLS
base_url = env("IDE")
login_url = f"{base_url}/account/login/"
attr_id = 152908
edit_url = f"{base_url}/es-es/admin/layers/attribute/{attr_id}/change/"

# Obtener CSRF token desde el login
login_page = session.get(login_url)
soup = BeautifulSoup(login_page.text, "html.parser")
csrf_token = soup.find("input", {"name": "csrfmiddlewaretoken"})["value"]

# Login
payload = {
  "csrfmiddlewaretoken": csrf_token,
  "login": env("USERNAME"),
  "password": env("PASSWORD"),
  "next": "/"
}
headers = {
  "Referer": login_url
}

resp = session.post(login_url, data=payload, headers=headers)
print("Login status:", resp.status_code)

# Obtener CSRF desde el formulario de edición del atributo
edit_page = session.get(edit_url)
soup = BeautifulSoup(edit_page.text, "html.parser")
csrf_token = soup.find("input", {"name": "csrfmiddlewaretoken"})["value"]

# Enviar POST con datos modificados
data = {
  "csrfmiddlewaretoken": csrf_token,
  "dataset": "4926",
  "attribute": "pohcj60ym",
  "description": "des",
  "attribute_label": "eti",
  "attribute_type": "xsd:double",
  # "visible": true,
  "visible": "on",
  "display_order": "109",
  "featureinfo_type": "type_property",
  "count": "1",
  "min": "NA",
  "max": "NA",
  "average": "NA",
  "median": "NA",
  "stddev": "NA",
  "sum": "NA",
  "unique_values": "NA",
  # "last_stats_updated": "2025-07-07T20:20:09Z"
  "last_stats_updated_0": "07/07/2025",
  "last_stats_updated_1": "20:20:09",
  "initial-last_stats_updated_0": "07/07/2025",
  "initial-last_stats_updated_1": "20:20:09",
  "_continue": "Guardar+y+continuar+editando"
}

headers = {
  "Referer": edit_url
}

post = session.post(edit_url, data=data, headers=headers)
print(f"Atributo {attr_id}: {post.status_code}")
print("Respuesta:", post.url)
