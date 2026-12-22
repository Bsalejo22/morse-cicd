import pytest

from morse import a_morse, a_texto, main


def test_caso_correcto():
    assert a_morse("SOS") == "... --- ..."
    assert a_texto("... --- ...") == "SOS"


def test_ida_y_vuelta():
    assert a_texto(a_morse("hola mundo 2026")) == "HOLA MUNDO 2026"


def test_caso_limite():
    assert a_morse("E") == "-"


@pytest.mark.parametrize("entrada", ["", "   ", "¡hola!", None])
def test_texto_invalido(entrada):
    with pytest.raises(ValueError):
        a_morse(entrada)


@pytest.mark.parametrize("entrada", ["", "abc", "........", "... / / ..."])
def test_morse_invalido(entrada):
    with pytest.raises(ValueError):
        a_texto(entrada)


def test_consola_entrada_invalida(capsys):
    assert main(["codificar", "@"]) == 2
    assert "no admitido" in capsys.readouterr().err
