try:
    from .database import crear_tabla_csv, insertar_datos_csv, ejecutar_proceso_completo
except ImportError:
    from database import crear_tabla_csv, insertar_datos_csv, ejecutar_proceso_completo

# Esto hace que las funciones estén disponibles al hacer: from inyector_csv import ...
__all__ = ['crear_tabla_csv', 'insertar_datos_csv', 'ejecutar_proceso_completo']

# Bloque de ejecución principal por si corres el módulo directamente
if __name__ == "__main__":
    import os
    
    # Configuración de prueba (ajusta estos nombres)
    DB_PRUEBA = "paradero_zonal.db"
    TABLA_PRUEBA = "paradero_zonal"
    CSV_PRUEBA = "./k-means/src/kmeans/excel/dataset_transmilenio/paradero_zonal.csv"
    
    # Llama a la tercera función para ejecutar todo el script
    ejecutar_proceso_completo(DB_PRUEBA, TABLA_PRUEBA, CSV_PRUEBA)
