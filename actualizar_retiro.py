from conexion import conectar_postgresql

conexion = conectar_postgresql()

try:
    with conexion.cursor() as cursor:

        cursor.execute("""
            SELECT retiro_id, kg, estado
            FROM public.retiros
            WHERE retiro_id = 'RET-0001'
        """)

        print("Antes de actualizar:", cursor.fetchone())

        cursor.execute("""
            UPDATE public.retiros
            SET kg = 500.00,
                estado = 'validado'
            WHERE retiro_id = 'RET-0001'
        """)

        if cursor.rowcount != 1:
            raise ValueError("No se encontro el retiro")

        cursor.execute("""
            SELECT retiro_id, kg, estado
            FROM public.retiros
            WHERE retiro_id = 'RET-0001'
        """)

        print("Despues de actualizar:", cursor.fetchone())

    conexion.commit()
    print("Retiro actualizado correctamente")

except Exception as error:
    conexion.rollback()
    print("Error:", error)

finally:
    conexion.close()