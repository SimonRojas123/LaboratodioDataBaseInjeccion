from conexion import conectar_postgresql


print("Ejecutando la nueva version de consultas SQL")

conexion = conectar_postgresql()

try:
    with conexion.cursor() as cursor:

        # Kilogramos por material
        cursor.execute("""
            SELECT material,
                   SUM(kg) AS kg_total,
                   COUNT(*) AS retiros
            FROM public.retiros
            WHERE estado = 'validado'
            GROUP BY material
            ORDER BY kg_total DESC
        """)

        print("\nKilogramos por material:")

        for fila in cursor.fetchall():
            print(fila)

        # Kilogramos por comuna
        cursor.execute("""
            SELECT p.comuna,
                   SUM(r.kg) AS kg_total,
                   COUNT(*) AS retiros
            FROM public.retiros r
            INNER JOIN public.puntos_limpios p
                ON r.punto_id = p.punto_id
            GROUP BY p.comuna
            ORDER BY kg_total DESC
        """)

        print("\nKilogramos por comuna:")

        for fila in cursor.fetchall():
            print(fila)

finally:
    conexion.close()