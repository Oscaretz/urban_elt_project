import duckdb
import os
from datetime import datetime

# Rutas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
ANALYTICS_DIR = os.path.join(BASE_DIR, "data", "analytics")
os.makedirs(ANALYTICS_DIR, exist_ok=True)

def transform_data_sql():
    """Usa DuckDB para transformar datos crudos en insights limpios"""
    print("⚙️ Iniciando transformación SQL con DuckDB...")
    
    batch_date = datetime.now().strftime("%Y-%m-%d-%H")
    raw_file = os.path.join(RAW_DIR, f"sensor_batch_{batch_date}.json")
    output_file = os.path.join(ANALYTICS_DIR, f"analytics_{batch_date}.parquet")
    
    if not os.path.exists(raw_file):
        print("⚠️ No hay datos crudos recientes para transformar.")
        return

    # Conexión en memoria (muy rápida)
    con = duckdb.connect(database=':memory:')
    
    # TRANSFORMACIÓN SQL:
    # 1. Filtramos registros con errores (sensor_status != OK)
    # 2. Eliminamos nulos en distrito
    # 3. Agregamos promedios por distrito
    # 4. Clasificamos la calidad del aire (CASE WHEN)
    
    query = f"""
    COPY (
        SELECT 
            district,
            AVG(co2_level) as avg_co2,
            AVG(traffic_density) as avg_traffic,
            COUNT(*) as total_readings,
            CASE 
                WHEN AVG(co2_level) > 450 THEN 'Pobre'
                WHEN AVG(co2_level) > 420 THEN 'Moderada'
                ELSE 'Buena'
            END as air_quality_category,
            CURRENT_TIMESTAMP as processed_at
        FROM read_json_auto('{raw_file}')
        WHERE sensor_status = 'OK' 
          AND district IS NOT NULL
        GROUP BY district
        ORDER BY avg_co2 DESC
    ) TO '{output_file}' (FORMAT 'PARQUET');
    """
    
    try:
        con.execute(query)
        print(f"✅ [T]ransformación completada. Guardado en Parquet: {output_file}")
        
        # Verificación rápida
        result = con.execute(f"SELECT * FROM '{output_file}'").fetchdf()
        print("\n--- Vista Previa de Analytics ---")
        print(result)
        
    except Exception as e:
        print(f"❌ Error SQL: {e}")
        raise e

if __name__ == "__main__":
    transform_data_sql()