from flask import Blueprint, render_template, request
from .logic import convertir_talla
TITLE = 'Grupo 05 · Conversión de tallas'
bp = Blueprint('grupo_05', __name__, template_folder='templates')
@bp.get('/')
def index():
 datos={k:request.args.get(k,'') for k in ('genero','prenda','pecho','cintura','cadera')}
 resultado,error=None,None
 if request.args:
  try: resultado=convertir_talla(**datos)
  except ValueError as exception: error=str(exception)
 return render_template('grupo_05/index.html',datos=datos,resultado=resultado,error=error),(400 if error else 200)
