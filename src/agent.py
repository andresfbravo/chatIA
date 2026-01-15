from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from . import utils
import os
import re
from dotenv import load_dotenv
from pathlib import Path

# Load .env from project root
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)


class SimpleAgentExecutor:
    """Simple agent that parses user intent and calls appropriate functions"""
    
    def __init__(self, llm):
        self.llm = llm
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """Eres un asistente de agenda. Analiza la solicitud del usuario y responde en este formato EXACTO:

ACCION: [add_event|get_events|delete_event|none]
EVENTO: [nombre del evento o N/A]
FECHA: [YYYY-MM-DD o N/A]
HORA: [HH:MM o N/A]
RESPUESTA: [tu respuesta al usuario]

Reglas:
- Usa la fecha actual 2026-01-15 cuando digan "hoy"
- Si falta información, ACCION debe ser "none" y pide los datos faltantes
- Formato de fecha: YYYY-MM-DD
- Formato de hora: HH:MM (24 horas)

Ejemplos:
Usuario: "Agenda odontología hoy a las 10am"
ACCION: add_event
EVENTO: Odontología
FECHA: 2026-01-15
HORA: 10:00
RESPUESTA: He agendado tu cita de odontología para hoy a las 10:00.

Usuario: "¿Qué tengo para mañana?"
ACCION: get_events
EVENTO: N/A
FECHA: 2026-01-16
HORA: N/A
RESPUESTA: Consultando eventos para mañana..."""),
            ("user", "{input}")
        ])
        self.chain = self.prompt | self.llm | StrOutputParser()
    
    def invoke(self, input_dict):
        user_input = input_dict.get("input", "")
        
        # Get LLM response
        response = self.chain.invoke({"input": user_input})
        
        # Parse response
        action_match = re.search(r'ACCION:\s*(\w+)', response)
        evento_match = re.search(r'EVENTO:\s*(.+?)(?:\n|$)', response)
        fecha_match = re.search(r'FECHA:\s*(\S+)', response)
        hora_match = re.search(r'HORA:\s*(\S+)', response)
        respuesta_match = re.search(r'RESPUESTA:\s*(.+?)(?:\n\n|$)', response, re.DOTALL)
        
        action = action_match.group(1) if action_match else "none"
        evento = evento_match.group(1).strip() if evento_match else "N/A"
        fecha = fecha_match.group(1) if fecha_match else "N/A"
        hora = hora_match.group(1) if hora_match else "N/A"
        respuesta = respuesta_match.group(1).strip() if respuesta_match else response
        
        # Execute action
        result = ""
        if action == "add_event" and evento != "N/A" and fecha != "N/A" and hora != "N/A":
            result = utils.add_event(evento, fecha, hora)
        elif action == "get_events" and fecha != "N/A":
            result = utils.get_events(fecha)
        elif action == "delete_event" and evento != "N/A" and fecha != "N/A":
            result = utils.delete_event(evento, fecha)
        
        # Combine response
        if result:
            final_response = f"{respuesta}\n\n{result}"
        else:
            final_response = respuesta
        
        return {"output": final_response}


def get_agent_executor():
    # Initialize Ollama LLM
    llm = ChatOllama(
        model="llama3.2",
        temperature=0,
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    )
    
    return SimpleAgentExecutor(llm)
