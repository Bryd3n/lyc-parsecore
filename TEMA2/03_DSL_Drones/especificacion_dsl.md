# Especificación léxico-sintáctica del DSL de Drones (Aporte Luis Rojas / ParseCore)

## 1. Propósito
DSL imperativo de dominio específico para describir misiones de vuelo y control de drones de forma segura y legible. El diseño prioriza: claridad operativa, validación previa al vuelo y manejo explícito de contingencias.

## 2. Alfabeto
- **Letras:** `A-Z`, `a-z`, `_` (para identificadores).
- **Dígitos:** `0-9` (enteros y reales con punto decimal).
- **Símbolos:** `(` `)` `,` `:` `<` `>` `<=` `>=` `==` `!=` `+` `-` `*` `/` `%`.
- **Espacios:** espacio, tabulación, salto de línea (separadores).
- **Comentarios:** línea iniciada con `#`.

## 3. Tokens
| Tipo | Ejemplos | Descripción |
|---|---|---|
| `PALABRA_CLAVE` | `si`, `mientras`, `mision`, `fin_mision` | Estructura del lenguaje |
| `IDENTIFICADOR` | `destino_x`, `altitud_objetivo` | Nombres definidos por el usuario |
| `NUMERO_ENTERO` | `10`, `18` | Literales enteros |
| `NUMERO_REAL` | `3.5`, `18.0`, `12.5` | Literales reales |
| `CADENA` | `"Entrega completada"` | Mensajes |
| `OPERADOR` | `<`, `>=`, `==`, `+` | Comparación y aritmética |
| `DELIMITADOR` | `(` `)` `,` | Agrupación y parámetros |

## 4. Palabras clave (reservadas)
**Estructura:** `mision`, `fin_mision`, `si`, `entonces`, `sino_si`, `sino`, `fin_si`, `mientras`, `hacer`, `fin_mientras`, `y`, `o`, `no`, `verdadero`, `falso`  
**Acciones (comandos):** `armar_motores`, `despegar`, `aterrizar_seguro`, `mover_a`, `activar_retorno_base`, `liberar_carga`, `esperar`, `registrar`  
**Sensores (funciones):** `leer_altitud`, `leer_bateria`, `distancia_obstaculo`

## 5. Reglas sintácticas (EBNF simplificada)
```ebnf
programa        = "mision" cadena bloque "fin_mision" ;
bloque          = { sentencia } ;
sentencia       = asignacion | comando | condicional | bucle ;

asignacion      = identificador "=" expresion ;
comando         = accion "(" [ argumentos ] ")" ;
accion          = "armar_motores" | "despegar" | "aterrizar_seguro"
                | "mover_a" | "activar_retorno_base" | "liberar_carga"
                | "esperar" | "registrar" ;
argumentos      = expresion { "," expresion } ;

condicional     = "si" condicion "entonces" bloque
                  { "sino_si" condicion "entonces" bloque }
                  [ "sino" bloque ]
                  "fin_si" ;

bucle           = "mientras" condicion "hacer" bloque "fin_mientras" ;

condicion       = disyuncion ;
disyuncion      = conjuncion { "o" conjuncion } ;
conjuncion      = negacion { "y" negacion } ;
negacion        = [ "no" ] comparacion ;
comparacion     = expresion comparador expresion
                | "verdadero" | "falso" ;
comparador      = "<" | ">" | "<=" | ">=" | "==" | "!=" ;

expresion       = termino { ("+" | "-") termino } ;
termino         = factor { ("*" | "/" | "%") factor } ;
factor          = numero | identificador | sensor | cadena | "(" expresion ")" ;
sensor          = ("leer_altitud" | "leer_bateria" | "distancia_obstaculo") "(" ")" ;

numero          = entero | real ;
identificador   = letra { letra | digito | "_" } ;
```

## 6. Semántica operativa (resumen)
- `armar_motores()`: habilita motores; debe ejecutarse antes de `despegar`.
- `despegar(altitud_m)`: asciende a la altitud indicada (metros).
- `mover_a(x, y, z)`: traslada el dron a coordenadas objetivo.
- `leer_bateria()` / `leer_altitud()` / `distancia_obstaculo()`: lecturas de sensores en tiempo real.
- `aterrizar_seguro()`: aterrizaje controlado; deja el dron en estado no armado al finalizar.
- `activar_retorno_base()`: navegación automática al punto de origen.
- `liberar_carga()`: acciona el mecanismo de entrega.
- `esperar(ms)`: pausa no bloqueante de control por milisegundos.
- `y`, `o`, `no`: conjunción, disyunción y negación lógica (evaluación de cortocircuito).

## 7. Principios de seguridad del DSL
1. **Chequeo de pre-vuelo** antes de armar (batería mínima, sensores válidos).
2. **Contingencias explícitas**: si falla una condición crítica, se aborta/retorna y se aterriza.
3. **Estado final seguro**: todo plan (nominal o alternativo) termina con `aterrizar_seguro()` y motores desarmados.
4. **Legibilidad**: nombres en español cercanos al dominio operativo.
