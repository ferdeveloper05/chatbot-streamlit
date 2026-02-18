import streamlit as st
from PIL import Image
import uuid


def init_session_state():
    # Inicializacion de session_state
    if "conversations" not in st.session_state:
        st.session_state.conversations = {}
        
        # Crear primera conversacion
        first_id = str(uuid.uuid4())
        st.session_state.conversations[first_id] = {
            'title': 'Nueva conversacion',
            'messages': []
        }
        st.session_state.current_conversation_id = first_id


    if "current_conversation_id" not in st.session_state:
        st.session_state.current_conversation_id = list(st.session_state.conversations.keys())[0]

# Funcion para cambiar de conversasion
def switch_conversation(conv_id):
    st.session_state.current_conversation_id = conv_id

# Funcion para crear nueva conversacion
def create_new_conversation():
    new_id = str(uuid.uuid4())
    st.session_state.conversations[new_id] = {
        'title': 'Nueva conversacion', 
        'messages': []
    }
    st.session_state.current_conversation_id = new_id
    st.rerun()
    
# Funcion para renombrar conversacion (basado en primer mensaje)
def update_conversation_title():
    current_conv = st.session_state.conversations[st.session_state.current_conversation_id]
    if current_conv['messages']:
        first_msg = current_conv['messages'][0]['content']
        # Tomar los primeros 20 caracteres como titulo
        title = first_msg[:20] + "..." if len(first_msg) > 20 else first_msg
        # Preguntar a un LLM
        current_conv['title'] = title

# Sidebar de la interfaz
def sidebar_custom():
    # Llamar al session_state
    init_session_state()
    
    # Logo del sidebar 
    try:
        logo = Image.open('assets/logos/deepseek-color1.png')
        st.logo(image=logo, size='large')
    except FileNotFoundError as e:
        st.warning('Logo no encontrado')
    
    # Iniciando el evento del sidebar
    with st.sidebar:
        # Boton de nueva conversacion
        if st.button('Nueva conversacion', use_container_width=True, type='primary'):
            create_new_conversation()
        st.divider()
        
        # Listar conversaciones ordenadas por fecha (mas reciente arriba)
        sorted_convs = sorted(
            st.session_state.conversations.items(),  
            reverse=True
        )

        for conv_id, conv_data in sorted_convs:
            #Determinar si es la conversacion activa
            
            is_active = conv_id == st.session_state.current_conversation_id
            
            # Estilo diferente para la conversacion activa
            button_type = 'secondary' if is_active else 'tertiary'
            
            # Crear boton para cada conversacion
            if st.button(
                f"💬 {conv_data['title']}", 
                key=f"conv_{conv_id}",
                use_container_width=True,
                type=button_type,
                on_click=switch_conversation,
                args=(conv_id,)
            ):
                pass