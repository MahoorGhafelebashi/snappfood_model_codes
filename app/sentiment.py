import torch
from transformers import BertTokenizer, BertForSequenceClassification

MODEL_PATH = "./my_parsbert_model"

device = torch.device("cpu")

tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)

model = BertForSequenceClassification.from_pretrained(MODEL_PATH)

model.to(device)
model.eval()

label_map = {
    0: "منفی",
    1: "خنثی",
    2: "مثبت"
}


def predict_sentiment(text):

    inputs = tokenizer(
        str(text),
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=64
    )

    inputs = {
        k: v.to(device)
        for k, v in inputs.items()
    }

    with torch.no_grad():

        outputs = model(**inputs)

        probs = torch.softmax(
            outputs.logits,
            dim=1
        )

        pred = torch.argmax(
            probs,
            dim=1
        ).item()

        confidence = float(
            probs[0][pred]
        )

    return {
        "label": label_map[pred],
        "confidence": round(confidence, 4)
    }