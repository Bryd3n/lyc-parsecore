"""
EduLang Transpiler - Reto Evaluado (Tema 1: Lenguajes y Compiladores)
Equipo: ParseCore (Brayan Carreño, Eliseo Meneses, Luis Rojas, Paola Peña)
Docente: Ing. Félix Márquez, Msc.
UNEG - Semestre VII

Propósito Altruista:
Proporcionar un compilador / transpilador de sintaxis amigable en español orientado a la
enseñanza de algoritmos en escuelas de bajos recursos o comunidades hispanohablantes,
eliminando la barrera del idioma inglés y abstrayendo las fases formales de un compilador
(Léxico, Sintáctico con AST, Chequeo Semántico y Generación de Código Python).
"""

import re
import sys
from typing import List, Any, Dict, Optional

# ==========================================
# 1. FASE DE ANÁLISIS LÉXICO (TOKENIZADOR)
# ==========================================

TOKEN_SPECIFICATION = [
    ('COMENTARIO',   r'//.*'),
    ('NUMERO',       r'\d+(\.\d+)?'),
    ('CADENA',       r'"[^"\n]*"'),
    ('IGUALDAD',     r'=='),
    ('MENORIGUAL',   r'<='),
    ('MAYORIGUAL',   r'>='),
    ('DIFERENTE',    r'!='),
    ('ASIGNAR',      r'='),
    ('MENOR',        r'<'),
    ('MAYOR',        r'>'),
    ('SUMA',         r'\+'),
    ('RESTA',        r'-'),
    ('MULT',         r'\*'),
    ('DIV',          r'/'),
    ('LPAREN',       r'\('),
    ('RPAREN',       r'\)'),
    ('DOS_PUNTOS',   r':'),
    ('IDENTIFICADOR',r'[a-zA-Z_][a-zA-Z0-9_]*'),
    ('NUEVALINEA',   r'\n'),
    ('ESPACIO',      r'[ \t]+'),
    ('DESCONOCIDO',  r'.'),
]

PALABRAS_RESERVADAS = {
    'definir', 'como', 'entero', 'decimal', 'texto',
    'si', 'entonces', 'sino', 'fin_si',
    'mientras', 'hacer', 'fin_mientras',
    'mostrar', 'leer', 'repetir', 'veces'
}

class Token:
    def __init__(self, tipo: str, valor: str, linea: int, columna: int):
        self.tipo = tipo
        self.valor = valor
        self.linea = linea
        self.columna = columna

    def __repr__(self):
        return f"Token({self.tipo}, '{self.valor}', L{self.linea}:C{self.columna})"

def lexer(codigo_fuente: str) -> List[Token]:
    tokens = []
    regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_SPECIFICATION)
    linea = 1
    inicio_linea = 0

    for match in re.finditer(regex, codigo_fuente):
        tipo = match.lastgroup
        valor = match.group()
        columna = match.start() - inicio_linea + 1

        if tipo == 'NUEVALINEA':
            linea += 1
            inicio_linea = match.end()
            continue
        elif tipo in ('ESPACIO', 'COMENTARIO'):
            continue
        elif tipo == 'IDENTIFICADOR' and valor.lower() in PALABRAS_RESERVADAS:
            tipo = valor.upper()
        elif tipo == 'DESCONOCIDO':
            raise SyntaxError(f"Error Léxico: Carácter inesperado '{valor}' en Línea {linea}, Columna {columna}")

        tokens.append(Token(tipo, valor, linea, columna))

    tokens.append(Token('EOF', '', linea, len(codigo_fuente) - inicio_linea + 1))
    return tokens

# ==========================================
# 2. NODOS DEL ÁRBOL DE SINTAXIS ABSTRACTA (AST)
# ==========================================

class ASTNode:
    pass

class ProgramaNode(ASTNode):
    def __init__(self, sentencias: List[ASTNode]):
        self.sentencias = sentencias

