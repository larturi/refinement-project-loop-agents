# 🧠 Story Refinement Loop

Sistema de agentes ADK que escribe una historia, la critica y la mejora iterativamente usando un LoopAgent.

Funciona en cualquier entorno Python, sin notebooks, ideal para desarrollo real.

## 🚀 Requisitos

- Python 3.10+
- pip actualizado

## 📦 Instalación

### Cloná el repo

```bash
git clone https://github.com/tu-user/refinement_project.git
cd refinement_project
```

### Creá un entorno virtual

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows
```

### Instalá dependencias

```bash
pip install -r requirements.txt
```

## 🔑 Variables de entorno

Crear .env en la raíz del proyecto:

GOOGLE_API_KEY=TU_API_KEY
GOOGLE_GENAI_USE_VERTEXAI=FALSE

## ▶️ Ejecutar en local

```bash
python main.py
```

Esto va a:

- Generar un primer borrador de una historia.
- Ejecutar un bucle de críticas + refinamientos.
- Cortar cuando la crítica diga exactamente APPROVED o cuando se alcance max_iterations.

## 🗂 Estructura del proyecto

```bash
refinement_project/
│
├── agents/
│   ├── initial_writer.py
│   ├── critic.py
│   ├── refiner.py
│
├── workflows/
│   └── story_refinement_loop.py
│
├── main.py
├── requirements.txt
├── .env
```

## 🔧 Comandos útiles

### Actualizar dependencias

```bash
pip install --upgrade google-adk google-genai
```

### Congelar dependencias:

```bash
pip freeze > requirements.txt
```

### Salir del entorno virtual

```bash
deactivate
```
