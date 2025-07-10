from dotenv import load_dotenv
from login import login, getCsrfToken
from sys import argv
from os import getenv as env
from read import read
from utils import acomodarEdicion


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

#   en_diccionario = diccionario.get(attr_col)
#   if en_diccionario is not None:
#     print(f"Cambiando: {en_diccionario}")
#     # attr_id = 152908
#     edit_url = f"{env("IDE")}/es-es/admin/layers/attribute/{attr_pk}/change/"
#   else:
#     no_encontrados.append(attr_col)

# print(no_encontrados)

# attr = resp.json()["attributes"][0]
attr = next((item for item in resp.json()["attributes"] if item.get('pk') == 152120), None)
print(attr)
print()
attr_pk = attr["pk"]
attr_col = attr["attribute"]
edit_url = f"{env("IDE")}/es-es/admin/layers/attribute/{attr_pk}/change/"
# print(edit_url)

# Obtener CSRF desde el formulario de edición del atributo
csrf_token = getCsrfToken(session.get(edit_url))
print(csrf_token)

# Enviar POST con datos modificados
data = acomodarEdicion(csrf_token, dataset_id, attr, diccionario.get(attr_col))
print(data)
headers = { "Referer": edit_url }

post = session.post(edit_url, data=data, headers=headers)
print(f"Atributo {attr_pk}: {post.status_code}")
print("Respuesta:", post.url)
