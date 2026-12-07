# ============================================================
# Escenario Operativo B - Misión de Entrega con Plan Alternativo
# DSL de Drones | Equipo ParseCore | Aporte: Luis Rojas
# Asignatura: Lenguajes y Compiladores - UNEG 2026-II
# ============================================================
# Objetivo:
#   - Verificar condiciones iniciales de seguridad.
#   - Ejecutar misión de entrega en (destino_x, destino_y, altitud_objetivo).
#   - Aplicar plan de contingencia si batería/sensores no son seguros.
#   - Garantizar que los motores NO queden armados al finalizar.
# ============================================================

mision "Entrega_Paquete_Escenario_B"

    # --- Parámetros de misión ---
    destino_x = 120.0
    destino_y = 85.0
    altitud_objetivo = 30.0
    altitud_crucero = 20.0
    bateria_minima_despegue = 40.0
    bateria_critica = 18.0
    distancia_segura_suelo = 1.0

    # --- Lectura inicial de sensores (chequeo pre-vuelo) ---
    bateria_inicial = leer_bateria()
    altitud_inicial = leer_altitud()
    obstaculo_inicial = distancia_obstaculo()

    registrar("Inicio Escenario B: verificación de condiciones iniciales")
    registrar(bateria_inicial)
    registrar(altitud_inicial)

    condiciones_ok = falso

    si bateria_inicial >= bateria_minima_despegue entonces
        si altitud_inicial <= distancia_segura_suelo entonces
            si obstaculo_inicial > 2.0 entonces
                condiciones_ok = verdadero
                registrar("Pre-vuelo OK: batería, altitud y entorno seguros")
            sino
                registrar("Pre-vuelo FALLIDO: obstáculo cercano detectado")
            fin_si
        sino
            registrar("Pre-vuelo FALLIDO: el dron no está en tierra firme")
        fin_si
    sino
        registrar("Pre-vuelo FALLIDO: batería insuficiente para la misión")
    fin_si

    # --- Ejecución de misión nominal ---
    si condiciones_ok == verdadero entonces
        armar_motores()
        despegar(altitud_crucero)
        registrar("Despegue completado, rumbo al punto de entrega")

        entrega_completada = falso
        mision_abortada = falso

        # Monitoreo en ruta: solo continúa si hay batería no crítica y no se abortó
        mientras leer_bateria() >= bateria_critica y entrega_completada == falso hacer
            mover_a(destino_x, destino_y, altitud_objetivo)

            # Verificación de llegada al punto objetivo
            si leer_altitud() >= altitud_objetivo - 1.0 entonces
                registrar("Punto de entrega alcanzado")
                liberar_carga()
                registrar("Carga liberada correctamente")
                esperar(1000)
                entrega_completada = verdadero
            fin_si
        fin_mientras

        # Decisión post-bucle: retorno normal o contingencia por batería crítica
        si entrega_completada == verdadero entonces
            activar_retorno_base()
            registrar("Retorno a base activado tras entrega exitosa")
        sino
            mision_abortada = verdadero
            registrar("ALERTA: batería crítica durante la misión. Abortando entrega.")
            activar_retorno_base()
            registrar("Retorno a base de emergencia activado")
        fin_si

        # En todos los casos nominales/contingencia: aterrizaje seguro y desarme
        aterrizar_seguro()
        registrar("Aterrizaje seguro completado. Motores desarmados.")

        si mision_abortada == verdadero entonces
            registrar("Misión finalizada en modo CONTINGENCIA (sin entrega).")
        sino
            registrar("Misión finalizada en modo NOMINAL (entrega exitosa).")
        fin_si

    sino
        # --- Plan alternativo seguro (sin despegue) ---
        registrar("PLAN ALTERNATIVO: misión abortada antes del despegue")
        registrar("No se arman motores. Se notifica al operador para recarga/inspección.")

        # Garantía explícita de estado seguro: asegurar motores desarmados
        # (no se llamó a armar_motores; se confirma aterrizado/en tierra)
        si leer_altitud() > distancia_segura_suelo entonces
            # Caso defensivo: si por alguna razón no está en tierra, aterrizar
            aterrizar_seguro()
            registrar("Aterrizaje defensivo ejecutado")
        sino
            registrar("Dron en tierra. Motores permanecen desarmados.")
        fin_si
    fin_si

    registrar("Fin Escenario B: sistema en estado seguro")

fin_mision
