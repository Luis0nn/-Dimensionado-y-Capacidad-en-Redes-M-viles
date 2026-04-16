"""
Script para generar un Excel con resumen ejecutivo de la Práctica 1
Saturación del Uplink en un Campus en Hora Punta
"""

import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime

# Parámetros del sistema WCDMA
W = 3.84e6  # Chip rate (Hz)
Rb_audio = 12.2e3  # Bit rate audio (bps)
Rb_datos = 32e3    # Bit rate datos (bps)
Rb_video = 64e3    # Bit rate video (bps)
eb_n0_ideal_db = 3.0
eb_n0_degradado_db = 5.5
eb_n0_ideal_lin = 10**(eb_n0_ideal_db/10)
eb_n0_degradado_lin = 10**(eb_n0_degradado_db/10)
v_default = 0.5
i_default = 0.6
L_thr_default = 0.75

# Funciones de cálculo
def eb_n0_db_to_lin(eb_n0_db):
    return 10**(eb_n0_db/10)

def calc_nmax(Rb, eb_n0_lin, L_thr=L_thr_default, v=v_default, i=i_default, W=W):
    coeff = v * (1 + i) * Rb * eb_n0_lin / W
    return int(np.floor(L_thr / coeff))

def calc_carga(N, Rb, eb_n0_lin, v=v_default, i=i_default, W=W):
    return N * v * (1 + i) * Rb * eb_n0_lin / W

# Calcular Nmax para cada servicio
Nmax_audio_ideal = calc_nmax(Rb_audio, eb_n0_ideal_lin)
Nmax_datos_ideal = calc_nmax(Rb_datos, eb_n0_ideal_lin)
Nmax_video_ideal = calc_nmax(Rb_video, eb_n0_ideal_lin)

Nmax_audio_deg = calc_nmax(Rb_audio, eb_n0_degradado_lin)
Nmax_datos_deg = calc_nmax(Rb_datos, eb_n0_degradado_lin)
Nmax_video_deg = calc_nmax(Rb_video, eb_n0_degradado_lin)

# Crear DataFrames con resultados

# Tabla 1: Resumen de capacidad
tabla_resumen = pd.DataFrame({
    'Parámetro': [
        'Chip Rate (W)',
        'Eb/N0 Ideal',
        'Eb/N0 Degradado',
        'Factor de Actividad (v)',
        'Factor Interferencia Inter (i)',
        'Umbral de Carga (L_thr)'
    ],
    'Valor': [
        f'{W/1e6:.2f} MHz',
        f'{eb_n0_ideal_db} dB ({eb_n0_ideal_lin:.4f})',
        f'{eb_n0_degradado_db} dB ({eb_n0_degradado_lin:.4f})',
        f'{v_default}',
        f'{i_default}',
        f'{L_thr_default}'
    ]
})

# Tabla 2: Nmax por servicio
tabla_capacidad = pd.DataFrame({
    'Servicio': ['Audio', 'Datos', 'Vídeo'],
    'Bit Rate (kbps)': ['12.2', '32.0', '64.0'],
    'Nmax Ideal': [Nmax_audio_ideal, Nmax_datos_ideal, Nmax_video_ideal],
    'Nmax Degradado': [Nmax_audio_deg, Nmax_datos_deg, Nmax_video_deg],
    'Reducción (%)': [
        -round(100*(1 - Nmax_audio_deg/Nmax_audio_ideal), 1),
        -round(100*(1 - Nmax_datos_deg/Nmax_datos_ideal), 1),
        -round(100*(1 - Nmax_video_deg/Nmax_video_ideal), 1)
    ]
})

# Tabla 3: Sensibilidad a factor de actividad
v_values = np.array([0.4, 0.5, 0.6, 0.7])
nmax_audio_v = [calc_nmax(Rb_audio, eb_n0_ideal_lin, v=v) for v in v_values]
nmax_datos_v = [calc_nmax(Rb_datos, eb_n0_ideal_lin, v=v) for v in v_values]
nmax_video_v = [calc_nmax(Rb_video, eb_n0_ideal_lin, v=v) for v in v_values]