class DeclaracionNode(ASTNode):
    def __init__(self, nombre: str, tipo_dato: str, linea: int):
        self.nombre = nombre
        self.tipo_dato = tipo_dato
        self.linea = linea

class AsignacionNode(ASTNode):
    def __init__(self, nombre: str, expresion: ASTNode, linea: int):
        self.nombre = nombre
        self.expresion = expresion
        self.linea = linea

class MostrarNode(ASTNode):
    def __init__(self, argumentos: List[ASTNode], linea: int):
        self.argumentos = argumentos
        self.linea = linea

class SiNode(ASTNode):
    def __init__(self, condicion: ASTNode, cuerpo_si: List[ASTNode], cuerpo_sino: List[ASTNode], linea: int):
        self.condicion = condicion
        self.cuerpo_si = cuerpo_si
        self.cuerpo_sino = cuerpo_sino
        self.linea = linea

class MientrasNode(ASTNode):
    def __init__(self, condicion: ASTNode, cuerpo: List[ASTNode], linea: int):
        self.condicion = condicion
        self.cuerpo = cuerpo
        self.linea = linea

class OperacionBinariaNode(ASTNode):
    def __init__(self, izquierda: ASTNode, operador: str, derecha: ASTNode):
        self.izquierda = izquierda
        self.operador = operador
        self.derecha = derecha

class LiteralNode(ASTNode):
    def __init__(self, valor: Any, tipo_dato: str):
        self.valor = valor
        self.tipo_dato = tipo_dato

class VariableNode(ASTNode):
    def __init__(self, nombre: str, linea: int):
        self.nombre = nombre
        self.linea = linea

# ==========================================
# 3. FASE DE ANÁLISIS SINTÁCTICO (PARSER)
# ==========================================

