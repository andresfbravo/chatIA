# Asistente de Agenda IA

Este proyecto es un asistente inteligente que permite gestionar una agenda de eventos (crear, consultar, eliminar) utilizando lenguaje natural. Está construido con **LangChain** para la lógica del agente y **Streamlit** para la interfaz de usuario.

## Arquitectura

El proyecto sigue una arquitectura modular:

```
chatIA/
├── src/
│   ├── __init__.py
│   ├── app.py              # Streamlit frontend
│   ├── agent.py            # LangChain agent configuration
│   └── utils.py            # Excel manipulation functions
├── tests/
│   └── test_utils.py       # Unit tests
├── data/
│   └── agenda.xlsx         # Excel data file (auto-generated)
├── .env                    # Environment variables (gitignored)
├── .env.example            # Template for environment variables
├── Dockerfile              # Docker image definition
├── docker-compose.yml      # Docker Compose configuration
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

### Componentes

- **Frontend (`src/app.py`)**: Interfaz de usuario construida con Streamlit. Captura la entrada del usuario y muestra las respuestas del agente.
- **Backend / Agente (`src/agent.py`)**: Configuración del agente de LangChain utilizando OpenAI Functions. Interpreta las intenciones del usuario y decide qué herramienta invocar.
- **Lógica de Negocio (`src/utils.py`)**: Contiene las funciones core para manipular el archivo Excel (`data/agenda.xlsx`), que actúa como base de datos persistente.
- **Datos (`data/agenda.xlsx`)**: Archivo Excel donde se almacenan los eventos con columnas: Evento, Fecha, Hora.

## Requisitos

- Python 3.9+
- Una API Key de OpenAI
- Docker (opcional, para ejecución en contenedor)

## Instalación y Ejecución

### Opción 1: Ejecución Local

1.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configurar variables de entorno**:
    ```bash
    cp .env.example .env
    ```
    Edita `.env` y agrega tu `OPENAI_API_KEY`.

3.  **Ejecutar la aplicación**:
    ```bash
    python -m streamlit run src/app.py
    ```

4.  La aplicación se abrirá en `http://localhost:8501`.

### Opción 2: Ejecución con Docker

1.  **Configurar variables de entorno**:
    ```bash
    cp .env.example .env
    ```
    Edita `.env` y agrega tu `OPENAI_API_KEY`.

2.  **Construir y ejecutar con Docker Compose**:
    ```bash
    docker-compose up --build
    ```

3.  La aplicación estará disponible en `http://localhost:8501`.

4.  **Detener el contenedor**:
    ```bash
    docker-compose down
    ```

## Uso

Interactúa con el asistente escribiendo comandos en el chat, por ejemplo:

- "Agendar una cita con el médico el 2024-12-15 a las 3:00pm"
- "¿Qué tengo programado para el 2024-12-15?"
- "Eliminar la cita del médico del 2024-12-15"

## Testing

Ejecutar tests unitarios:
```bash
python -m pytest tests/
```

O ejecutar el test directamente:
```bash
python tests/test_utils.py
```

