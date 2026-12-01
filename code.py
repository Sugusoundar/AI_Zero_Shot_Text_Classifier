!pip install -q tranformers torch

from transformers import pipeline
import torch

classifier=pipeline("zero-shot-classification",model="")
print("Zero-shot AI text classifier is ready")

candidate_labels=[
"Technology",
"Education",
"Sports",
"Business",
"Health",
"Entertainment"]

def classifier_text(text,labels=candidate_labels):
    if not text.strip():
        print("Enter a text")
        return
    result=classifier(text,candidate_labels=labels,hypothesis_template="This text is about {}.")
    print("\nInput:", result["Sequence"])
    print("\n AI predictions")
    for label,score in zip(result["labels"],result["scores"]):
        print(f"{label:},{score*100:.2f%}")
    print("\n Best Category:",result["labels"][0])
    return result

while True:
   user_text=input("\n Enter the text(or type exit)")
   if user_text.lower()=="exit":
        print("Thankyou")
        break
   classifier_text(user_text)
