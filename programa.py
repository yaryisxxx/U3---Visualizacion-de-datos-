import pandas as pd
import matplotlib.pyplot as plt

# --- PASO 2: IMPORTAR LOS DATOS ---
print("--- 1. Importando datos... ---")
try:
    df = pd.read_csv('ventas.csv')
    print("Datos originales (primeras 5 filas):")
    print(df.head())
    print("\nInformación original del DataFrame:")
    df.info()
except FileNotFoundError:
    print("ERROR: Archivo 'ventas.csv' no encontrado.")
    exit()

# --- PASO 3: LIMPIAR LOS DATOS ---
print("\n--- 2. Limpiando datos... ---")

# a. Eliminar duplicados
print(f"\nFilas antes de eliminar duplicados: {len(df)}")
df_limpio = df.drop_duplicates()
print(f"Filas después de eliminar duplicados: {len(df_limpio)}")

# b. Manejar valores nulos
print("\nValores nulos antes de la limpieza:")
print(df_limpio.isnull().sum())

df_limpio = df_limpio.dropna(subset=['ID_Cliente', 'Cantidad'])
print(f"\nFilas después de eliminar nulos críticos: {len(df_limpio)}")

# c. Corregir formatos
df_limpio['Precio_Unitario'] = df_limpio['Precio_Unitario'].replace({r'\$': '', ',': ''}, regex=True).astype(float)

df_limpio['Pais'] = df_limpio['Pais'].replace({
    'Mexico': 'México',
    'Espana': 'España'
})
print("\nPaíses estandarizados:")
print(df_limpio['Pais'].unique())

# --- PASO 4: TRANSFORMAR LOS DATOS ---
print("\n--- 3. Transformando datos... ---")

df_limpio['Fecha_Pedido'] = pd.to_datetime(df_limpio['Fecha_Pedido'])
df_limpio['Ingreso_Total'] = df_limpio['Cantidad'] * df_limpio['Precio_Unitario']
df_limpio['Mes_Pedido'] = df_limpio['Fecha_Pedido'].dt.month_name(locale='es_ES.UTF-8')

print("\nInformación final del DataFrame transformado:")
df_limpio.info()
print("\nDatos transformados (primeras 5 filas):")
print(df_limpio.head())

# ================================
# --- PASO 5: VISUALIZACIONES ---
# ================================
print("\n--- 4. Generando visualizaciones... ---")

# 1. Ventas por país
plt.figure(figsize=(8, 5))
df_limpio['Pais'].value_counts().plot(kind='bar')
plt.title('Cantidad de ventas por país')
plt.xlabel('País')
plt.ylabel('Número de ventas')
plt.tight_layout()
plt.savefig('grafica_ventas_pais.png')
plt.close()

# 2. Ingreso total por país
plt.figure(figsize=(8, 5))
df_limpio.groupby('Pais')['Ingreso_Total'].sum().plot(kind='bar')
plt.title('Ingreso total por país')
plt.xlabel('País')
plt.ylabel('Ingreso total ($)')
plt.tight_layout()
plt.savefig('grafica_ingresos_pais.png')
plt.close()

# 3. Ingresos por fecha
plt.figure(figsize=(8, 5))
df_limpio.groupby('Fecha_Pedido')['Ingreso_Total'].sum().plot(kind='line')
plt.title('Ingresos por día')
plt.xlabel('Fecha')
plt.ylabel('Ingreso total diario ($)')
plt.tight_layout()
plt.savefig('grafica_ingresos_fecha.png')
plt.close()

# 4. Distribución de productos vendidos
plt.figure(figsize=(7, 7))
df_limpio['Producto'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title('Distribución de productos vendidos')
plt.ylabel('')
plt.tight_layout()
plt.savefig('grafica_distribucion_productos.png')
plt.close()

print("Visualizaciones generadas y guardadas como imágenes PNG.")

# --- PRODUCTO FINAL: Guardar el archivo transformado ---
df_limpio.to_csv('ventas_transformadas.csv', index=False, encoding='utf-8-sig')

print("\n--- ¡Proceso completado! ---")
print("Archivo 'ventas_transformadas.csv' guardado exitosamente.")
