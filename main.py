from bs4 import BeautifulSoup
from dotenv import load_dotenv
from os import getenv as env
from login import login
import sys


load_dotenv('.env')

# attr_id = 152908
# edit_url = f"{base_url}/es-es/admin/layers/attribute/{attr_id}/change/"

# 1. Iniciar sesión
session = login()
print(session)

# 2. Consultar conjunto de datos
dataset = sys.argv[1]
attributes_url = f"{env("IDE")}/api/v2/datasets/{dataset}/attribute_set/"
print(attributes_url)

resp = session.get(attributes_url)
attributes = resp.json()["attributes"]

for attr in attributes:
  attr_pk = attr["pk"]
  print(f"{attr_pk}: {attr["attribute"]}")

# # Obtener CSRF desde el formulario de edición del atributo
# edit_page = session.get(edit_url)
# soup = BeautifulSoup(edit_page.text, "html.parser")
# csrf_token = soup.find("input", {"name": "csrfmiddlewaretoken"})["value"]

# # Enviar POST con datos modificados
# data = {
#   "csrfmiddlewaretoken": csrf_token,
#   "dataset": "4926",
#   "attribute": "pohcj60ym",
#   "description": "des",
#   "attribute_label": "eti",
#   "attribute_type": "xsd:double",
#   # "visible": true,
#   "visible": "on",
#   "display_order": "109",
#   "featureinfo_type": "type_property",
#   "count": "1",
#   "min": "NA",
#   "max": "NA",
#   "average": "NA",
#   "median": "NA",
#   "stddev": "NA",
#   "sum": "NA",
#   "unique_values": "NA",
#   # "last_stats_updated": "2025-07-07T20:20:09Z"
#   "last_stats_updated_0": "07/07/2025",
#   "last_stats_updated_1": "20:20:09",
#   "initial-last_stats_updated_0": "07/07/2025",
#   "initial-last_stats_updated_1": "20:20:09",
#   "_continue": "Guardar+y+continuar+editando"
# }

# headers = {
#   "Referer": edit_url
# }

# post = session.post(edit_url, data=data, headers=headers)
# print(f"Atributo {attr_id}: {post.status_code}")
# print("Respuesta:", post.url)