tabla_sensibilidad_v = pd.DataFrame({
    'Factor Actividad (v)': v_values,
    'Nmax Audio': nmax_audio_v,
    'Nmax Datos': nmax_datos_v,
    'Nmax Vídeo': nmax_video_v
})

# Tabla 4: Sensibilidad a factor de interferencia
i_values = np.array([0.4, 0.6, 0.8, 0.9])
nmax_audio_i = [calc_nmax(Rb_audio, eb_n0_ideal_lin, i=i) for i in i_values]
nmax_datos_i = [calc_nmax(Rb_datos, eb_n0_ideal_lin, i=i) for i in i_values]
nmax_video_i = [calc_nmax(Rb_video, eb_n0_ideal_lin, i=i) for i in i_values]

tabla_sensibilidad_i = pd.DataFrame({
    'Factor Interferencia (i)': i_values,
    'Nmax Audio': nmax_audio_i,
    'Nmax Datos': nmax_datos_i,
    'Nmax Vídeo': nmax_video_i
})

# Tabla 5: Comparación de escenarios
tabla_escenarios = pd.DataFrame({
    'Escenario': ['Ideal', 'Degradado', 'Diferencia %'],
    'Nmax Audio': [
        Nmax_audio_ideal,
        Nmax_audio_deg,
        f"{-round(100*(1 - Nmax_audio_deg/Nmax_audio_ideal), 1)}%"
    ],
    'Nmax Datos': [
        Nmax_datos_ideal,
        Nmax_datos_deg,
        f"{-round(100*(1 - Nmax_datos_deg/Nmax_datos_ideal), 1)}%"
    ],
    'Nmax Vídeo': [
        Nmax_video_ideal,
        Nmax_video_deg,
        f"{-round(100*(1 - Nmax_video_deg/Nmax_video_ideal), 1)}%"
    ]
})

# Crear workbook
wb = Workbook()
wb.remove(wb.active)  # Eliminar hoja por defecto

# Estilos
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=11)
title_font = Font(bold=True, size=14, color="366092")
subtitle_font = Font(bold=True, size=12, color="366092")
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

