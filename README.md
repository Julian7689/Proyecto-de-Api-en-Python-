# Clasificador de Mitigaciones MITRE ATT&CK

Proyecto  para clasificar controles/controles de seguridad frente a mitigaciones del framework MITRE ATT&CK.

**Estructura**
- `descarga.py`: Script principal que carga `mitigaciones_mitre.json`, genera embeddings con `sentence-transformers` y busca las mitigaciones más similares a un control.
- `mitigaciones_mitre.json`: Base de datos local con las mitigaciones (lista de objetos con `id`, `nombre`, `descripcion`).

**Requisitos**
- Python 3.8 o superior.
- Paquetes Python: `sentence-transformers`, `scikit-learn`, `numpy`.

Puedes instalarlos directamente (sin `requirements.txt`) usando PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install sentence-transformers scikit-learn numpy
```

O bien crear un `requirements.txt` con estas líneas y luego `pip install -r requirements.txt`:

```
sentence-transformers
scikit-learn
numpy
```

**Uso**
1. Asegúrate de tener el archivo `mitigaciones_mitre.json` en el mismo directorio que `descarga.py`.
2. Activa el entorno virtual (ver comandos arriba) e instala dependencias.
3. Ejecuta el script desde PowerShell:

```powershell
python descarga.py
```

El script cargará el modelo `all-MiniLM-L6-v2` de `sentence-transformers` (descarga la primera vez) y clasificará varios controles de ejemplo, imprimiendo las mitigaciones más relevantes y sus puntuaciones de similitud.

**Personalización**
- Para añadir o modificar controles de ejemplo edita la lista `controles` dentro de `descarga.py`.
- Cambia el parámetro `top_n` al llamar a `clasificador.clasificar_control(...)` para ajustar cuántas mitigaciones devuelve.

**Salida esperada**
El script imprime por cada control el ranking de mitigaciones más relevantes, con su `id`, `nombre`, una porción de su `descripcion` y la `similitud` (valor entre 0 y 1). Ejemplo (formato aproximado):

- `1 - M1037: Bloquear ejecución remota` — `Similitud: 0.8123 (81.23%)` — `Descripcion: ...`

**Notas y consejos**
- La primera ejecución descarga el modelo de lenguaje y puede tardar varios minutos según la conexión.
- Si trabajas en un entorno con GPU y deseas acelerar embeddings, configura `sentence-transformers` con PyTorch y CUDA conforme a su documentación.
- Si el archivo `mitigaciones_mitre.json` contiene muchos registros, generar embeddings puede consumir memoria; considera precomputarlos y guardarlos en disco si planeas uso repetido.

**Licencia y contacto**
Este repositorio contiene código de ejemplo. Adapta y reutiliza según tus necesidades.

Si necesitas ayuda adicional para crear `requirements.txt`, precomputar embeddings o adaptar el script a un pipeline más grande, dime y lo preparo.
