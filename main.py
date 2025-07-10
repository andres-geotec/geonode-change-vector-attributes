from login import login, getCsrfToken
from sys import argv
from read import read
from utils import urlAttributes, urlEdit, acomodarEdicion


# 1. Iniciar sesión
session = login()
# print(session)

# 2. Consultar conjunto de datos en la IDE
dataset_id = argv[1]
resp = session.get(urlAttributes(dataset_id))

# 3. Leer diccionario de datos en local
diccionario_file = argv[2]
diccionario = read(diccionario_file)

no_encontrados = []
contador = 0
attributes = resp.json()["attributes"]
for attr in attributes:
  attr_pk = attr["pk"]
  attr_col = attr["attribute"]
  contador+=1
  print(f"{contador} de {len(attributes)}: {attr_pk} - {attr_col}")

  en_diccionario = diccionario.get(attr_col)
  if en_diccionario is not None:
    # Obtener CSRF desde el formulario de edición del atributo
    print("Encontrado en el diccionario. Obteniendo permiso de edición...")
    edit_url = urlEdit(attr_pk)
    csrf_token = getCsrfToken(session.get(edit_url))
    # print(csrf_token)

    # Enviar POST con datos modificados
    data = acomodarEdicion(csrf_token, dataset_id, attr, diccionario.get(attr_col))
    # print(data)
    print("E D I T A N D O...")
    post = session.post(edit_url, data=data, headers={ "Referer": edit_url })
    print(f"Atributo {attr_pk}, respuesta: ({post.status_code}) - {post.url}\n\n")
  else:
    no_encontrados.append(attr_col)

print(f"Atributos no entontredos: {', '.join(no_encontrados)}")
