from conexion import conectar_postgresql

conexion = conectar_postgresql()

try:
    with conexion.cursor() as cursor:

        cursor.execute("""
            INSERT INTO public.retiros
            (retiro_id, punto_id, fecha_retiro,
             material, kg, transportista, estado)
            VALUES
            ('RET-1001', 'PL-001', NOW(),
             'vidrio', 150.50, 'EcoTrans', 'validado')
        """)

        cursor.execute("""
            SELECT *
            FROM public.retiros
            WHERE retiro_id = 'RET-1001'
        """)

        print("Nuevo retiro:", cursor.fetchone())

        cursor.execute("""
            SELECT COUNT(*) FROM public.retiros
        """)

        print("Total de retiros:", cursor.fetchone()[0])

    conexion.commit()
    print("Retiro insertado correctamente")

except Exception as error:
    conexion.rollback()
    print("Error:", error)

finally:
    conexion.close()