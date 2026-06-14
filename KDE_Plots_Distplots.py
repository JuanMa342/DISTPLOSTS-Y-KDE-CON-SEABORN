import seaborn as sns
import matplotlib.pyplot as plt

# 1. Cargar el dataset
tips = sns.load_dataset('tips')

# 2. Configurar el estilo general
sns.set_theme(style='whitegrid')

# 3. Crear la figura y los subplots (1 fila, 2 columnas)
fig,axes = plt.subplots(1, 2, figsize=(15, 6)) # Tamaño de la figura

# 4. Primer gráfico: distplot
# Lo asignamos al primer eje: axes[0]
sns.distplot(tips['total_bill'], kde=True, bins=30, color='skyblue', ax=axes[0])
axes[0].set_title('Distribución Total de la cuenta con KDE mediante Distplot')
axes[0].set_xlabel('Total de la Cuenta ($)')
axes[0].set_ylabel('Frecuencia')

# 5. Segundo gráfico: histplot
# Lo asignamos al segundo eje: axes[1]
sns.histplot(tips['total_bill'], kde=True, bins=30, color='salmon', ax=axes[1])
axes[1].set_title('Distribución Total de la cuenta con KDE mediante Histplot')
axes[1].set_xlabel('Total de la Cuenta ($)')
axes[1].set_ylabel('Frecuencia')

# 6. Ajustar el espacio entre los gráficos y mostrar
plt.tight_layout()
plt.show()

print('''
En este caso lo que podríamos ver es que la distribución de el total de la cuenta o el bill está alrededor 
de los 10 y 20 dólares. Entonces este tipo de gráficos nos sirve para mostrar la distribución y la 
densidad de una variable alrededor de qué valores se agrupa.
''')