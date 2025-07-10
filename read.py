from pandas import read_excel
from os.path import join as join_path

def read(file):
  # Ruta al Excel
  EXCEL_PATH = join_path(".", "data", file)

  # Leer Excel
  df = read_excel(
    EXCEL_PATH,
    header=1,                # Nombres de columnas en la fila 2 (índice 1)
    usecols=['Mnemónico del campo', 'Descripción', 'Alias'],  # Solo estas columnas
    index_col='Mnemónico del campo'   # Usar "Mnemónico" como índice
  )

  # Convertir el índice (que ahora es Mnemónico) a minúsculas
  df.index = df.index.str.lower()

  # for index, row in df.iterrows():
  #   print(f"{index}: {row['Descripción']} - {row['Alias']}")

  return df.to_dict(orient='index')

# read("13_AGEBU_SCINCE_R_INEGI_2010.xlsx")
