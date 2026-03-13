import subprocess
import re

def obtener_temp_windows():
    print("--- Buscando sensores térmicos ---")
    try:
        # Usamos powershell.exe explícitamente y un comando más moderno
        cmd = 'powershell.exe -Command "Get-CimInstance -Namespace root/wmi -ClassName MSAcpi_ThermalZoneTemperature | Select-Object -ExpandProperty CurrentTemperature"'
        resultado = subprocess.check_output(cmd, shell=True).decode()
        
        numeros = re.findall(r'\d+', resultado)
        
        if not numeros:
            print("No se encontraron sensores. Es probable que el fabricante bloquee este acceso.")
            return

        for valor in numeros:
            temp_c = (int(valor) / 10.0) - 273.15
            # Filtramos valores absurdos (a veces los sensores vacíos devuelven 0 o -273)
            if temp_c > 0:
                print(f"Temperatura detectada: {temp_c:.2f}°C")

    except Exception as e:
        print(f"Error al ejecutar el comando: {e}")

obtener_temp_windows()