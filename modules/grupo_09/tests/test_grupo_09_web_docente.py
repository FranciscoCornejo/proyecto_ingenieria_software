import pytest

@pytest.mark.parametrize('cantidad,precio,total',[(20,1000,'18000.00'),(9,100,'900.00'),(10,500,'4500.00'),(49,100,'4410.00'),(50,100,'4250.00'),(99,100,'8415.00'),(100,100,'8000.00'),(1,0,'0.00')])
def test_cotizacion_web(client,cantidad,precio,total):
 r=client.get('/modulos/grupo_09/',query_string={'cantidad':cantidad,'precio_unitario':precio})
 assert r.status_code==200
 assert f'<dt>Total a pagar</dt><dd>{total}</dd>' in r.get_data(as_text=True)

@pytest.mark.parametrize('cantidad,precio', [('0','100'),('-1','100'),('1.5','100'),('abc','100'),('','100'),('1',''),('1','abc'),('1','-1'),('1','nan'),('1','inf'),('999999999999999999999999999999','1e308')])
def test_datos_invalidos(client,cantidad,precio):
 r=client.get('/modulos/grupo_09/',query_string={'cantidad':cantidad,'precio_unitario':precio})
 assert r.status_code==400
 assert 'role="alert"' in r.get_data(as_text=True)

def test_formulario_sin_persistencia(client):
 client.get('/modulos/grupo_09/?cantidad=20&precio_unitario=1000')
 h=client.get('/modulos/grupo_09/').get_data(as_text=True)
 assert '<form' in h and '<dt>Total a pagar</dt>' not in h
