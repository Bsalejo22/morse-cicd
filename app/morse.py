"""Traductor entre texto y código Morse."""
import sys

CODIGOS = dict(zip(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
    (".- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- "
     ".-. ... - ..- ...- .-- -..- -.-- --.. "
     "----- .---- ..--- ...-- ....- ..... -.... --... ---.. ----.").split(),
))
LETRAS = {codigo: letra for letra, codigo in CODIGOS.items()}


def a_morse(texto):
    """Letras separadas por un espacio y palabras por ' / '."""
    if not isinstance(texto, str) or not texto.strip():
        raise ValueError("Escribe un texto no vacío")
    palabras = texto.upper().split()
    for caracter in "".join(palabras):
        if caracter not in CODIGOS:
            raise ValueError(f"Carácter no admitido: {caracter}")
    return " / ".join(" ".join(CODIGOS[c] for c in p) for p in palabras)


def a_texto(morse):
    if not isinstance(morse, str) or not morse.strip():
        raise ValueError("Escribe un código no vacío")
    palabras = []
    for palabra in morse.split("/"):
        simbolos = palabra.split()
        if not simbolos or any(s not in LETRAS for s in simbolos):
            raise ValueError("Código Morse inválido")
        palabras.append("".join(LETRAS[s] for s in simbolos))
    return " ".join(palabras)


def main(argumentos=None):
    argumentos = sys.argv[1:] if argumentos is None else argumentos
    funciones = {"codificar": a_morse, "decodificar": a_texto}
    if len(argumentos) != 2 or argumentos[0] not in funciones:
        print('Uso: codificar|decodificar "mensaje"', file=sys.stderr)
        return 2
    try:
        print(funciones[argumentos[0]](argumentos[1]))
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    return 0
