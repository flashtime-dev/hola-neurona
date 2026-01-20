import streamlit as st

st.title('¡Hola, primera neurona!')
#st.image("data/neurona.webp", width=400)
st.image("src/data/neurona.webp", width=400)
st.write("Una neurona es una unidad básica de procesamiento en una red neuronal artificial. Recibe entradas, las procesa y produce una salida basada en los pesos asignados a cada entrada.")
st.write("En este ejemplo tienes una neurona con diferentes entradas, selecciona la seccion con la cantidad de entradas deseada.")

# Tabs de entradas
tab1, tab2, tab3 = st.tabs(["Una Entrada", "Dos Entradas", "Tres Entradas y sesgo"])
with tab1:
    st.header("Neurona con una entrada y un peso")
    entrada1 = st.number_input("Entrada 1", value=0.0)
    peso1 = st.slider("Peso 1", value=0.0, max_value=10.0)
    salida1 = entrada1 * peso1
    if st.button("Calcular Salida", key='calc_tab1'):
        st.write(f"Salida: {salida1}")

with tab2:
    st.header("Neurona con dos entradas")
    # dos columnas para entradas y pesos
    col1, col2 = st.columns(2)
    with col1:
        entrada1 = st.number_input("Entrada 1", value=0.0, key='e1_tab2')
        peso1 = st.slider("Peso 1", value=0.0, max_value=10.0, key='p1_tab2')
    with col2:
        entrada2 = st.number_input("Entrada 2", value=0.0, key='e2_tab2')
        peso2 = st.slider("Peso 2", value=0.0, max_value=10.0, key='p2_tab2')
    salida2 = (entrada1 * peso1) + (entrada2 * peso2)
    if st.button("Calcular Salida", key='calc_tab2'):
        st.write(f"Salida: {salida2}")

with tab3:
    st.header("Neurona con tres entradas y sesgo")
    col1, col2, col3 = st.columns(3)
    with col1:
        entrada1 = st.number_input("Entrada 1", value=0.0, key='e1_tab3')
        peso1 = st.slider("Peso 1", value=0.0, max_value=10.0, key='p1_tab3')
    with col2:
        entrada2 = st.number_input("Entrada 2", value=0.0, key='e2_tab3')
        peso2 = st.slider("Peso 2", value=0.0, max_value=10.0, key='p2_tab3')
    with col3:
        entrada3 = st.number_input("Entrada 3", value=0.0, key='e3_tab3')
        peso3 = st.slider("Peso 3", value=0.0, max_value=10.0, key='p3_tab3')
    sesgo = st.number_input("Sesgo", value=0.0, key='sesgo_tab3')
    salida3 = (entrada1 * peso1) + (entrada2 * peso2) + (entrada3 * peso3) + sesgo
    if st.button("Calcular Salida", key='calc_tab3'):
        st.write(f"Salida: {salida3}")

st.write("© Cristina Vacas López - CPIFP Alan Turing")