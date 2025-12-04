import json
import random
import os
from datetime import datetime, timedelta

# Rutas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

def extract_sensor_data():
    """Genera datos sintéticos de sensores IoT y los guarda crudos (LOAD)"""
    print("📡 Conectando a red de sensores IoT...")
    
    # Simulación de fecha (Hourly batch)
    batch_date = datetime.now().strftime("%Y-%m-%d-%H")
    
    data = []
    districts = ["Centro", "Norte", "Industrial", "Residencial"]
    
    # Generamos 1000 lecturas raw
    for _ in range(1000):
        # Introducimos "suciedad" intencional para justificar el Transform luego
        is_error = random.random() < 0.05
        
        record = {
            "sensor_id": f"SN-{random.randint(100, 999)}",
            "timestamp": datetime.now().isoformat(),
            "district": random.choice(districts) if not is_error else None, # Valor nulo
            "co2_level": round(random.normalvariate(400, 50), 2),
            "traffic_density": random.randint(0, 100),
            "sensor_status": "OK" if not is_error else "ERROR_503"
        }
        data.append(record)

    # LOAD: Guardar crudo en JSON particionado por hora (Escalabilidad)
    file_path = os.path.join(RAW_DIR, f"sensor_batch_{batch_date}.json")
    
    with open(file_path, 'w') as f:
        # Guardamos como JSON Lines (un objeto por línea, estándar en Big Data)
        for entry in data:
            json.dump(entry, f)
            f.write('\n')
            
    print(f"✅ [E]xtract & [L]oad completado: {file_path}")
    return file_path

if __name__ == "__main__":
    extract_sensor_data()