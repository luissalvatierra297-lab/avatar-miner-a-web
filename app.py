import streamlit as st
import edge_tts
import asyncio
import os

# Configuración de la página
st.set_page_config(page_title="Mi Avatar IA", page_icon="🤖")

# Estilo CSS para centrar y darle look innovador
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: white;
    }
    .avatar-container {
        display: flex;
        justify_content: center;
        margin-bottom: 20px;
    }
    img {
        border-radius: 15px;
        border: 2px solid #00d4b3;
        box-shadow: 0 0 20px rgba(0, 212, 179, 0.5);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 Presentador Virtual de Minería")
st.write("Escribe lo que quieras que diga el experto:")

# --- LÓGICA DE AUDIO ---
async def generar_audio(texto, voz="es-PE-CamilaNeural"):
    comunicar = edge_tts.Communicate(texto, voz)
    archivo_salida = "audio_temp.mp3"
    await comunicar.save(archivo_salida)
    return archivo_salida

# --- INTERFAZ ---
texto_input = st.text_area("Guion:", "La minería informal es un desafío, pero la ingeniería tiene la solución.")

# Selector de Estado (Simulación de animación)
if 'hablando' not in st.session_state:
    st.session_state['hablando'] = False

col1, col2, col3 = st.columns([1,2,1])

with col2:
    # Espacio para el Avatar
    placeholder_imagen = st.empty()
    
    # Mostrar imagen inicial
    if not st.session_state['hablando']:
        placeholder_imagen.image("avatar_callado.png", width=300)
    else:
        placeholder_imagen.image("avatar_hablando.gif", width=300)

# Botón para hablar
if st.button("🗣️ Hablar"):
    if texto_input:
        st.session_state['hablando'] = True
        # Actualizar visualmente a GIF
        placeholder_imagen.image("avatar_hablando.gif", width=300)
        
        # Generar audio
        with st.spinner("Generando voz neuronal..."):
            archivo_audio = asyncio.run(generar_audio(texto_input))
        
        # Reproducir audio
        st.audio(archivo_audio, format="audio/mp3", autoplay=True)
        
        # Nota: En Streamlit web, volver a la imagen estática automáticamente 
        # es complejo sin Javascript, así que dejamos el gif mientras se reproduce.
        st.success("Reproduciendo...")
    else:
        st.warning("Por favor escribe algo.")

# Pie de página
st.markdown("---")
st.caption("Generado con Python (Streamlit + EdgeTTS)")