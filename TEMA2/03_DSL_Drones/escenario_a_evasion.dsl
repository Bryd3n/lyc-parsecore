# ============================================================
# Escenario Operativo A - Evasión de Obstáculos
# DSL de Drones | Equipo ParseCore | Aporte: Paola Peña
# Asignatura: Lenguajes y Compiladores - UNEG 2026-II
# ============================================================
# Objetivo:
#   - Validar la gramática con un segundo programa completo.
#   - Evitar obstáculos detectados a menos de 3.5 m.
#   - Regresar y aterrizar si la batería cae por debajo del 18 %.
#   - Garantizar que los motores NO queden armados al finalizar.
# ============================================================

mision "Evasion_Obstaculos_Escenario_A"

    # --- Parámetros de vuelo y seguridad ---
    altitud_crucero = 25.0
    altitud_segura = 35.0
    bateria_minima_despegue = 40.0
    bateria_critica = 18.0
    distancia_obstaculo_critica = 3.5
    distancia_evasion = 8.0
    paso_avance = 5.0
    limite_pasos = 40

    registrar("Inicio Escenario A: evasión de obstáculos")

    # --- Chequeo pre-vuelo ---
    bateria_inicial = leer_bateria()
    altitud_inicial = leer_altitud()
    obstaculo_inicial = distancia_obstaculo()

    condiciones_ok = falso

    si bateria_inicial >= bateria_minima_despegue entonces
        si altitud_inicial <= 1.0 entonces
            si obstaculo_inicial > distancia_obstaculo_critica entonces
                condiciones_ok = verdadero
                registrar("Pre-vuelo OK: batería, altura y entorno seguros")
            sino
                registrar("Pre-vuelo FALLIDO: obstáculo a menos de 3.5 m")
            fin_si
        sino
            registrar("Pre-vuelo FALLIDO: el dron no está en tierra")
        fin_si
    sino
        registrar("Pre-vuelo FALLIDO: batería insuficiente")
    fin_si

    # --- Vuelo nominal con evasión ---
    si condiciones_ok == verdadero entonces
        armar_motores()
        despegar(altitud_crucero)
        registrar("Despegue completado, iniciando patrulla")

        pasos = 0
        mision_finalizada = falso
        evasion_activa = falso

        mientras pasos < limite_pasos y mision_finalizada == falso hacer
            pasos = pasos + 1
            distancia = distancia_obstaculo()

            si leer_bateria() < bateria_critica entonces
                registrar("ALERTA: batería crítica (< 18 %). Retorno a base.")
                activar_retorno_base()
                mision_finalizada = verdadero

            sino_si distancia < distancia_obstaculo_critica entonces
                evasion_activa = verdadero
                registrar("Obstáculo a menos de 3.5 m: maniobra de evasión")
                mover_a(0.0, 0.0, altitud_segura)
                esperar(500)

                si distancia_obstaculo() < distancia_obstaculo_critica entonces
                    registrar("Obstáculo persiste: retroceso lateral")
                    mover_a(-distancia_evasion, 0.0, altitud_segura)
                fin_si

            sino
                registrar("Ruta despejada: avance seguro")
                mover_a(0.0, paso_avance * pasos, altitud_crucero)
            fin_si
        fin_mientras

        si mision_finalizada == falso entonces
            registrar("Límite de pasos alcanzado: retorno preventivo")
            activar_retorno_base()
        fin_si

        aterrizar_seguro()
        registrar("Aterrizaje seguro completado. Motores desarmados.")

        si evasion_activa == verdadero entonces
            registrar("Misión finalizada con evasión de obstáculos")
        sino
            registrar("Misión finalizada sin necesidad de evasión")
        fin_si

    sino
        # --- Plan alternativo seguro (sin despegue) ---
        registrar("PLAN ALTERNATIVO: no se arman motores")
        registrar("Se notifica al operador para inspección/recarga")

        si leer_altitud() > 1.0 entonces
            aterrizar_seguro()
            registrar("Aterrizaje defensivo ejecutado")
        sino
            registrar("Dron en tierra. Motores permanecen desarmados.")
        fin_si
    fin_si

    registrar("Fin Escenario A: sistema en estado seguro")

fin_mision
