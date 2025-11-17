# descargar_mitre.py
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

print("Descargando datos de MITRE ATT&CK...")

class ClasificadorMitigaciones:
    def __init__(self, archivo_mitigaciones="mitigaciones_mitre.json"):
        """Inicializamos el clasificador de mitigaciones cargando los datos"""
        print("Se carga el sistema de clasificaciones MITRE ATT&CK")

        print("-----" * 60)
        print("Cargando la base de datos MITRE...")
        with open(archivo_mitigaciones, "r", encoding="utf-8") as f:
            self.mitigaciones = json.load(f)
        print(f"Cargados {len(self.mitigaciones)} mitigaciones.")

        print("-----" * 60)
        print("Cargando el modelo de lenguaje")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        print("Modelo cargado.")


        print("-----" * 60)
        print("Generando embeddings de mitigaciones MITRE")
        self.embeddings_mitre = self._generar_embeddings_mitre()
        print("Embeddings generados")
        print("------" * 60)
        
    def _generar_embeddings_mitre(self):
        textos = []
        for mitigacion in self.mitigaciones:
            texto = f"{mitigacion['id']} {mitigacion['nombre']}: {mitigacion['descripcion']}"
            textos.append(texto)

        return self.model.encode(textos, show_progress_bar=True, convert_to_numpy=True)
    def clasificar_control(self, descripcion_control, top_n=3):
        embedding_control = self.model.encode([descripcion_control])  # Era self.modelo
        similitudes = cosine_similarity(embedding_control, self.embeddings_mitre)[0]
        indices_top = np.argsort(similitudes)[-top_n:][::-1]
        
        resultados = []
        for i, idx in enumerate(indices_top, 1):
            resultados.append({
                'ranking': i,
                'id': self.mitigaciones[idx]['id'],
                'nombre': self.mitigaciones[idx]['nombre'],
                'descripcion': self.mitigaciones[idx]['descripcion'],
                'similitud': float(similitudes[idx])
            })
        return resultados
# Funcion independiente con parametros correctos
def mostrar_resultados(control, resultados):
    """Muestra los resultados de la clasificacion de mitigaciones"""
    print("Control a clasificar: ")
    print(f" {control}")
    print(f"Top {len(resultados)} Las mitigaciones mas relevantes son:")
    print()

    for r in resultados:
        print(f"{r['ranking']} - {r['id']}: {r['nombre']}")
        print(f"   Similitud: {r['similitud']:.4f} ({r['similitud']*100:.2f}%)")
        print(f"   Descripcion: {r['descripcion'][:150]}")
        print()


def main():
    clasificador = ClasificadorMitigaciones()

    controles = [
        "Realizar capacitaciones anuales de concientización sobre phishing y ataques de ingeniería social",
        "Implementar autenticación multifactor (MFA) para todos los accesos administrativos",
        "Mantener actualizados todos los sistemas operativos y aplicaciones con los últimos parches de seguridad",
        "Segmentar la red en VLANs para aislar sistemas críticos",
        "Encriptar todos los datos sensibles en reposo y en tránsito"
    ]

    for c in controles:
        print("=====" * 40)
        print(f"Clasificando control: {c}")
        resultados = clasificador.clasificar_control(c, top_n=5)
        mostrar_resultados(c, resultados)

if __name__ == "__main__":
    main()