# Asistente de Agenda IA

Asistente inteligente que permite gestionar una agenda de eventos (crear, consultar, eliminar) utilizando **lenguaje natural**. Construido con **Ollama + Llama 3.2** (LLM local gratuito), **LangChain** y **Streamlit**.

## ✨ Características

- 🤖 **100% Gratuito**: Usa Ollama con Llama 3.2 (sin costos de API)
- 🔒 **Privado**: Todo se ejecuta localmente, sin enviar datos a la nube
- 📅 **Gestión completa**: Agregar, consultar y eliminar eventos
- 💬 **Lenguaje natural**: Interactúa como si hablaras con un asistente
- 🐳 **Dockerizado**: Fácil despliegue con Docker Compose

## Arquitectura

```
chatIA/
├── src/
│   ├── __init__.py
│   ├── app.py              # Streamlit frontend
│   ├── agent.py            # Agente LangChain + Ollama
│   └── utils.py            # Funciones de Excel
├── tests/
│   └── test_utils.py       # Tests unitarios
├── data/
│   └── agenda.xlsx         # Base de datos Excel
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

### Componentes

- **Frontend**: Streamlit con interfaz de chat
- **Agente**: LangChain con Ollama (Llama 3.2) para procesamiento de lenguaje natural
- **Almacenamiento**: Excel (`data/agenda.xlsx`) con columnas: Evento, Fecha, Hora

## Requisitos

- Python 3.9+
- **Ollama** (para ejecución local)
- Docker (opcional)

## Instalación y Ejecución

### Opción 1: Ejecución Local con Ollama

1.  **Instalar Ollama**:
    ```bash
    brew install ollama
    ```

2.  **Iniciar Ollama y descargar modelo**:
    ```bash
    # Iniciar servicio
    brew services start ollama
    
    # Descargar Llama 3.2 (2GB)
    ollama pull llama3.2
    ```

3.  **Instalar dependencias Python**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ejecutar la aplicación**:
    ```bash
    python3 -m streamlit run src/app.py
    ```

5.  Abrir `http://localhost:8501` en tu navegador

### Opción 2: Docker (Todo en Uno)

Esta opción levanta todo el stack (App + Ollama + Modelo) dentro de Docker. Ideal para despliegues en servidores limpios.

1.  **Construir y ejecutar**:
    ```bash
    docker-compose up --build
    ```

2.  **Esperar la inicialización**:
    - La primera vez tomará unos minutos mientras descarga la imagen de Ollama y el modelo `llama3.2` (2GB).
    - Verás logs indicando "Model pulled successfully!".

3.  Abrir `http://localhost:8501`.

4.  **Detener**:
    ```bash
    docker-compose down
    ```

## Uso

Interactúa con el asistente usando lenguaje natural:

```
✅ "Agenda odontología hoy a las 10am"
✅ "¿Qué tengo para mañana?"
✅ "Eliminar la cita del médico del 2026-01-20"
✅ "Agendar reunión con el equipo el 2026-01-25 a las 14:30"
```

El asistente entiende:
- Fechas relativas: "hoy", "mañana"
- Formatos de hora: "10am", "14:30", "3pm"
- Comandos en español natural

## Testing

Ejecutar tests:
```bash
PYTHONPATH=/Users/andresfbravo/Proyects/chatIA python3 tests/test_utils.py
```

## Tecnologías

- **LLM**: Ollama + Llama 3.2 (local, gratuito)
- **Framework**: LangChain
- **Frontend**: Streamlit
- **Almacenamiento**: Pandas + OpenPyXL (Excel)
- **Containerización**: Docker + Docker Compose

## Notas

- Los datos se guardan en `data/agenda.xlsx`
- El formato de fechas es `YYYY-MM-DD`
- El formato de horas es `HH:MM` (24 horas)
- Ollama debe estar corriendo para que funcione el asistente
