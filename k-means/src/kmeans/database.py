import csv
import sqlite3

def crear_tabla_csv(db_path, tabla_nombre, csv_path):
    """Función 1: Crea la tabla dinámicamente según el encabezado del CSV."""
    with open(csv_path, 'r', encoding='utf-8') as archivo:
        lector = csv.reader(archivo)
        encabezados = next(lector)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    columnas = ", ".join([f"\"{col}\" TEXT" for col in encabezados])
    cursor.execute(f"CREATE TABLE IF NOT EXISTS {tabla_nombre} ({columnas})")
    
    conn.commit()
    conn.close()

def insertar_datos_csv(db_path, tabla_nombre, csv_path):
    """Función 2: Inserta los registros del CSV de forma masiva."""
    with open(csv_path, 'r', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        registros = [tuple(fila.values()) for fila in lector]
        
    if not registros:
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    marcadores = ", ".join(["?"] * len(registros[0]))
    query = f"INSERT INTO {tabla_nombre} VALUES ({marcadores})"
    
    cursor.executemany(query, registros)
    conn.commit()
    conn.close()

def ejecutar_proceso_completo(db_path, tabla_nombre, csv_path):
    """Función 3: Coordina la creación e inserción en un solo flujo."""
    try:
        crear_tabla_csv(db_path, tabla_nombre, csv_path)
        insertar_datos_csv(db_path, tabla_nombre, csv_path)
        print(f"Éxito: Datos de '{csv_path}' inyectados en la tabla '{tabla_nombre}'.")
    except Exception as e:
        print(f"Error durante la ejecución: {e}")