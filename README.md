# 🔋 Battery & Temperature Monitor (Python Automation)

Mini proyecto en **Python** que automatiza la supervisión del estado del sistema en **Windows**, notificando al usuario sobre:

- Nivel de batería
- Estado de carga
- Temperatura del sistema

El objetivo es demostrar cómo **Python puede utilizarse para automatizar tareas del sistema operativo**, integrando sensores del hardware con notificaciones en tiempo real.

---

# 🚀 Características

✔ Notificación automática cuando la batería está llena  
✔ Alerta cuando la batería está baja  
✔ Lectura de sensores térmicos del sistema  
✔ Notificaciones nativas de Windows  
✔ Ejecución automática en segundo plano  
✔ Prevención de notificaciones repetidas  

---

# ⚙️ Tecnologías utilizadas

- **Python 3**
- **psutil** → acceso a sensores del sistema
- **winotify** → notificaciones nativas de Windows
- **subprocess** → ejecución de comandos del sistema
- **PowerShell / CIM** → acceso a sensores térmicos
- **regex (re)** → procesamiento de salida de sensores

---

# 🧠 Concepto del proyecto

Este proyecto demuestra cómo crear **automatizaciones del sistema basadas en eventos**.

El programa monitorea continuamente:

- Nivel de batería
- Estado de carga
- Sensores térmicos

Cuando se detecta una condición específica, el sistema genera una **notificación automática al usuario**.

Ejemplo de eventos automatizados:

| Evento | Acción |
|------|------|
| Batería al 100% y conectada | Notificación para desconectar cargador |
| Batería ≤ 20% y sin cargar | Notificación para conectar cargador |
| Sensores térmicos detectados | Muestra temperatura del sistema |


