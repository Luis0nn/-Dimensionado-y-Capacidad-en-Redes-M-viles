# Práctica 1: Saturación del Uplink en un Campus en Hora Punta

## 📋 Descripción General

Este notebook implementa un análisis completo de la capacidad del enlace ascendente (uplink) en un sistema WCDMA en un escenario realista de campus universitario. Durante el cambio de clase, decenas de estudiantes suben simultáneamente audios, imágenes, tareas al LMS y realizan videollamadas cortas.

**Archivo del notebook:** `P1_Saturacion_Uplink_Campus.ipynb`

## 🎯 Objetivos

1. ✅ Implementar ecuaciones de carga fraccional y capacidad máxima de usuarios
2. ✅ Estimación de Nmax para varios perfiles de servicio y velocidades
3. ✅ Comparación entre control de potencia eficaz vs degradado
4. ✅ Análisis visual de sensibilidad a parámetros clave
5. ✅ Implementación de algoritmo de control de admisión (CAC)
6. ✅ Generación de recomendaciones operacionales

## 📊 Contenido del Notebook

El notebook está estructurado en 8 secciones principales:

### 1. **Importar Librerías y Parámetros Iniciales**
   - Configuración de NumPy, Pandas, Matplotlib
   - Definición de parámetros WCDMA (W = 3.84 MHz)
   - Perfiles de servicio: Audio (12.2 kbps), Datos (32 kbps), Video (64 kbps)
   - Rango de velocidades: 3, 15, 50 km/h (peatón, normal, bicicleta)

### 2. **Ecuaciones de Carga Fraccional y Capacidad Máxima**
   - Teoría fundamental: Carga fraccional = N·v·(1+i)·Rb·Eb/N0/W
   - Cálculo de Nmax: número máximo de usuarios admitidos
   - Implementación en Python de funciones clave

### 3. **Simulación de Carga Uplink**
   - Cálculos de Nmax para distintas combinaciones de parámetros
   - Tablas de resultados: escenario ideal, variación de actividad, comparación
   - Análisis de sensibilidad

### 4. **Visualizaciones - Nmax vs Parámetros**
   - **Gráfica 1:** Nmax vs Factor de Actividad (por servicio)
   - **Gráfica 2:** Nmax vs Umbral de Carga Objetivo
   - **Gráfica 3:** Nmax vs Factor de Interferencia Intercelular

### 5. **Comparación: Control Ideal vs Degradado**
   - Tabla 4: Degradación de capacidad por control de potencia imperfecto
   - **Gráfica 4:** Comparación en barras (ideal vs degradado)
   - **Gráfica 5:** Mezcla de servicios - impacto de carga

### 6. **Control de Admisión (CAC)**
   - Clase `AdmissionControlUplink`: simulador de CAC realista
   - Algoritmo adaptativo según velocidad del usuario
   - Simulación de 100 solicitudes de sesión en hora punta
   - Métricas: tasa de aceptación, distribución por servicio/velocidad

### 7. **Tablas y Curvas Finales**
   - **Gráfica 6:** Evolución de carga durante simulación CAC
   - Tabla 5: Resumen operacional por servicio y velocidad
   - **Tabla 5:** Datos para recomendaciones al gestor de red

### 8. **Recomendación Operacional y Discusión Técnica**
   - Hallazgos principales
   - Recomendaciones concretas (CAC adaptativo, prioridades, acciones de emergencia)
   - Discusión: Por qué el uplink es más sensible (análisis profundo)
   - Comparación cuantitativa uplink vs downlink
   - Acciones a largo plazo

## 🚀 Cómo Ejecutar el Notebook

### Opción 1: VS Code (Recomendado)
```bash
# 1. Abrir el notebook en VS Code
# 2. Click en "Run All" (▶ Ejecutar Todo) en la esquina superior derecha
# O ejecutar celda por celda con Shift+Enter
```

### Opción 2: Jupyter Notebook
```bash
cd /workspaces/-Dimensionado-y-Capacidad-en-Redes-M-viles
jupyter notebook P1_Saturacion_Uplink_Campus.ipynb
```

### Opción 3: JupyterLab
```bash
cd /workspaces/-Dimensionado-y-Capacidad-en-Redes-M-viles
jupyter lab P1_Saturacion_Uplink_Campus.ipynb
```

## 📈 Gráficas Generadas

El notebook genera automáticamente 6 gráficas guardadas en PNG:

1. **grafica1_nmax_vs_actividad.png** - 3 subgráficas (Audio, Datos, Video)
2. **grafica2_nmax_vs_umbral.png** - Influencia del umbral de carga
3. **grafica3_nmax_vs_interferencia.png** - Efecto de interferencia intercelular
4. **grafica4_ideal_vs_degradado.png** - Comparación de escenarios
5. **grafica5_mezcla_servicios.png** - Mezcla realista de servicios
6. **grafica6_cac_simulacion.png** - 4 subgráficas de simulación CAC

## 📊 Resultados Principales

### Capacidad Máxima (Control Ideal, L_thr=0.75, i=0.65, v=0.5)
| Servicio | Nmax |
|----------|------|
| Audio (12.2 kbps) | ~143 usuarios |
| Datos (32 kbps) | ~54 usuarios |
| Video (64 kbps) | ~27 usuarios |

