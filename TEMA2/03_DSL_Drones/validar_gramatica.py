"""
validar_gramatica.py
Validador léxico-sintáctico del DSL de drones (ParseCore, Tema 2).
Aporte: Paola Peña.

Lee los escenarios .dsl y verifica que cumplan la gramática EBNF publicada
en especificacion_dsl.md. No ejecuta la misión: solo valida tokens, bloques
y expresiones. Uso:

    python validar_gramatica.py escenario_a_evasion.dsl escenario_b_entrega.dsl
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass


KEYWORDS = {
    "mision", "fin_mision", "si", "entonces", "sino_si", "sino", "fin_si",
    "mientras", "hacer", "fin_mientras", "y", "o", "no", "verdadero", "falso",
    "armar_motores", "despegar", "aterrizar_seguro", "mover_a",
    "activar_retorno_base", "liberar_carga", "esperar", "registrar",
    "leer_altitud", "leer_bateria", "distancia_obstaculo",
}

ACCIONES = {
    "armar_motores", "despegar", "aterrizar_seguro", "mover_a",
    "activar_retorno_base", "liberar_carga", "esperar", "registrar",
}
SENSORES = {"leer_altitud", "leer_bateria", "distancia_obstaculo"}
COMPARADORES = {"<", ">", "<=", ">=", "==", "!="}
TERMINADORES = {"fin_si", "sino_si", "sino", "fin_mientras", "fin_mision"}

TOKEN_RE = re.compile(
    r"""
    (?P<STRING>"[^"\n]*")
  | (?P<NUMBER>\d+(?:\.\d+)?)
  | (?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)
  | (?P<OP><=|>=|==|!=|[<>+\-*/%(),=])
  | (?P<WS>[ \t\r\n]+)
  | (?P<COMMENT>\#[^\n]*)
    """,
    re.VERBOSE,
)


class ErrorDSL(Exception):
    pass


@dataclass
class Token:
    tipo: str
    valor: str
    linea: int


def tokenizar(fuente: str) -> list[Token]:
    tokens: list[Token] = []
    pos = 0
    linea = 1
    while pos < len(fuente):
        match = TOKEN_RE.match(fuente, pos)
        if not match:
            fragmento = fuente[pos:pos + 20].splitlines()[0]
            raise ErrorDSL(f"Línea {linea}: carácter no reconocido cerca de {fragmento!r}")
        tipo = match.lastgroup or ""
        valor = match.group()
        if tipo == "WS":
            linea += valor.count("\n")
        elif tipo != "COMMENT":
            if tipo == "IDENT" and valor in KEYWORDS:
                tipo = "KW"
            tokens.append(Token(tipo, valor, linea))
        pos = match.end()
    tokens.append(Token("EOF", "<EOF>", linea))
    return tokens


class Parser:
    def __init__(self, tokens: list[Token], archivo: str):
        self.tokens = tokens
        self.pos = 0
        self.archivo = archivo
        self.asignadas: set[str] = set()
        self.usadas: set[str] = set()

    @property
    def actual(self) -> Token:
        return self.tokens[self.pos]

    def avanzar(self) -> Token:
        token = self.actual
        self.pos += 1
        return token

    def comprobar(self, valor: str) -> bool:
        return self.actual.valor == valor

    def aceptar(self, valor: str) -> bool:
        if self.comprobar(valor):
            self.avanzar()
            return True
        return False

    def esperar(self, valor: str) -> Token:
        if not self.comprobar(valor):
            raise ErrorDSL(
                f"{self.archivo}:{self.actual.linea}: se esperaba {valor!r}, "
                f"se encontró {self.actual.valor!r}"
            )
        return self.avanzar()

    def esperar_tipo(self, tipo: str) -> Token:
        if self.actual.tipo != tipo:
            raise ErrorDSL(
                f"{self.archivo}:{self.actual.linea}: se esperaba {tipo}, "
                f"se encontró {self.actual.valor!r}"
            )
        return self.avanzar()

    def parsear(self) -> None:
        self.esperar("mision")
        nombre = self.esperar_tipo("STRING")
        self.bloque({"fin_mision"})
        self.esperar("fin_mision")
        if self.actual.tipo != "EOF":
            raise ErrorDSL(
                f"{self.archivo}:{self.actual.linea}: contenido después de fin_mision"
            )
        desconocidas = self.usadas - self.asignadas - KEYWORDS
        if desconocidas:
            raise ErrorDSL(
                f"{self.archivo}: identificadores usados sin asignar: "
                + ", ".join(sorted(desconocidas))
            )
        print(f"  OK  {self.archivo}: misión {nombre.valor} válida")

    def bloque(self, terminadores: set[str]) -> int:
        sentencias = 0
        while self.actual.tipo != "EOF" and self.actual.valor not in terminadores:
            self.sentencia()
            sentencias += 1
        return sentencias

    def sentencia(self) -> None:
        if self.aceptar("si"):
            self.condicional()
            return
        if self.aceptar("mientras"):
            self.bucle()
            return
        if self.actual.tipo == "IDENT":
            nombre = self.avanzar().valor
            self.esperar("=")
            self.expresion()
            self.asignadas.add(nombre)
            return
        if self.actual.valor in ACCIONES:
            self.comando()
            return
        raise ErrorDSL(
            f"{self.archivo}:{self.actual.linea}: sentencia no reconocida "
            f"({self.actual.valor!r})"
        )

    def condicional(self) -> None:
        self.condicion()
        self.esperar("entonces")
        self.bloque({"sino_si", "sino", "fin_si"})
        while self.aceptar("sino_si"):
            self.condicion()
            self.esperar("entonces")
            self.bloque({"sino_si", "sino", "fin_si"})
        if self.aceptar("sino"):
            self.bloque({"fin_si"})
        self.esperar("fin_si")

    def bucle(self) -> None:
        self.condicion()
        self.esperar("hacer")
        self.bloque({"fin_mientras"})
        self.esperar("fin_mientras")

    def comando(self) -> None:
        self.avanzar()
        self.esperar("(")
        if not self.comprobar(")"):
            self.expresion()
            while self.aceptar(","):
                self.expresion()
        self.esperar(")")

    def condicion(self) -> None:
        self.disyuncion()

    def disyuncion(self) -> None:
        self.conjuncion()
        while self.aceptar("o"):
            self.conjuncion()

    def conjuncion(self) -> None:
        self.negacion()
        while self.aceptar("y"):
            self.negacion()

    def negacion(self) -> None:
        if self.aceptar("no"):
            self.negacion()
        else:
            self.comparacion()

    def comparacion(self) -> None:
        if self.actual.valor in {"verdadero", "falso"}:
            self.avanzar()
            return
        self.expresion()
        if self.actual.valor not in COMPARADORES:
            raise ErrorDSL(
                f"{self.archivo}:{self.actual.linea}: falta comparador en la condición"
            )
        self.avanzar()
        self.expresion()

    def expresion(self) -> None:
        self.termino()
        while self.actual.valor in {"+", "-"}:
            self.avanzar()
            self.termino()

    def termino(self) -> None:
        self.factor()
        while self.actual.valor in {"*", "/", "%"}:
            self.avanzar()
            self.factor()

    def factor(self) -> None:
        if self.aceptar("-"):
            self.primario()
        else:
            self.primario()

    def primario(self) -> None:
        if self.actual.tipo in {"NUMBER", "STRING"}:
            self.avanzar()
            return
        if self.actual.valor in {"verdadero", "falso"}:
            self.avanzar()
            return
        if self.actual.valor in SENSORES:
            self.avanzar()
            self.esperar("(")
            self.esperar(")")
            return
        if self.aceptar("("):
            self.expresion()
            self.esperar(")")
            return
        if self.actual.tipo == "IDENT":
            self.usadas.add(self.avanzar().valor)
            return
        raise ErrorDSL(
            f"{self.archivo}:{self.actual.linea}: expresión no válida "
            f"({self.actual.valor!r})"
        )


def validar(archivo: str) -> None:
    with open(archivo, "r", encoding="utf-8") as f:
        fuente = f.read()
    tokens = tokenizar(fuente)
    Parser(tokens, archivo).parsear()


def main(argv: list[str]) -> int:
    if not argv:
        print("Uso: python validar_gramatica.py <archivo1.dsl> [archivo2.dsl ...]")
        return 2
    try:
        for archivo in argv:
            print(f"Validando {archivo} ...")
            validar(archivo)
    except (OSError, ErrorDSL) as exc:
        print(f"ERROR: {exc}")
        return 1
    print("Todos los escenarios son sintácticamente válidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
