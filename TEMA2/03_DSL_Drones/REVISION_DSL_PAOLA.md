# Revisión del DSL de drones — Paola Peña

## Alcance
Validar que la **tabla de tokens**, las **palabras clave** y la **gramática EBNF** de `especificacion_dsl.md` sean consistentes con los dos escenarios completos:

- `escenario_a_evasion.dsl` (evasión de obstáculos < 3.5 m y batería crítica < 18 %).
- `escenario_b_entrega.dsl` (entrega con plan alternativo seguro).

## Hallazgos y correcciones aplicadas

| # | Hallazgo | Corrección |
|---|---|---|
| 1 | `verdadero`/`falso` no eran derivables como expresión, pero los escenarios usan `condiciones_ok = falso` y `... == falso`. | Se agregó `booleano = "verdadero" \| "falso"` y se incluyó en `primario` y `comparacion`. |
| 2 | No había regla para el menos unario (`-8.0`, `-distancia_evasion`). | Se agregó `factor = [ "-" ] primario`. |
| 3 | `y`, `o`, `no` se usaban en el Escenario B pero no estaban en la tabla de tokens. | Se agregaron a palabras clave y se creó `OPERADOR_LOGICO`. |
| 4 | Faltaba un Escenario A completo para validar la gramática contra ambos programas. | Se creó `escenario_a_evasion.dsl` como referencia de validación. |
| 5 | Podía confundirse la indentación del DSL con la de Python. | Se documentó que en el DSL la indentación es convencional; los bloques se cierran con `fin_si`, `fin_mientras`, `fin_mision`. |
| 6 | Existía un borrador `escenario_A.aero` escrito en un dialecto alterno (llaves `{ }`, `const`, `var`, comentarios `//`) que no se derivaba de la EBNF AERO-PC y podía confundir al lector. | Se retiró el archivo. El **Escenario A canónico** es `escenario_a_evasion.dsl`, que usa la gramática AERO-PC y pasa el validador. |

## Evidencia de validación
Se implementó `validar_gramatica.py` (lexer + parser recursivo descendente) que aplica la EBNF y verifica:

- Tokens válidos y palabras clave.
- Bloques `mision/fin_mision`, `si/fin_si`, `mientras/fin_mientras`.
- Cadenas `sino_si`/`sino` dentro de un `si`.
- Expresiones, comparadores y operadores lógicos.
- Identificadores usados que hayan sido asignados antes.

Comando y salida real:

```text
$ python validar_gramatica.py escenario_a_evasion.dsl escenario_b_entrega.dsl
Validando escenario_a_evasion.dsl ...
  OK  escenario_a_evasion.dsl: misión "Evasion_Obstaculos_Escenario_A" válida
Validando escenario_b_entrega.dsl ...
  OK  escenario_b_entrega.dsl: misión "Entrega_Paquete_Escenario_B" válida
Todos los escenarios son sintácticamente válidos.
```

## Matriz de cobertura de palabras clave obligatorias

| Palabra clave / estructura | Escenario A | Escenario B |
|---|:---:|:---:|
| `armar_motores` | ✓ | ✓ |
| `despegar(altitud_m)` | ✓ | ✓ |
| `aterrizar_seguro` | ✓ | ✓ |
| `mover_a(x, y, z)` | ✓ | ✓ |
| `leer_altitud()` | ✓ | ✓ |
| `leer_bateria()` | ✓ | ✓ |
| `distancia_obstaculo()` | ✓ | ✓ |
| `activar_retorno_base()` | ✓ | ✓ |
| `liberar_carga()` | — | ✓ |
| `si/entonces/sino_si/sino/fin_si` | ✓ (`sino_si`) | ✓ (`sino`) |
| `mientras/hacer/fin_mientras` | ✓ | ✓ |

`liberar_carga()` solo aparece en B porque A es una misión de evasión, no de entrega; la palabra clave sí está definida en la especificación y validada por el lexer.

## Conclusión
La tabla de tokens, las palabras clave y la EBNF quedaron alineadas con ambos escenarios. El validador es la prueba ejecutable de esa consistencia y puede integrarse al repositorio como prueba de regresión si en el futuro se agregan más misiones.

## APA
La revisión de citas/referencias está en `TEMA2/01_Informe/CHECKLIST_APA7_PAOLA.md`, ya **aplicada sobre el informe final** (10 referencias, todas citadas). El documento integrado se encuentra en `TEMA2/01_Informe/INFORME_TEMA2_PARSECORE.md` con sus exportaciones `.docx` y `.pdf`.
