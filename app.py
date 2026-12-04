import streamlit as st
from database import (
    obtener_clientes,
    obtener_cliente_por_id,
    crear_cliente,
    actualizar_cliente,
    eliminar_cliente,
)

# ==========================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================
st.set_page_config(
    page_title="Gestión de Clientes CRUD",
    page_icon="👥",
    layout="wide",
)

st.title("👥 Sistema de Gestión de Clientes CRUD")
st.markdown("*Laboratorio SENA ADSO* | Streamlit + PostgreSQL")
st.divider()

# ==========================================
# MENÚ LATERAL (SIDEBAR)
# ==========================================
menu = st.sidebar.radio(
    "Seleccione una operación:",
    ["📋 Listar clientes", "➕ Registrar cliente", "✏️ Actualizar cliente", "🗑️ Eliminar cliente"],
)

# ==========================================
# VISTA 1: LISTAR CLIENTES (READ)
# ==========================================
if menu == "📋 Listar clientes":
    st.header("📋 Directorio de Clientes")
    clientes = obtener_clientes()

    if clientes:
        st.table(
            [
                {
                    "ID": c[0],
                    "Documento": c[1],
                    "Nombre Completo": c[2],
                    "Correo Electrónico": c[3],
                    "Teléfono": c[4] if c[4] else "-",
                    "Ciudad": c[5] if c[5] else "-",
                }
                for c in clientes
            ]
        )
        st.info(f"Total de clientes registrados: {len(clientes)}")
    else:
        st.warning("No hay clientes registrados en la base de datos.")

# ==========================================
# VISTA 2: CREAR CLIENTE (CREATE)
# ==========================================
elif menu == "➕ Registrar cliente":
    st.header("➕ Registrar Nuevo Cliente")

    with st.form("form_crear_cliente", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            documento = st.text_input("Número de documento *", max_chars=20)
            nombre = st.text_input("Nombre completo *", max_chars=100)
            correo = st.text_input("Correo electrónico *", max_chars=120)
        with col2:
            telefono = st.text_input("Teléfono / Celular", max_chars=20)
            ciudad = st.text_input("Ciudad de residencia", max_chars=60)

        enviado = st.form_submit_button("💾 Guardar cliente")

        if enviado:
            if not documento.strip() or not nombre.strip() or not correo.strip():
                st.error("Documento, nombre y correo son campos obligatorios.")
            elif "@" not in correo:
                st.error("Ingresa un correo electrónico válido.")
            else:
                exito = crear_cliente(
                    documento.strip(),
                    nombre.strip(),
                    correo.strip().lower(),
                    telefono.strip(),
                    ciudad.strip()
                )
                if exito:
                    st.success(f"Cliente '{nombre}' registrado exitosamente.")
                else:
                    st.error("Error al guardar. Verifica que el documento o correo no estén duplicados.")

# ==========================================
# VISTA 3: ACTUALIZAR CLIENTE (UPDATE)
# ==========================================
elif menu == "✏️ Actualizar cliente":
    st.header("✏️ Actualizar Datos del Cliente")
    clientes = obtener_clientes()

    if not clientes:
        st.warning("No hay clientes disponibles para actualizar.")
    else:
        opciones = {f"{c[0]} - {c[2]} (Doc: {c[1]})": c[0] for c in clientes}
        seleccion = st.selectbox("Seleccione el cliente a actualizar:", list(opciones.keys()))
        cliente_id = opciones[seleccion]

        cliente = obtener_cliente_por_id(cliente_id)

        if cliente:
            with st.form("form_actualizar_cliente"):
                col1, col2 = st.columns(2)
                with col1:
                    documento = st.text_input("Número de documento *", value=cliente[1], max_chars=20)
                    nombre = st.text_input("Nombre completo *", value=cliente[2], max_chars=100)
                    correo = st.text_input("Correo electrónico *", value=cliente[3], max_chars=120)
                with col2:
                    telefono = st.text_input("Teléfono", value=cliente[4] if cliente[4] else "", max_chars=20)
                    ciudad = st.text_input("Ciudad", value=cliente[5] if cliente[5] else "", max_chars=60)

                enviado = st.form_submit_button("🔄 Actualizar cliente")

                if enviado:
                    if not documento.strip() or not nombre.strip() or not correo.strip():
                        st.error("Documento, nombre y correo son obligatorios.")
                    elif "@" not in correo:
                        st.error("Ingresa un correo electrónico válido.")
                    else:
                        exito = actualizar_cliente(
                            cliente_id,
                            documento.strip(),
                            nombre.strip(),
                            correo.strip().lower(),
                            telefono.strip(),
                            ciudad.strip()
                        )
                        if exito:
                            st.success(f"Cliente ID {cliente_id} actualizado exitosamente.")
                        else:
                            st.error("Error al actualizar. Revisa la conexión o duplicados.")

# ==========================================
# VISTA 4: ELIMINAR CLIENTE (DELETE)
# ==========================================
elif menu == "🗑️ Eliminar cliente":
    st.header("🗑️ Eliminar Cliente")
    clientes = obtener_clientes()

    if not clientes:
        st.warning("No hay clientes disponibles para eliminar.")
    else:
        opciones = {f"{c[0]} - {c[2]} ({c[3]})": c[0] for c in clientes}
        seleccion = st.selectbox("Seleccione el cliente a eliminar:", list(opciones.keys()))
        cliente_id = opciones[seleccion]

        cliente = obtener_cliente_por_id(cliente_id)

        if cliente:
            st.markdown(f"""
            *Cliente seleccionado para eliminar:*
            * *Documento:* {cliente[1]}
            * *Nombre:* {cliente[2]}
            * *Correo:* {cliente[3]}
            * *Teléfono:* {cliente[4] if cliente[4] else '-'}
            * *Ciudad:* {cliente[5] if cliente[5] else '-'}
            """)
            st.warning("⚠️ Esta acción es permanente y no se puede deshacer.")

            if st.button("🚨 Confirmar eliminación"):
                exito = eliminar_cliente(cliente_id)
                if exito:
                    st.success(f"Cliente ID {cliente_id} eliminado exitosamente.")
                    st.rerun()
                else:
                    st.error("Error al eliminar. Revisa la conexión a la base de datos.")

# ==========================================
# PIE DE PÁGINA
# ==========================================
st.sidebar.divider()
st.sidebar.caption("Laboratorio CRUD SENA ADSO 2026")