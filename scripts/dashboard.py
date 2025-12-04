import pandas as pd
import plotly.express as px
import os
import glob
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS_DIR = os.path.join(BASE_DIR, "data", "analytics")
DASHBOARD_DIR = os.path.join(BASE_DIR, "data", "dashboard")
os.makedirs(DASHBOARD_DIR, exist_ok=True)

def generate_dashboard():
    print("📊 Generando dashboard...")
    
    # Buscar el archivo parquet más reciente
    list_of_files = glob.glob(os.path.join(ANALYTICS_DIR, '*.parquet'))
    if not list_of_files:
        print("⚠️ No hay datos analíticos para graficar.")
        return
        
    latest_file = max(list_of_files, key=os.path.getctime)
    df = pd.read_parquet(latest_file)
    
    date_str = datetime.now().strftime("%Y-%m-%d %H:%00")

    # KPI
    avg_pollution = df['avg_co2'].mean()
    
    # Gráfico 1: Barras de CO2 por distrito
    fig1 = px.bar(df, x='district', y='avg_co2', color='air_quality_category',
                  title=f"Niveles de CO2 por Distrito ({date_str})",
                  color_discrete_map={'Buena': 'green', 'Moderada': 'yellow', 'Pobre': 'red'})

    # Gráfico 2: Scatter Tráfico vs Contaminación (Correlación)
    fig2 = px.scatter(df, x='avg_traffic', y='avg_co2', size='total_readings', color='district',
                      title="Correlación Tráfico vs. Calidad del Aire")

    # Generar HTML
    html_content = f"""
    <html>
    <head><title>Urban Air Report</title></head>
    <body style="font-family: sans-serif; text-align: center; background-color: #f0f2f5;">
        <h1>🏙️ Reporte de Calidad del Aire Urbano</h1>
        <div style="background: white; padding: 20px; border-radius: 10px; display: inline-block; margin: 10px;">
            <h2>Promedio Global CO2</h2>
            <p style="font-size: 40px; font-weight: bold; color: #555;">{avg_pollution:.2f} ppm</p>
        </div>
        <br>
        {fig1.to_html(full_html=False, include_plotlyjs='cdn')}
        <br>
        {fig2.to_html(full_html=False, include_plotlyjs='cdn')}
    </body>
    </html>
    """
    
    output_path = os.path.join(DASHBOARD_DIR, "dashboard.html")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
        
    print(f"✅ Dashboard generado: {output_path}")

if __name__ == "__main__":
    generate_dashboard()