import pytest

@pytest.mark.parametrize('query,talla', [
 ({'genero':'hombre','prenda':'poleras','pecho':'90'},'S'),
 ({'genero':'hombre','prenda':'poleras','pecho':'95'},'S'),
 ({'genero':'hombre','prenda':'poleras','pecho':'95.5'},'M'),
 ({'genero':'mujer','prenda':'poleras','pecho':'112'},'XL'),
 ({'genero':'mujer','prenda':'pantalones','cintura':'75','cadera':'99'},'M'),
 ({'genero':'hombre','prenda':'pantalones','cintura':'76','cadera':'90'},'S'),
])
def test_conversion_web(client,query,talla):
 r=client.get('/modulos/grupo_05/',query_string=query)
 assert r.status_code==200
 assert f'<strong>{talla}</strong>' in r.get_data(as_text=True)

@pytest.mark.parametrize('valor',['','abc','-1','0','nan','inf','120'])
def test_medida_invalida(client,valor):
 r=client.get('/modulos/grupo_05/',query_string={'genero':'hombre','prenda':'poleras','pecho':valor})
 assert r.status_code==400
 assert 'role="alert"' in r.get_data(as_text=True)

def test_prenda_y_tallas_incompatibles(client):
 for query in [{'genero':'mujer','prenda':'vestidos'}, {'genero':'hombre','prenda':'pantalones','cintura':'76','cadera':'115'}]:
  assert client.get('/modulos/grupo_05/',query_string=query).status_code==400

def test_formulario_sin_persistencia(client):
 client.get('/modulos/grupo_05/?genero=hombre&prenda=poleras&pecho=90')
 h=client.get('/modulos/grupo_05/').get_data(as_text=True)
 assert '<form' in h and 'Talla aproximada:' not in h
