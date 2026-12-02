from conexion import conectar_postgresql

conexion = conectar_postgresql()

try:
    with conexion.cursor() as cursor:

        cursor.execute("""
            INSERT INTO public.retiros
            (retiro_id, punto_id, fecha_retiro,
             material, kg, transportista, estado)
            VALUES
            ('RET-PRUEBA', 'PL-999', NOW(),
             'vidrio', 50.00, 'EcoTrans', 'validado')
        """)

        print("Error: se permitio un punto limpio inexistente")

except Exception as error:
    print("Resultado de la prueba:")
    print(error)

finally:
    conexion.rollback()
    conexion.close()