class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def actual(self) -> Token:
        return self.tokens[self.pos]

    def coincidir(self, tipo: str) -> Token:
        tok = self.actual()
        if tok.tipo == tipo:
            self.pos += 1
            return tok
        raise SyntaxError(f"Error Sintáctico en L{tok.linea}:C{tok.columna}: Se esperaba '{tipo}', pero se encontró '{tok.valor}' ({tok.tipo})")

    def parse(self) -> ProgramaNode:
        sentencias = []
        while self.actual().tipo != 'EOF':
            sentencia = self.parse_sentencia()
            if sentencia:
                sentencias.append(sentencia)
        return ProgramaNode(sentencias)

    def parse_sentencia(self) -> ASTNode:
        tok = self.actual()

        if tok.tipo == 'DEFINIR':
            self.coincidir('DEFINIR')
            id_tok = self.coincidir('IDENTIFICADOR')
            self.coincidir('COMO')
            tipo_tok = self.actual()
            if tipo_tok.tipo in ('ENTERO', 'DECIMAL', 'TEXTO'):
                self.pos += 1
                return DeclaracionNode(id_tok.valor, tipo_tok.valor.lower(), id_tok.linea)
            raise SyntaxError(f"Tipo de dato desconocido '{tipo_tok.valor}' en L{tipo_tok.linea}")

        elif tok.tipo == 'MOSTRAR':
            self.coincidir('MOSTRAR')
            self.coincidir('LPAREN')
            args = [self.parse_expresion()]
            self.coincidir('RPAREN')
            return MostrarNode(args, tok.linea)

        elif tok.tipo == 'SI':
            self.coincidir('SI')
            condicion = self.parse_expresion()
            self.coincidir('ENTONCES')
            cuerpo_si = []
            cuerpo_sino = []
            while self.actual().tipo not in ('SINO', 'FIN_SI', 'EOF'):
                cuerpo_si.append(self.parse_sentencia())
            if self.actual().tipo == 'SINO':
                self.coincidir('SINO')
                while self.actual().tipo not in ('FIN_SI', 'EOF'):
                    cuerpo_sino.append(self.parse_sentencia())
            self.coincidir('FIN_SI')
            return SiNode(condicion, cuerpo_si, cuerpo_sino, tok.linea)

        elif tok.tipo == 'MIENTRAS':
            self.coincidir('MIENTRAS')
            condicion = self.parse_expresion()
            self.coincidir('HACER')
            cuerpo = []
            while self.actual().tipo not in ('FIN_MIENTRAS', 'EOF'):
                cuerpo.append(self.parse_sentencia())
            self.coincidir('FIN_MIENTRAS')
            return MientrasNode(condicion, cuerpo, tok.linea)

        elif tok.tipo == 'IDENTIFICADOR':
            id_tok = self.coincidir('IDENTIFICADOR')
            self.coincidir('ASIGNAR')
            expr = self.parse_expresion()
            return AsignacionNode(id_tok.valor, expr, id_tok.linea)

        else:
            raise SyntaxError(f"Instrucción no reconocida '{tok.valor}' en L{tok.linea}:C{tok.columna}")

    def parse_expresion(self) -> ASTNode:
        return self.parse_comparacion()

    def parse_comparacion(self) -> ASTNode:
        nodo = self.parse_aritmetica()
        while self.actual().tipo in ('IGUALDAD', 'MENORIGUAL', 'MAYORIGUAL', 'DIFERENTE', 'MENOR', 'MAYOR'):
            op = self.actual().valor
            self.pos += 1
            derecha = self.parse_aritmetica()
            nodo = OperacionBinariaNode(nodo, op, derecha)
        return nodo

    def parse_aritmetica(self) -> ASTNode:
        nodo = self.parse_termino()
        while self.actual().tipo in ('SUMA', 'RESTA'):
            op = self.actual().valor
            self.pos += 1
            derecha = self.parse_termino()
            nodo = OperacionBinariaNode(nodo, op, derecha)
        return nodo

    def parse_termino(self) -> ASTNode:
        nodo = self.parse_factor()
        while self.actual().tipo in ('MULT', 'DIV'):
            op = self.actual().valor
            self.pos += 1
            derecha = self.parse_factor()
            nodo = OperacionBinariaNode(nodo, op, derecha)
        return nodo

    def parse_factor(self) -> ASTNode:
        tok = self.actual()
        if tok.tipo == 'NUMERO':
            self.pos += 1
            val = float(tok.valor) if '.' in tok.valor else int(tok.valor)
            return LiteralNode(val, 'decimal' if '.' in tok.valor else 'entero')
        elif tok.tipo == 'CADENA':
            self.pos += 1
            return LiteralNode(tok.valor[1:-1], 'texto')
        elif tok.tipo == 'IDENTIFICADOR':
            self.pos += 1
            return VariableNode(tok.valor, tok.linea)
        elif tok.tipo == 'LPAREN':
            self.coincidir('LPAREN')
            expr = self.parse_expresion()
            self.coincidir('RPAREN')
            return expr
        raise SyntaxError(f"Factor inválido en expresión: '{tok.valor}' en L{tok.linea}")

# ==========================================
# 4. FASE DE ANÁLISIS SEMÁNTICO Y TIPOS
# ==========================================

