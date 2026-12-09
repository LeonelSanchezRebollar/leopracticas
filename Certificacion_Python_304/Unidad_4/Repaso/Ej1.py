"""EVITANDO UNA EXCEPCION ---Leonel Sanchez Rebollar---"""


def convertir(texto):
  try:
    return int(texto)
  except ValueError:
    return None


print(convertir("ocho"))
print(convertir("8"))
