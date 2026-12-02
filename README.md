# LaboratodioDataBaseInjeccion

Proyecto académico de integración de datos para gestionar puntos limpios y retiros de residuos en la Región del Maule, Chile. Utiliza una base de datos relacional PostgreSQL en AWS RDS como origen y MongoDB Atlas como destino, con un proceso ETL (extracción, transformación y carga) desarrollado en Python.

Repositorio: https://github.com/SimonRojas123/LaboratodioDataBaseInjeccion
Objetivos
- Modelar y poblar las tablas relacionales puntos_limpios y retiros.
- Extraer información desde PostgreSQL mediante consultas SELECT con un usuario de solo lectura.
- Transformar y validar los datos antes de almacenarlos en MongoDB Atlas.
- Mantener identificadores únicos e implementar cargas idempotentes mediante operaciones upsert.
- Comparar consultas SQL y agregaciones MongoDB, y verificar restricciones y recuperación ante fallos.
Tecnologías
Tecnología	Uso
Python	Desarrollo de scripts y proceso ETL
PostgreSQL en Amazon RDS	Base de datos relacional de origen
MongoDB Atlas	Base de datos documental de destino
psycopg2-binary	Conexión y consultas PostgreSQL
pymongo	Conexión y operaciones MongoDB
python-dotenv	Carga de configuración desde .env
certifi	Certificados CA usados en la conexión TLS de MongoDB
MongoDB for VS Code	Ejecución de consultas y agregaciones en Playgrounds

## Arquitectura del sistema

### 1. PostgreSQL (AWS RDS)

Base de datos de origen: puntos_limpios_db

Tablas:
- public.puntos_limpios
- public.retiros

### 2. Python (Proceso ETL)

Archivo principal: etls.py

Etapas del proceso:
- Extracción de datos mediante SELECT.
- Transformación de datos.
- Validación de registros.
- Creación de índices únicos.
- Carga mediante bulk_write y upsert.
- Conciliación de conteos.

### 3. MongoDB Atlas

Base de datos de destino: puntos_limpios_db

Colecciones:
- puntos_limpios
- retiros

## Estructura del repositorio

### Archivos de configuración

- README.md
- .env.example
- .gitignore
- requirements.txt

### Creación y población de la base de datos

- 01_modelo_y_sql.sql
- crear_tablas.py
- generar_datos.py
- importar_datos.py

### Conexiones y proceso ETL

- conexion.py
- conexion_mongo.py
- etls.py

### Seguridad y verificación

- crear_usuario.py
- verificar_usuario.py
- verificar_datos.py
- verificar_restricciones.py

### Consultas y pruebas

- consultas_sql.py
- actualizar_retiro.py
- insertar_retiro.py
- prueba_check.py
- prueba_fk.py
- prueba_mongo.py

### Carpeta data/

- puntos_limpios.csv
- retiros.csv

### Carpeta logs/

- etl.log
Archivo	Función
01_modelo_y_sql.sql	Define las tablas y restricciones de PostgreSQL.
generar_datos.py	Genera datos de prueba en CSV: 30 puntos limpios y 1000 retiros iniciales.
crear_tablas.py	Ejecuta el archivo SQL de creación de tablas.
importar_datos.py	Importa los CSV a PostgreSQL mediante COPY.
conexion.py	Función reutilizable de conexión a AWS RDS.
conexion_mongo.py	Comprueba la conexión a MongoDB Atlas.
etls.py	Proceso ETL principal: extrae, transforma, valida, sincroniza y concilia.
consultas_sql.py	Consultas SQL agregadas por material y por comuna.
actualizar_retiro.py	Prueba: modifica RET-0001.
insertar_retiro.py	Prueba: inserta RET-1001.
crear_usuario.py	Crea etl_lector y asigna permisos de lectura.
verificar_usuario.py	Comprueba los permisos sobre las tablas.
verificar_datos.py	Comprueba registros y relaciones de PostgreSQL.
verificar_restricciones.py	Revisa restricciones de las tablas.
prueba_check.py	Prueba el rechazo de cantidades negativas.
prueba_fk.py	Prueba el rechazo de referencias inexistentes.
prueba_mongo.py	Realiza pruebas de MongoDB.


Modelo de datos
Tabla puntos_limpios: punto_id (clave primaria), nombre, comuna, region, capacidad_kg, estado y materiales.

Tabla retiros: retiro_id (clave primaria), punto_id (clave foránea), fecha_retiro, material, kg, transportista y estado.

Restricciones definidas en SQL:
- capacidad_kg > 0 y kg > 0.
- Estado del punto limpio: activo o mantencion.
- Estado del retiro: recibido, validado u observado.
- Relación de retiros.punto_id con puntos_limpios.punto_id.
En MongoDB se conservan los identificadores punto_id y retiro_id, ambos con índices únicos. Los materiales de un punto limpio, separados mediante | en PostgreSQL, se convierten en un arreglo. Los kilogramos se almacenan como Decimal128, y se conservan las fechas para consultas documentales.
Requisitos previos
- Python 3 con pip.
- Acceso autorizado a la instancia de PostgreSQL en AWS RDS.
- Acceso autorizado al clúster de MongoDB Atlas y configuración de acceso de red correspondiente.
- Credenciales propias para ambos motores.
El acceso a servicios en la nube depende de que las instancias permanezcan disponibles y de que las IP, usuarios y reglas de conexión estén correctamente configurados.

Instalación y configuración
1. Clonar el repositorio:
   git clone https://github.com/SimonRojas123/LaboratodioDataBaseInjeccion.git
   cd LaboratodioDataBaseInjeccion
2. Crear y activar un entorno virtual:
   Windows / PowerShell:
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   Linux / macOS:
   python3 -m venv .venv
   source .venv/bin/activate
