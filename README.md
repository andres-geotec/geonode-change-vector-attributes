# Use api geonode

Cambia la etieuta y descirpción de los atributos de un recurso "capa vectorial" en geonode.

## Uso
- Se requiere el llenado de las variables de entorno en un archivo .env
- Se requiere de python 3
- Se requiere que el recurso ya se encuentre en geonode e identificar su pk
- Se requiere un dicionario, para cada recurso, en la carpeta data con el mismo formato que el ejemplo

###  Entorno virtual
Código para preparar entorno virtual
```sh
virtualenv env -p python3.13
source env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Código de uso
```sh
python3 main.py <pk del resurso> <diccionario>
```

### Ejemplo
```sh
python3 main.py 4926 13_AGEBU_SCINCE_R_INEGI_2010.xlsx
```