class AnalizadorSemantico:
    def __init__(self):
        self.tabla_simbolos: Dict[str, str] = {}

    def analizar(self, nodo: ASTNode):
        metodo = getattr(self, f"visitar_{type(nodo).__name__}", None)
        if not metodo:
            raise NotImplementedError(f"No hay regla semántica para {type(nodo).__name__}")
        return metodo(nodo)

    def visitar_ProgramaNode(self, nodo: ProgramaNode):
        for s in nodo.sentencias:
            self.analizar(s)

    def visitar_DeclaracionNode(self, nodo: DeclaracionNode):
        if nodo.nombre in self.tabla_simbolos:
            raise ValueError(f"Error Semántico en L{nodo.linea}: Variable '{nodo.nombre}' ya declarada.")
        self.tabla_simbolos[nodo.nombre] = nodo.tipo_dato

    def visitar_AsignacionNode(self, nodo: AsignacionNode):
        if nodo.nombre not in self.tabla_simbolos:
            raise ValueError(f"Error Semántico en L{nodo.linea}: Variable '{nodo.nombre}' no ha sido declarada previamente.")
        tipo_expr = self.analizar(nodo.expresion)
        tipo_var = self.tabla_simbolos[nodo.nombre]
        if tipo_var != tipo_expr:
            # Compatibilidad simple int -> float
            if not (tipo_var == 'decimal' and tipo_expr == 'entero'):
                raise TypeError(f"Error Semántico en L{nodo.linea}: Tipos incompatibles. '{nodo.nombre}' es {tipo_var}, pero se asigna {tipo_expr}.")

    def visitar_MostrarNode(self, nodo: MostrarNode):
        for arg in nodo.argumentos:
            self.analizar(arg)

    def visitar_SiNode(self, nodo: SiNode):
        self.analizar(nodo.condicion)
        for s in nodo.cuerpo_si:
            self.analizar(s)
        for s in nodo.cuerpo_sino:
            self.analizar(s)

    def visitar_MientrasNode(self, nodo: MientrasNode):
        self.analizar(nodo.condicion)
        for s in nodo.cuerpo:
            self.analizar(s)

    def visitar_OperacionBinariaNode(self, nodo: OperacionBinariaNode) -> str:
        t_izq = self.analizar(nodo.izquierda)
        t_der = self.analizar(nodo.derecha)
        if nodo.operador in ('==', '!=', '<', '<=', '>', '>='):
            return 'booleano'
        if t_izq == 'texto' or t_der == 'texto':
            if nodo.operador == '+':
                return 'texto'
            raise TypeError(f"Operador aritmético '{nodo.operador}' inválido para cadenas.")
        if t_izq == 'decimal' or t_der == 'decimal':
            return 'decimal'
        return 'entero'

    def visitar_LiteralNode(self, nodo: LiteralNode) -> str:
        return nodo.tipo_dato

    def visitar_VariableNode(self, nodo: VariableNode) -> str:
        if nodo.nombre not in self.tabla_simbolos:
            raise ValueError(f"Error Semántico en L{nodo.linea}: Uso de variable no declarada '{nodo.nombre}'.")
        return self.tabla_simbolos[nodo.nombre]

# ==========================================
# 5. GENERACIÓN DE CÓDIGO OBJETIVO (PYTHON)
# ==========================================

class GeneradorCodigoPython:
    def __init__(self):
        self.indentacion = 0

    def ind(self) -> str:
        return "    " * self.indentacion

    def generar(self, nodo: ASTNode) -> str:
        metodo = getattr(self, f"gen_{type(nodo).__name__}", None)
        if not metodo:
            raise NotImplementedError(f"No hay generador para {type(nodo).__name__}")
        return metodo(nodo)

    def gen_ProgramaNode(self, nodo: ProgramaNode) -> str:
        lineas = [
            "# Código generado automáticamente por EduLang Transpiler",
            "# Proyecto Altruista - Lenguajes y Compiladores (ParseCore)",
            ""
        ]
        for s in nodo.sentencias:
            res = self.generar(s)
            if res:
                lineas.append(res)
        return "\n".join(lineas)

    def gen_DeclaracionNode(self, nodo: DeclaracionNode) -> str:
        valor_defecto = "0" if nodo.tipo_dato == 'entero' else ("0.0" if nodo.tipo_dato == 'decimal' else '""')
        return f"{self.ind()}{nodo.nombre} = {valor_defecto}  # Tipo: {nodo.tipo_dato}"

    def gen_AsignacionNode(self, nodo: AsignacionNode) -> str:
        return f"{self.ind()}{nodo.nombre} = {self.generar(nodo.expresion)}"

    def gen_MostrarNode(self, nodo: MostrarNode) -> str:
        args = ", ".join(self.generar(a) for a in nodo.argumentos)
        return f"{self.ind()}print({args})"

    def gen_SiNode(self, nodo: SiNode) -> str:
        res = f"{self.ind()}if {self.generar(nodo.condicion)}:\n"
        self.indentacion += 1
        if not nodo.cuerpo_si:
            res += f"{self.ind()}pass\n"
        else:
            res += "\n".join(self.generar(s) for s in nodo.cuerpo_si) + "\n"
        self.indentacion -= 1

        if nodo.cuerpo_sino:
            res += f"{self.ind()}else:\n"
            self.indentacion += 1
            res += "\n".join(self.generar(s) for s in nodo.cuerpo_sino) + "\n"
            self.indentacion -= 1
        return res.rstrip()

    def gen_MientrasNode(self, nodo: MientrasNode) -> str:
        res = f"{self.ind()}while {self.generar(nodo.condicion)}:\n"
        self.indentacion += 1
        if not nodo.cuerpo:
            res += f"{self.ind()}pass\n"
        else:
            res += "\n".join(self.generar(s) for s in nodo.cuerpo) + "\n"
        self.indentacion -= 1
        return res.rstrip()

    def gen_OperacionBinariaNode(self, nodo: OperacionBinariaNode) -> str:
        izq = self.generar(nodo.izquierda)
        der = self.generar(nodo.derecha)
        return f"({izq} {nodo.operador} {der})"

    def gen_LiteralNode(self, nodo: LiteralNode) -> str:
        if nodo.tipo_dato == 'texto':
            return f'"{nodo.valor}"'
        return str(nodo.valor)

    def gen_VariableNode(self, nodo: VariableNode) -> str:
        return nodo.nombre

