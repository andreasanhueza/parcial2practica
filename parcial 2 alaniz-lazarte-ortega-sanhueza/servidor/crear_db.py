import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    port='3307',
    password='12345678'
)

cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS barberia")
cursor.execute("USE barberia")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS reservas (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(255),
        telefono VARCHAR(50),
        fecha DATE,
        hora VARCHAR(10),
        barbero VARCHAR(100),
        servicios TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

conn.commit()
cursor.close()
conn.close()

print("Base de datos y tabla creadas exitosamente!")

