
# Primera Neurona

Un proyecto interactivo en Streamlit que visualiza el funcionamiento de una neurona artificial.

## Descripción

Esta aplicación educativa permite experimentar con el cálculo básico de una neurona artificial. Puedes ajustar entradas, pesos y sesgo para comprender cómo se procesa la información en redes neuronales.

## Características

- **Una entrada**: Neurona simple con una entrada y un peso
- **Dos entradas**: Suma ponderada de dos entradas
- **Tres entradas con sesgo**: Modelo completo con múltiples entradas y término de sesgo

## Requisitos

- Python 3.8+
- Streamlit
- Imagen de neurona (`data/neurona.webp`)

## Despliegue en Docker

1. Construye la imagen Docker:
```bash
docker-compose build
```

2. Ejecuta el contenedor:
```bash
docker-compose up
```
Abre tu navegador en `http://localhost:8501` y selecciona el número de entradas que deseas usar.

## Estructura

```
├── src/
│   ├── app.py
│   └── data/
│       └── neurona.webp
└── README.md
```

## Autor
© Cristina Vacas López - CPIFP Alan Turing

