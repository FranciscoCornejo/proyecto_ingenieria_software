from flask import Blueprint, render_template, request
from .logic import calcular_cotizacion
TITLE='Grupo 09 · Cotización con descuento'
bp=Blueprint('grupo_09',__name__,template_folder='templates')
@bp.get('/')
def index():
 cantidad=request.args.get('cantidad','');precio=request.args.get('precio_unitario','')
 resultado,error=None,None
 if request.args:
  try:
   try: unidades=int(cantidad)
   except ValueError: raise ValueError('La cantidad debe ser un entero mayor a 0.') from None
   try: valor=float(precio)
   except ValueError: raise ValueError('El precio unitario debe ser un número mayor o igual a 0.') from None
   resultado=calcular_cotizacion(unidades,valor)
  except (ValueError,OverflowError) as exception:
   error=str(exception) if isinstance(exception,ValueError) else 'Los valores ingresados son demasiado grandes.'
 return render_template('grupo_09/index.html',cantidad=cantidad,precio=precio,resultado=resultado,error=error),(400 if error else 200)
