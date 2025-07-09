from dotenv import load_dotenv
from login import login
from sys import argv
from os import getenv as env
from read import read


load_dotenv('.env')

# 1. Iniciar sesión
session = login()
# print(session)

# 2. Consultar conjunto de datos en la IDE
dataset_id = argv[1]
attributes_url = f"{env("IDE")}/api/v2/datasets/{dataset_id}/attribute_set/"
resp = session.get(attributes_url)

# 3. Leer diccionario de datos en local
diccionario_file = argv[2]
diccionario = read(diccionario_file)

print(diccionario)

no_encontrados = []
for attr in resp.json()["attributes"]:
  attr_pk = attr["pk"]
  attr_col = attr["attribute"]
  print(f"{attr_pk} - {attr_col}")

  valor = diccionario.get(attr_col)
  if valor is not None:
    print(valor)
    # attr_id = 152908
    edit_url = f"{env("IDE")}/es-es/admin/layers/attribute/{attr_pk}/change/"
    print(edit_url)
  else:
    no_encontrados.append(attr_col)

print(no_encontrados)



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
