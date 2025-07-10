from dotenv import load_dotenv
from os import getenv as env
from datetime import datetime

load_dotenv('.env')
ide = env("IDE")
credentials = {
  "login": env("USERNAME"),
  "password": env("PASSWORD"),
}

def urlLogin():
  return f'{ide}/account/login/'

def urlAttributes(dataset_id):
  return f'{ide}/api/v2/datasets/{dataset_id}/attribute_set/'

def urlEdit(attr_pk):
  return f'{ide}/es-es/admin/layers/attribute/{attr_pk}/change/'

def acomodarEdicion(csrf_token, dataset_id, attr, diccionario):
  dt = datetime.strptime(attr["last_stats_updated"][0:10], "%Y-%m-%d")

  return {
    "csrfmiddlewaretoken": csrf_token,
    "dataset": dataset_id,
    "attribute": attr["attribute"],
    "description": diccionario["Descripción"],
    "attribute_label": diccionario["Alias"],
    "attribute_type": attr["attribute_type"],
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
    "last_stats_updated_0": dt.strftime("%d/%m/%Y"),
    "last_stats_updated_1": attr["last_stats_updated"][11:19],
    "initial-last_stats_updated_0": dt.strftime("%d/%m/%Y"),
    "initial-last_stats_updated_1": attr["last_stats_updated"][11:19],
    "_continue": "Guardar+y+continuar+editando"
  }
