from math import isfinite

TABLAS = {
 ('mujer','poleras'): ((81,(88,94,101,112)),),
 ('hombre','poleras'): ((88,(95,103,111,119)),),
 ('mujer','pantalones'): ((66,(70,78,85,97)),(89,(96,101,108,119))),
 ('hombre','pantalones'): ((76,(81,87,93,102)),(90,(95,101,107,115))),
}
def convertir_talla(genero, prenda, pecho='', cintura='', cadera=''):
 clave=(str(genero).strip().lower(),str(prenda).strip().lower())
 if clave not in TABLAS: raise ValueError('Género o tipo de prenda no válido.')
 valores=(pecho,) if clave[1]=='poleras' else (cintura,cadera)
 indices=[]
 for valor,(minimo,limites) in zip(valores,TABLAS[clave]):
  try: numero=float(valor)
  except (ValueError,TypeError): raise ValueError('Ingresa medidas numéricas en centímetros.') from None
  if not isfinite(numero) or numero<=0: raise ValueError('Las medidas deben ser números finitos mayores a cero.')
  if not minimo<=numero<=limites[-1]: raise ValueError('Talla fuera de rango para las medidas ingresadas.')
  indices.append(next(i for i,limite in enumerate(limites) if numero<=limite))
 if len(set(indices))!=1: raise ValueError('Cintura y cadera corresponden a tallas distintas; no hay una talla única en esta tabla.')
 return ('S','M','L','XL')[indices[0]]

def conversion_ropa():
 # Adaptador conservado para las pruebas de terminal originales.
 genero=input('Género: ');prenda=input('Prenda: ')
 try:
  if prenda.strip().lower()=='poleras': talla=convertir_talla(genero,prenda,pecho=input('Pecho: '))
  elif prenda.strip().lower()=='pantalones': talla=convertir_talla(genero,prenda,cintura=input('Cintura: '),cadera=input('Cadera: '))
  else: raise ValueError('Género o tipo de prenda no válido.')
  print(f'Su talla aproximada es: {talla}')
 except ValueError as error: print(error)
