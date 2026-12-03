def test_grupo_05_page(client):
    assert client.get("/modulos/grupo_05/").status_code == 200


def test_poleras_mujer(monkeypatch, capsys):
    from modules.grupo_05.logic import conversion_ropa

    entradas = iter(["mujer", "poleras", "85"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    conversion_ropa()

    resultado = capsys.readouterr()
    assert "S" in resultado.out


def test_pantalones_mujer(monkeypatch, capsys):
    from modules.grupo_05.logic import conversion_ropa

    entradas = iter(["mujer", "pantalones", "75", "99"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    conversion_ropa()

    resultado = capsys.readouterr()
    assert "M" in resultado.out


def test_poleras_hombre(monkeypatch, capsys):
    from modules.grupo_05.logic import conversion_ropa

    entradas = iter(["hombre", "poleras", "100"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    conversion_ropa()

    resultado = capsys.readouterr()
    assert "M" in resultado.out


def test_pantalones_hombre(monkeypatch, capsys):
    from modules.grupo_05.logic import conversion_ropa

    entradas = iter(["hombre", "pantalones", "85", "99"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    conversion_ropa()

    resultado = capsys.readouterr()
    assert "M" in resultado.out

