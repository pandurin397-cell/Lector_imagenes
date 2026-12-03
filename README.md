# Clasificador de Imágenes

Es una aplicación basada en el siguiente modelo desarrollado por Google: [`google/vit-base-patch16-224`](https://huggingface.co/google/vit-base-patch16-224).

## Localmente

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Para ingresar a la aplicación, abre la liga que produce el código y sube tu imagen. El modelo es descargado desde Hugging Face.
