import streamlit as st 
from components.sidebar import update_conversation_title, init_session_state
from services.call_api import ask_api


def chat_container():
    init_session_state()
    # AREA PRINCIPAL - CHAT
    current_conv = st.session_state.conversations[st.session_state.current_conversation_id]

    #st.title(current_conv['title'])


    # Mostrar mensajes 
    for message in current_conv['messages']:
        with st.chat_message(message['role']):
            st.markdown(message['content'])

    # Input de usuario 
    if prompt := st.chat_input('Escribe tu mensaje...'):
        # Agregar mensaje usuario
        current_conv['messages'].append({'role':'user', 'content':prompt})
        
        # Actualizar titulo si es el primer mensaje
        if len(current_conv['messages']) == 1:
            update_conversation_title()
        
        # Mostrar mensaje usuario
        with st.chat_message('user'):
            st.markdown(prompt)
        
        
        # Simular respuesta del asistente (aquí conectarías tu LLM)
        with st.chat_message("assistant"):
            response = ask_api(prompt)
            #response = f"Respuesta a: {prompt}"  # Reemplazar con llamada real a tu modelo
            st.markdown(response)
            
            # Agregar respuesta al historial
            current_conv["messages"].append({"role": "assistant", "content": response})
        
        # Forzar actualización para mostrar cambios en sidebar (título)
        if len(current_conv["messages"]) <= 2:
            st.rerun()