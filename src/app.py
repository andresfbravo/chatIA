import streamlit as st
from src.agent import get_agent_executor
from langchain_core.messages import HumanMessage, AIMessage

def main():
    st.set_page_config(page_title="Asistente de Agenda IA", page_icon="📅")
    st.title("📅 Asistente de Agenda IA")
    st.markdown("Gestiona tus eventos con lenguaje natural.")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Initialize Agent
    if "agent" not in st.session_state:
        st.session_state.agent = get_agent_executor()

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Escribe tu solicitud (ej: Agendar reunión mañana a las 10am)"):
        # Display user message in chat message container
        st.chat_message("user").markdown(prompt)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Get response from agent
        with st.chat_message("assistant"):
            with st.spinner("Procesando..."):
                try:
                    response = st.session_state.agent.invoke({"input": prompt})
                    agent_response = response["output"]
                    st.markdown(agent_response)
                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": agent_response})
                except Exception as e:
                    st.error(f"Ocurrió un error: {e}")

if __name__ == "__main__":
    main()
