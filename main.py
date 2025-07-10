from dotenv import load_dotenv
from login import login, getCsrfToken
from sys import argv
from os import getenv as env
from read import read
from datetime import datetime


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


# no_encontrados = []
# for attr in resp.json()["attributes"]:
#   attr_pk = attr["pk"]
#   attr_col = attr["attribute"]
#   print(f"{attr_pk} - {attr_col}")

#   valor = diccionario.get(attr_col)
#   if valor is not None:
#     print(valor)
#     # attr_id = 152908
#     edit_url = f"{env("IDE")}/es-es/admin/layers/attribute/{attr_pk}/change/"
#     print(edit_url)
#   else:
#     no_encontrados.append(attr_col)

# print(no_encontrados)

attr = resp.json()["attributes"][0]
attr_pk = attr["pk"]
attr_col = attr["attribute"]
edit_url = f"{env("IDE")}/es-es/admin/layers/attribute/{attr_pk}/change/"
# print(edit_url)

# Obtener CSRF desde el formulario de edición del atributo
csrf_token = getCsrfToken(session.get(edit_url))
print(csrf_token)
print(attr)
print()

# Enviar POST con datos modificados
dt = datetime.strptime(attr["last_stats_updated"], "%Y-%m-%dT%H:%M:%S.%fZ")
data = {
  "csrfmiddlewaretoken": csrf_token,
  "dataset": dataset_id,
  "attribute": attr_col,
  "description": diccionario.get(attr_col)["Descripción"],
  "attribute_label": diccionario.get(attr_col)["Alias"],
  "attribute_type": attr["attribute_type"],
  # "visible": true,
  "visible": "on" if attr["visible"] else "off",
  "display_order": attr["display_order"],
  "featureinfo_type": attr["featureinfo_type"],
  "count": attr["count"],
  "min": attr["min"],
  "max": attr["max"],
  "average": attr["average"],
  "median": attr["median"],
  "stddev": attr["stddev"],
  "sum": attr["sum"],
  "unique_values": attr["unique_values"],
  # "last_stats_updated": "2025-07-07T20:20:09Z"
  "last_stats_updated_0": dt.strftime("%d-%m-%Y"),
  "last_stats_updated_1": dt.strftime("%H:%M:%S"),
  "initial-last_stats_updated_0": dt.strftime("%d-%m-%Y"),
  "initial-last_stats_updated_1": dt.strftime("%H:%M:%S"),
  "_continue": "Guardar+y+continuar+editando"
}
print(data)
headers = { "Referer": edit_url }

post = session.post(edit_url, data=data, headers=headers)
print(f"Atributo {attr_pk}: {post.status_code}")
print("Respuesta:", post.url)
