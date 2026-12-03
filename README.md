# Image Classifier

A simple Gradio app that classifies uploaded images with the Hugging Face model [`google/vit-base-patch16-224`](https://huggingface.co/google/vit-base-patch16-224).

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open the local URL printed by Gradio and upload an image. The model is downloaded from Hugging Face the first time the app runs.
