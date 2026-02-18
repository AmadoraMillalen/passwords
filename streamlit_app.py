import streamlit as st
import bcrypt

st.set_page_config(
    page_title="Generador de Hash de Contraseñas",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Generador de Hash Seguro para Contraseñas")
st.markdown("""
Esta aplicación genera un hash bcrypt seguro para usar con `streamlit-authenticator`.
El hash es lo que debes guardar en tu archivo `config.yaml`.
""")

st.divider()

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Ingresa la contraseña")

    password = st.text_input(
        "Contraseña:",
        type="password",
        placeholder="Escribe la contraseña",
        key="password_input"
    )
    
    password_confirm = st.text_input(
        "Confirmar contraseña:",
        type="password",
        placeholder="Vuelve a escribir la contraseña",
        key="password_confirm"
    )
    
    generar = st.button("🔨 Generar Hash", type="primary", use_container_width=True)

with col2:
    st.subheader("ℹ️ Instrucciones")
    st.info("""
    1. Escribe la contraseña deseada
    2. Confírmala en el segundo campo
    3. Presiona 'Generar Hash'
    4. Copia el hash generado
    5. Pégalo en tu config.yaml
    """)
    
    st.caption("⚠️ Las contraseñas no coincidirán si tienen espacios extras.")

st.divider()
st.subheader("✅ Resultado")


if generar:
    if not password or not password_confirm:
        st.error("❌ Por favor, completa ambos campos")
    elif password != password_confirm:
        st.error("❌ Las contraseñas no coinciden")
        

        with st.expander("🔍 Debug (verificar caracteres)"):
            st.write(f"Primera contraseña: '{password}' (longitud: {len(password)})")
            st.write(f"Segunda contraseña: '{password_confirm}' (longitud: {len(password_confirm)})")
            st.caption("Verifica si hay espacios extras o diferencias")
    else:

        with st.spinner("Generando hash seguro..."):
            salt = bcrypt.gensalt()
            hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
            hash_str = hashed.decode('utf-8')
        
        st.success("¡Hash generado exitosamente!")
        
        tab1, tab2 = st.tabs(["Para copiar", "Ejemplo en YAML"])
        
        with tab1:
            st.markdown("**Hash generado:**")
            st.code(hash_str, language="text")

            st.markdown(f"""
            <button onclick="navigator.clipboard.writeText('{hash_str}')" 
                    style="background-color: #4CAF50; color: white; padding: 10px 20px; 
                           border: none; border-radius: 5px; cursor: pointer;">
                📋 Copiar Hash
            </button>
            """, unsafe_allow_html=True)
        
        with tab2:
            st.markdown("**Así se vería en tu config.yaml:**")
            st.code(f"""
credentials:
  usernames:
    ejemplo.usuario:
      name: "Nombre del Usuario"
      password: "{hash_str}"
      """, language="yaml")
            
            st.info(f"El usuario usará la contraseña: **'{password}'**")
        
        # Mostrar detalles adicionales
        with st.expander("Detalles técnicos del hash"):
            st.write(f"**Algoritmo:** bcrypt")
            st.write(f"**Longitud del hash:** {len(hash_str)} caracteres")
            st.write(f"**Salt incluido:** Sí (primeros caracteres del hash)")

# Sección de ayuda
with st.expander("¿Cómo usar este hash en tu app?"):
    st.markdown("""
    
    1. **Genera un hash** para cada contraseña de usuario
    2. **Copia el hash** generado
    3. **Pega en tu config.yaml** así:
    
    ```yaml
    credentials:
      usernames:
        nombre.usuario:
          name: "Nombre Completo"
          password: "$2b$12$hash.generado.aqui..."
    ```
    
    4. **El usuario usará la contraseña en texto plano** (la que ingresaste)
    
    ### Importante:
    - Nunca guardes contraseñas en texto plano en tu repositorio
    - El hash es seguro y puede compartirse en GitHub
    - Cada hash es único aunque la contraseña sea la misma
    """)

# Footer
st.divider()
st.caption("""
 **App segura** - El hash se genera localmente y no se almacena en ningún servidor.
Versión 1.0 | Creada para streamlit-authenticator
""")

# Verificación rápida de bcrypt (opcional)
if st.checkbox("🔍 Verificar una contraseña con hash existente"):
    st.subheader("Verificar contraseña")
    
    col_v1, col_v2 = st.columns(2)
    
    with col_v1:
        test_password = st.text_input("Contraseña a verificar:", type="password", key="verify_pass")
    
    with col_v2:
        test_hash = st.text_input("Hash existente:", placeholder="$2b$12$...", key="verify_hash")
    
    if st.button("Verificar", key="verify_btn"):
        if test_password and test_hash:
            try:
                if bcrypt.checkpw(test_password.encode('utf-8'), test_hash.encode('utf-8')):
                    st.success("✅ ¡Contraseña CORRECTA! El hash coincide.")
                else:
                    st.error("❌ Contraseña INCORRECTA. El hash NO coincide.")
            except Exception as e:
                st.error(f"Error al verificar: {e}")
                st.info("Asegúrate de que el hash sea válido (empieza con $2b$)")