### Impacto del Control de Potencia
- **Degradación típica:** 44-47% pérdida de capacidad
- **Causa:** Eb/N0 ideal 3.0 dB vs degradado 5.5 dB
- **Implicación:** La velocidad del usuario es crítica

### Simulación CAC (100 solicitudes)
- **Tasa aceptación promedio:** ~54%
- **Audio:** 56% aceptadas (prioridad)
- **Video:** 36% aceptadas (baja prioridad)
- **Saturación:** Ocurre alrededor de solicitud #40-60

## 🔧 Parámetros Configurables

Los siguientes parámetros pueden modificarse en la celda 3:

```python
# Ancho de banda
W = 3.84e6  # Hz

# Tasas de servicio (bps)
service_rates = {
    'Audio (12.2 kbps)': 12.2e3,
    'Datos (32 kbps)': 32e3,
    'Video (64 kbps)': 64e3
}

# Velocidades (km/h)
velocidades_kmh = np.array([3, 15, 50])

# Factores de actividad
factores_actividad = np.array([0.4, 0.5, 0.6, 0.7])

# Eb/N0 (dB)
eb_n0_ideal = 3.0
eb_n0_degradado = 5.5

# Umbral de carga objetivo
umbral_carga_objetivo = 0.75
```

## 📝 Preguntas para el Alumno

Conteste las siguientes preguntas en la sección final del notebook:

1. **¿Cuál es el número máximo de usuarios simultáneos que puede soportar la célula en hora punta?**

2. **¿Cuál es el impacto relativo del factor de actividad vs. el control de potencia en la capacidad?**

3. **¿Cómo cambiaría su recomendación si el campus tuviera densidad de interferencia 2x mayor?**

4. **¿Qué acción de CAC implementaría primero y por qué?**

5. **¿Identifica limitaciones en este modelo simplificado? ¿Qué variables reales se están omitiendo?**

## 💡 Extensiones Opcionales

### Nivel 1: Análisis Adicional
- [ ] Incluir handover entre células
- [ ] Variar factor de reutilización espacial
- [ ] Analizar impacto de retardo del control de potencia

### Nivel 2: Simulación NS-3
- [ ] Generar trazas de movilidad realistas
- [ ] Simular perfiles de tráfico por grupos de usuarios
- [ ] Validar resultados analíticos

### Nivel 3: Datos Reales
- [ ] Mapa del campus real
- [ ] Trazas de movilidad GPS de estudiantes
- [ ] Datos históricos de carga de la red

## 📚 Referencias

- **3GPP TS 25.104:** UTRA FDD Radio Transmission and Reception
- **3GPP TS 25.214:** Physical Layer Procedures (FDD)
- **Holma & Toskala (2007):** *WCDMA for UMTS: HSPA Evolution and LTE*, 4th ed.
- **Srivastava & Krishnamurthy (2004):** *Wireless Networks*, 2nd ed. Springer

## 🛠️ Troubleshooting

### Error: ModuleNotFoundError (numpy, pandas, matplotlib)
**Solución:** Ejecutar celda de pip install al inicio (ya incluida)

### Error: Gráficas no se muestran
**Solución:** Usar `%matplotlib inline` (ya incluido en configuración)

### Simulación el CAC tarda mucho
**Solución:** Reducir número de solicitudes (línea ~600) de 100 a 50

## 📞 Preguntas Frecuentes

**P: ¿Puedo modificar los parámetros?**  
R: Sí, todos los parámetros en la celda 3 son ajustables. Guarde cambios y re-execute.

**P: ¿Por qué 143 usuarios de audio pero solo 27 de video?**  
R: La tasa de bits es mayor (64 kbps vs 12.2 kbps), consumiendo ~5x más carga.

**P: ¿Qué es el factor de interferencia intercelular (i)?**  
R: Relación entre interferencia de otras celdas e interferencia propia. Típicamente i ≈ 0.5-0.8.

**P: ¿Qué significan "ideal" y "degradado"?**  
R: Ideal = control perfecto (Eb/N0 bajo). Degradado = control imperfecto por movilidad (Eb/N0 alto).

## ✅ Checklist de Entregables

- [x] Notebook reproducible con tablas y curvas Nmax-velocidad
- [x] Gráficas de sensibilidad (6 figuras PNG)
- [x] Simulación de CAC realista
- [x] Recomendaciones operacionales detalladas
- [x] Discusión técnica: por qué uplink es más sensible
- [x] Espacio para conclusiones del alumno
- [x] Documentación completa (este README)

## 📧 Notas para el Instructor

- **Duración estimada:** 45-60 minutos de análisis después de ejecutar
- **Nivel:** Grado: Diplomatura/Ingeniería de Telecomunicaciones
- **Prerrequisitos:** Conceptos básicos de WCDMA, ecuación de polo de capacidad
- **Alcance:** Local (campus único), no incluye red global

---

**Última actualización:** Abril 2026  
**Versión:** 1.0  
**Compatibilidad:** Python 3.7+, Jupyter 6.0+
