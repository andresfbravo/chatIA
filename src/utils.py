import pandas as pd
import os
from datetime import datetime

AGENDA_FILE = "data/agenda.xlsx"

def initialize_agenda():
    """Initializes the agenda Excel file if it doesn't exist."""
    # Ensure data directory exists
    os.makedirs(os.path.dirname(AGENDA_FILE), exist_ok=True)
    
    if not os.path.exists(AGENDA_FILE):
        df = pd.DataFrame(columns=["Evento", "Fecha", "Hora"])
        df.to_excel(AGENDA_FILE, index=False)
        print(f"{AGENDA_FILE} created.")
    else:
        print(f"{AGENDA_FILE} already exists.")

def add_event(event: str, date: str, time: str) -> str:
    """Adds a new event to the agenda."""
    try:
        # Validate date and time format
        datetime.strptime(date, "%Y-%m-%d")
        datetime.strptime(time, "%H:%M")
        
        if os.path.exists(AGENDA_FILE):
            df = pd.read_excel(AGENDA_FILE)
        else:
            df = pd.DataFrame(columns=["Evento", "Fecha", "Hora"])
        
        new_event = pd.DataFrame([{"Evento": event, "Fecha": date, "Hora": time}])
        df = pd.concat([df, new_event], ignore_index=True)
        df.to_excel(AGENDA_FILE, index=False)
        return f"Evento '{event}' agregado exitosamente para el {date} a las {time}."
    except ValueError:
        return "Error: Formato de fecha (YYYY-MM-DD) o hora (HH:MM) inválido."
    except Exception as e:
        return f"Error al agregar evento: {str(e)}"

def get_events(date: str) -> str:
    """Retrieves events for a specific date."""
    try:
        # Validate date format
        datetime.strptime(date, "%Y-%m-%d")
        
        if not os.path.exists(AGENDA_FILE):
             return "La agenda está vacía."

        df = pd.read_excel(AGENDA_FILE)
        # Ensure Date column is treated as string for comparison or standardizing format might be needed
        # The Excel might store it as datetime. Let's force string conversion for safe matching.
        # Assuming input date is YYYY-MM-DD
        
        # We need to handle how pandas reads the dates.
        # If saved as string, direct comparison works. If datetime, need to format.
        # For simplicity in this 'simple' agenda, let's treat everything as string or robustly match.
        
        # Filter
        events = df[df["Fecha"].astype(str) == date]
        
        if events.empty:
            return f"No hay eventos programados para el {date}."
        
        result = f"Eventos para el {date}:\n"
        for _, row in events.iterrows():
            result += f"- {row['Hora']}: {row['Evento']}\n"
        return result.strip()
    except ValueError:
        return "Error: Formato de fecha inválido. Use YYYY-MM-DD."
    except Exception as e:
        return f"Error al consultar eventos: {str(e)}"

def delete_event(event_name: str, date: str) -> str:
    """Deletes an event by name and date."""
    try:
        if not os.path.exists(AGENDA_FILE):
            return "La agenda no existe."
            
        df = pd.read_excel(AGENDA_FILE)
        
        # Check if event exists
        mask = (df["Evento"] == event_name) & (df["Fecha"].astype(str) == date)
        if df[mask].empty:
            return f"No se encontró el evento '{event_name}' en la fecha {date}."
            
        df = df[~mask]
        df.to_excel(AGENDA_FILE, index=False)
        return f"Evento '{event_name}' eliminado exitosamente de la fecha {date}."
        
    except Exception as e:
        return f"Error al eliminar evento: {str(e)}"

if __name__ == "__main__":
    initialize_agenda()
