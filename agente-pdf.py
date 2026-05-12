import fitz  # PyMuPDF
import matplotlib.pyplot as plt
from matplotlib_venn import venn2
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords

# Descargar conectores en español
nltk.download('stopwords', quiet=True)
STOP_WORDS_ESP = list(stopwords.words('spanish'))

class AgenteLectorPro:
    def __init__(self, k_keywords=250):
        self.k = k_keywords
        # Configuramos el vectorizador con los stop words
        self.vectorizer = TfidfVectorizer(
            stop_words=STOP_WORDS_ESP, 
            max_features=self.k
        )

    def extraer_limpiar(self, ruta_pdf):
        doc = fitz.open(ruta_pdf)
        texto = " ".join([pag.get_text().lower() for pag in doc])
        if not texto.strip():
            raise ValueError(f"El archivo {ruta_pdf} parece estar vacío o es una imagen sin OCR.")
        return texto

    def analizar_y_comparar(self, texto1, texto2):
        # Extraemos las palabras clave usando TF-IDF
        tfidf_matrix = self.vectorizer.fit_transform([texto1, texto2])
        feature_names = self.vectorizer.get_feature_names_out()
        
        dense = tfidf_matrix.todense().tolist()
        
        # Creamos los sets de palabras relevantes
        keywords_1 = {feature_names[i] for i, val in enumerate(dense[0]) if val > 0}
        keywords_2 = {feature_names[i] for i, val in enumerate(dense[1]) if val > 0}
        
        # Intersección
        interseccion = keywords_1.intersection(keywords_2)
        
        # Calculamos la similitud basada en la proporción de palabras compartidas
        # sobre el total de palabras clave únicas encontradas
        total_unicas = len(keywords_1.union(keywords_2))
        score = len(interseccion) / total_unicas if total_unicas > 0 else 0
        
        if score > 0.15:
            relacion = "Mucho"
        elif score > 0.05:
            relacion = "Medio"
        else:
            relacion = "Poco"
            
        return relacion, keywords_1, keywords_2, score

    def graficar_venn(self, set1, set2, nombre1="PDF 1", nombre2="PDF 2"):
         plt.figure(figsize=(10, 7))
         v = venn2([set1, set2], (nombre1, nombre2))
        
         plt.title(f"Intersección de Keywords (Top {self.k})", fontsize=14)
        
         comunes = list(set1.intersection(set2))
         if comunes:
            texto_comunes = "\n".join(comunes[:10])
            plt.annotate(f"Comunes:\n{texto_comunes}", xy=(0, -0.7), 
                         xycoords='axes fraction', va='bottom', fontsize=9, 
                         bbox=dict(boxstyle="round", fc="white", ec="gray"))
        
        # --- CAMBIO AQUÍ: GUARDAR EN LUGAR DE MOSTRAR ---
         nombre_salida = "resultado_comparacion.png"
         plt.savefig(nombre_salida)
         print(f"\n[INFO] Gráfico guardado como: {nombre_salida}")
         plt.close() #

if __name__ == "__main__":
    # --- CONFIGURACIÓN MANUAL DE RUTAS ---
    ruta_1 = "Salud con IA.pdf" 
    ruta_2 = "IA.pdf"

    agente = AgenteLectorPro(k_keywords=250)

    try:
        print(f"Leyendo archivos: {ruta_1} y {ruta_2}...")
        t1 = agente.extraer_limpiar(ruta_1)
        t2 = agente.extraer_limpiar(ruta_2)

        veredicto, keys1, keys2, score = agente.analizar_y_comparar(t1, t2)

        print("\n" + "="*30)
        print(f"RESULTADO: {veredicto}")
        print(f"Puntaje de similitud (0-1): {score:.4f}")
        print(f"Keywords compartidas: {len(keys1.intersection(keys2))}")
        print("="*30)

        # Ahora la función ya existe dentro de la clase
        agente.graficar_venn(keys1, keys2, nombre1=ruta_1, nombre2=ruta_2)

    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")