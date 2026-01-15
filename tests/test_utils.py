from src import utils
import os
import pandas as pd

def test_workflow():
    print("Testing Workflow...")
    
    # 1. Initialize
    utils.initialize_agenda()
    assert os.path.exists(utils.AGENDA_FILE), "Agenda file should exist."
    print("Initialization check passed.")

    # 2. Add Event
    response = utils.add_event("Cita Médica", "2024-12-01", "08:00")
    print(f"Add response: {response}")
    assert "agregado exitosamente" in response, "Failed to add event."

    # Verify content
    df = pd.read_excel(utils.AGENDA_FILE)
    assert not df.empty, "DataFrame should not be empty."
    assert "Cita Médica" in df["Evento"].values, "Event not found in DataFrame."

    # 3. Get Events
    events_msg = utils.get_events("2024-12-01")
    print(f"Get events response:\n{events_msg}")
    assert "Cita Médica" in events_msg, "Event should be listed."
    
    # 4. Delete Event
    del_response = utils.delete_event("Cita Médica", "2024-12-01")
    print(f"Delete response: {del_response}")
    assert "eliminado exitosamente" in del_response, "Failed to delete event."
    
    # Verify deletion
    df = pd.read_excel(utils.AGENDA_FILE)
    if not df.empty:
        assert "Cita Médica" not in df["Evento"].values, "Event should be deleted."

    print("\nAll tests passed!")

if __name__ == "__main__":
    test_workflow()