3. Instalar las dependencias:
   python -m pip install -r requirements.txt
   python -m pip install certifi
   Nota: etls.py y conexion_mongo.py importan certifi, pero al revisar el repositorio esta biblioteca todavía no figura en requirements.txt. Se recomienda agregar una línea certifi a ese archivo para que la instalación sea reproducible.
4. Copiar .env.example a .env y completar las variables con credenciales propias:
   DB_HOST=REEMPLAZAR_ENDPOINT
   DB_PORT=5432
   DB_NAME=puntos_limpios_db
   DB_USER=REEMPLAZAR_USUARIO
   DB_PASSWORD=REEMPLAZAR_PASSWORD
   
   MONGO_URI=REEMPLAZAR_URI_ATLAS
   MONGO_DB=puntos_limpios_db
   No subir .env ni contraseñas a GitHub. El archivo .gitignore del proyecto excluye .env.
Uso
Ejecutar los comandos desde la carpeta raíz del repositorio.
1. Comprobar conexiones
python conexion.py
python conexion_mongo.py
2. Preparación inicial de PostgreSQL (solo para un entorno nuevo)
Para una base de datos vacía, y utilizando un usuario administrador autorizado:
python generar_datos.py
python crear_tablas.py
python importar_datos.py
python verificar_datos.py
python verificar_restricciones.py
Precaución: generar_datos.py vuelve a generar los CSV originales con 1000 retiros y importar_datos.py intenta cargarlos nuevamente. No repetir la importación sobre tablas ya pobladas, pues sus claves primarias pueden producir errores. Los scripts crear_tablas.py e importar_datos.py utilizan parámetros de conexión para la instancia original; habría que ajustarlos para otro entorno. Estos scripts también leen DB_PASSWORD directamente desde las variables del proceso, por lo que puede ser necesario exportarla al entorno antes de ejecutarlos.
3. Ejecutar el proceso ETL
Usar preferentemente las credenciales del usuario PostgreSQL etl_lector en el archivo .env:
python etls.py
El programa:
1. Extrae los puntos limpios y retiros desde PostgreSQL en modo solo lectura.
2. Transforma materiales en arreglos y kg en Decimal128.
3. Valida identificadores, capacidades, cantidades, fechas, estados y referencias a puntos limpios.
4. Crea índices únicos en MongoDB.
5. Ejecuta operaciones UpdateOne(..., upsert=True) mediante bulk_write.
6. Compara los conteos válidos de PostgreSQL con los documentos de MongoDB y registra la ejecución en logs/etl.log.
Una segunda ejecución con los mismos datos debe conservar las cantidades sin insertar documentos duplicados. Si cambian registros del origen, el ETL puede actualizar los documentos correspondientes; no implementa borrado automático en MongoDB de registros eliminados en PostgreSQL.
4. Consultas de comparación
python consultas_sql.py
El script ejecuta dos consultas SQL: kilogramos y cantidad de retiros validados por material, y kilogramos y cantidad de todos los retiros por comuna.

Las consultas equivalentes de MongoDB se realizaron en MongoDB Playgrounds, utilizando las etapas $match, $group, $sum, $sort, $lookup y $unwind.
5. Pruebas de la tercera entrega
Los archivos siguientes realizan cambios o pruebas sobre PostgreSQL; utilizar únicamente en un entorno de pruebas y con permisos adecuados:
python actualizar_retiro.py
python insertar_retiro.py
python prueba_check.py
python prueba_fk.py
- actualizar_retiro.py establece kg = 500.00 y estado = 'validado' para RET-0001.
- insertar_retiro.py crea el retiro RET-1001 (no volver a ejecutarlo si ya existe).
- prueba_check.py comprueba la restricción que rechaza kg negativos.
- prueba_fk.py comprueba la restricción de clave foránea.
Después de una actualización o inserción, ejecutar nuevamente python etls.py con el usuario lector para sincronizar y verificar los conteos.

Para simular un fallo de conexión a MongoDB se utilizó temporalmente una URI local sin servidor en el archivo .env; posteriormente se restauró la conexión original y se volvió a ejecutar el ETL. Esta prueba debe realizarse solo de manera controlada.
Resultados obtenidos
Durante las pruebas del laboratorio, después de la actualización de RET-0001 y la inserción de RET-1001, se comprobaron los siguientes conteos:
Conjunto	PostgreSQL	MongoDB
Puntos limpios	30	30
Retiros	1001	1001
Total	1031	1031


También se comprobó la sincronización de un retiro actualizado, el ingreso de un nuevo retiro, el rechazo de claves duplicadas por un índice unique de MongoDB y las restricciones CHECK y de clave foránea en PostgreSQL. Los conteos indicados son resultados de las pruebas académicas, no una consulta en tiempo real a las bases de datos.
Seguridad y consideraciones
- Las credenciales se configuran mediante un archivo .env local, que no debe publicarse.
- El usuario etl_lector dispone de permisos SELECT para las tablas utilizadas por el ETL.
- Los scripts que crean tablas, importan datos o modifican retiros requieren un usuario con permisos de escritura adecuados.
- Revisar los logs antes de compartirlos y evitar publicar información sensible.
- upsert e índices únicos evitan duplicaciones por identificador, pero no sustituyen una estrategia transaccional integral entre PostgreSQL y MongoDB.
- Las consultas de extracción usan una sesión de solo lectura; una instantánea común entre varias consultas requeriría configurar un aislamiento apropiado como REPEATABLE READ.
Autoría y alcance
Repositorio académico para el Laboratorio N.º 9 — Integración PostgreSQL (AWS RDS) y MongoDB Atlas con Python, desarrollado y publicado en GitHub por SimonRojas123.

El sistema utiliza registros de prueba para fines educativos y no representa una plataforma operativa de gestión de residuos.
