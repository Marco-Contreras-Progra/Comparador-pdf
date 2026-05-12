# Agente Lector de PDFs con K-Keywords

Este agente compara dos archivos PDF utilizando técnicas de **TF-IDF** para extraer las 250 palabras clave más relevantes, ignorando conectores (stop words) en español.

## Características
- Extracción de texto con PyMuPDF.
- Filtrado de palabras irrelevantes (NLTK).
- Visualización mediante Diagramas de Venn.
- Clasificación de relación: Mucho, Medio o Poco.

## Instalación
1. Clonar el repo.
2. Crear entorno virtual: `python3 -m venv .venv`
3. Instalar dependencias: `pip install -r requirements.txt`

## Uso
Modifica las rutas en `agente-pdf.py` y ejecuta:
`python agente-pdf.py`

se generara una imagen que muestre la interseccion con el diagrama de Venn y en el terminal mostrara los resultado de que tan parecidos son segun su clasificacion.

En el repo se encuentran unos pdf para poder utilizar el comparador:
Cocina.pdf
IA.pdf
Salud con IA.pdf

los cuales Salud con IA.pdf e IA.pdf tiene mucha relacion pero estos no tienen relacion con Cocina.pdf