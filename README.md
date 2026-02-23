# Interfaz para cargar imágenes BLOB desde Oracle

Pequeña aplicación Tkinter para conectarse a una base de datos Oracle, leer un BLOB (imagen) y reconstruir/mostrarlo.

Requisitos
- Python 3.8+
- Instalar dependencias:

```bash
pip install -r requirements.txt
```

Uso
1. Abrir `Interfaz.py` o ejecutar:

```bash
python Interfaz.py
```

2. Rellenar los campos `Usuario`, `Contraseña`, `DSN` (formato `host:port/service`), la consulta SQL que devuelva el BLOB en la primera columna (por ejemplo: `SELECT image_blob FROM my_table WHERE id = :id`) y el `id` a consultar.
3. Pulsar `Cargar desde DB`. Si la fila existe, la imagen se mostrará en la ventana.
4. Pulsar `Guardar imagen...` para exportarla a un archivo local.

Notas
- El campo `Probar desde archivo` permite cargar una imagen local para probar la visualización sin conectar a la base.
- La conexión usa `oracledb` (modo thin por defecto). Si necesita usar un cliente Oracle instant client, configure `oracledb.init_oracle_client()` según la documentación de `oracledb`.

Seguridad
- No guarde contraseñas en texto plano. Use variables de entorno o mecanismos seguros en producción.