def estilizar_hoja(ws, df, start_row=1):
    """Estiliza una hoja con los estilos definidos"""
    # Escribir headers
    for col_num, header in enumerate(df.columns, 1):
        cell = ws.cell(row=start_row, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = border
    
    # Escribir datos
    for r_idx, row in enumerate(df.values, start_row + 1):
        for c_idx, value in enumerate(row, 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.value = value
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = border
    
    # Ajustar ancho de columnas
    for col_num, header in enumerate(df.columns, 1):
        ws.column_dimensions[get_column_letter(col_num)].width = max(20, len(str(header)) + 5)

# ===== HOJA 1: PORTADA / RESUMEN EJECUTIVO
ws_portada = wb.create_sheet("Resumen Ejecutivo", 0)
ws_portada.column_dimensions['A'].width = 50

row = 2
ws_portada['A' + str(row)] = 'PRÁCTICA 1: SATURACIÓN DEL UPLINK EN UN CAMPUS'
ws_portada['A' + str(row)].font = title_font
ws_portada['A' + str(row)].alignment = Alignment(horizontal='left', vertical='center')

row = 3
ws_portada['A' + str(row)] = 'Práctica de Dimensionado y Capacidad en Redes Móviles'
ws_portada['A' + str(row)].font = Font(size=11, italic=True, color="666666")

row = 5
ws_portada['A' + str(row)] = 'RESUMEN EJECUTIVO'
ws_portada['A' + str(row)].font = subtitle_font

row = 7
ws_portada['A' + str(row)] = f'Fecha: {datetime.now().strftime("%d/%m/%Y")}'

row = 9
ws_portada['A' + str(row)] = 'RESULTADOS CLAVE'
ws_portada['A' + str(row)].font = subtitle_font

row += 2
resultados_clave = [
    f'Nmax Servicio Audio (Ideal): {Nmax_audio_ideal} usuarios',
    f'Nmax Servicio Datos (Ideal): {Nmax_datos_ideal} usuarios',
    f'Nmax Servicio Vídeo (Ideal): {Nmax_video_ideal} usuarios',
    '',
    f'Impacto Control de Potencia Degradado:',
    f'  • Audio: {Nmax_audio_deg} usuarios (-{round(100*(1-Nmax_audio_deg/Nmax_audio_ideal),1)}%)',
    f'  • Datos: {Nmax_datos_deg} usuarios (-{round(100*(1-Nmax_datos_deg/Nmax_datos_ideal),1)}%)',
    f'  • Vídeo: {Nmax_video_deg} usuarios (-{round(100*(1-Nmax_video_deg/Nmax_video_ideal),1)}%)',
]

for item in resultados_clave:
    ws_portada['A' + str(row)] = item
    if item.startswith('  •'):
        ws_portada['A' + str(row)].font = Font(size=10)
    elif item.startswith('Nmax') or item.startswith('Impacto'):
        ws_portada['A' + str(row)].font = Font(bold=True, size=10)
    row += 1

# ===== HOJA 2: PARÁMETROS DEL SISTEMA
ws_params = wb.create_sheet("Parámetros del Sistema")
ws_params['A1'] = 'PARÁMETROS DEL SISTEMA WCDMA'
ws_params['A1'].font = title_font
estilizar_hoja(ws_params, tabla_resumen, start_row=3)

# ===== HOJA 3: CAPACIDAD POR SERVICIO
ws_capacidad = wb.create_sheet("Capacidad por Servicio")
ws_capacidad['A1'] = 'NÚMERO MÁXIMO DE USUARIOS POR SERVICIO'
ws_capacidad['A1'].font = title_font
estilizar_hoja(ws_capacidad, tabla_capacidad, start_row=3)

# ===== HOJA 4: SENSIBILIDAD FACTOR DE ACTIVIDAD
ws_sensib_v = wb.create_sheet("Sensibilidad Factor Actividad")
ws_sensib_v['A1'] = 'SENSIBILIDAD A FACTOR DE ACTIVIDAD (v)'
ws_sensib_v['A1'].font = title_font
estilizar_hoja(ws_sensib_v, tabla_sensibilidad_v, start_row=3)

# ===== HOJA 5: SENSIBILIDAD FACTOR DE INTERFERENCIA
ws_sensib_i = wb.create_sheet("Sensibilidad Interferencia")
ws_sensib_i['A1'] = 'SENSIBILIDAD A FACTOR DE INTERFERENCIA INTERCELULAR (i)'
ws_sensib_i['A1'].font = title_font
estilizar_hoja(ws_sensib_i, tabla_sensibilidad_i, start_row=3)

# ===== HOJA 6: COMPARACIÓN DE ESCENARIOS
ws_escenarios = wb.create_sheet("Comparación Escenarios")
ws_escenarios['A1'] = 'COMPARACIÓN: ESCENARIO IDEAL vs DEGRADADO'
ws_escenarios['A1'].font = title_font
estilizar_hoja(ws_escenarios, tabla_escenarios, start_row=3)

# Guardar
nombre_archivo = '/workspaces/-Dimensionado-y-Capacidad-en-Redes-M-viles/Practica_1_Resumen_Ejecutivo.xlsx'
wb.save(nombre_archivo)
print(f"✓ Excel creado exitosamente: {nombre_archivo}")
print(f"\nContenido del Excel:")
print(f"  • Hoja 1: Resumen Ejecutivo")
print(f"  • Hoja 2: Parámetros del Sistema")
print(f"  • Hoja 3: Capacidad por Servicio")
print(f"  • Hoja 4: Sensibilidad Factor de Actividad")
print(f"  • Hoja 5: Sensibilidad Factor de Interferencia")
print(f"  • Hoja 6: Comparación de Escenarios")