# ==========================================
# DEMOSTRACIÓN Y EJECUCIÓN DEL TRANSPILADOR
# ==========================================

def compilar_edulang(codigo: str, ejecutar: bool = True):
    print("="*60)
    print(" [1] CÓDIGO FUENTE EDULANG (ENTRADA DIDÁCTICA)")
    print("="*60)
    print(codigo.strip())

    print("\n" + "="*60)
    print(" [2] FASE 1: TOKENS GENERADOS (LEXER)")
    print("="*60)
    tokens = lexer(codigo)
    for t in tokens[:12]:
        print(f"  {t}")
    if len(tokens) > 12:
        print(f"  ... ({len(tokens) - 12} tokens más)")

    print("\n" + "="*60)
    print(" [3] FASE 2 Y 3: PARSING (AST) Y ANÁLISIS SEMÁNTICO")
    print("="*60)
    parser = Parser(tokens)
    ast = parser.parse()
    analizador = AnalizadorSemantico()
    analizador.analizar(ast)
    print(f"  -> Validación semántica exitosa.")
    print(f"  -> Tabla de símbolos: {analizador.tabla_simbolos}")

    print("\n" + "="*60)
    print(" [4] FASE 4 Y 5: GENERACIÓN DE CÓDIGO PYTHON (BACKEND)")
    print("="*60)
    generador = GeneradorCodigoPython()
    codigo_python = generador.generar(ast)
    print(codigo_python)

    if ejecutar:
        print("\n" + "="*60)
        print(" [5] EJECUCIÓN DIRECTA DEL CÓDIGO COMPILADO")
        print("="*60)
        exec_scope = {}
        exec(codigo_python, exec_scope)
        print("="*60)
    return codigo_python

if __name__ == '__main__':
    programa_prueba = """
    // Programa en EduLang para calcular factorial y validar paridad
    definir contador como entero
    definir total como entero
    definir mensaje como texto

    contador = 1
    total = 1

    mientras contador <= 5 hacer
        total = total * contador
        contador = contador + 1
    fin_mientras

    mostrar("El factorial calculado de 5 es:")
    mostrar(total)

    si total > 100 entonces
        mensaje = "Resultado supera la centena"
        mostrar(mensaje)
    sino
        mensaje = "Resultado menor o igual a 100"
        mostrar(mensaje)
    fin_si
    """
    compilar_edulang(programa_prueba)
