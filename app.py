import gradio as gr
from transformers import pipeline


classifier = pipeline(
    "image-classification",
    model="google/vit-base-patch16-224",
)


def classify_image(image):
    if image is None:
        return {}

    predictions = classifier(image)
    return {prediction["label"]: prediction["score"] for prediction in predictions}


demo = gr.Interface(
    fn=classify_image,
    inputs=gr.Image(type="pil", label="Upload an image"),
    outputs=gr.Label(num_top_classes=5, label="Predictions"),
    title="Image Classifier",
    description="Classify an image with Google's ViT base patch-16 model.",
)


if __name__ == "__main__":
    demo.launch()
