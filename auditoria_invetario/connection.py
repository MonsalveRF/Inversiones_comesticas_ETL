import pyodbc
import pandas as pd

server = "tu-servidor.database.windows.net"
database = "tu_base_de_datos"
username = "tu_usuario"
password = "tu_contraseña"

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server},1433;"
    f"DATABASE={database};"
    f"UID={username};"
    f"PWD={password};"
    "Encrypt=yes;"
    "TrustServerCertificate=no;"
    "Connection Timeout=30;"
)

try:
    conexion = pyodbc.connect(connection_string)
    print("¡Conexión exitosa con Azure!")

    consulta = """
        SELECT TOP 10 *
        FROM tbl_producto
    """

    df = pd.read_sql(consulta, conexion)

    print(df)

    conexion.close()

except Exception as e:
    print("Error de conexión:", e)