from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
key = ""

documents = [
    "Akshay Patel is working as an Architect in Hyderabad. I have around 18+ years of experience in the IT industry. I am a Microsoft Certified Trainer since 2013. I got a 7 times C-Sharpcorner MVP award.",
]

credential = AzureKeyCredential(key)
client = TextAnalyticsClient(endpoint=endpoint, credential=credential)

response = client.recognize_entities(documents=documents)

response = client.recognize_entities(documents=documents)

for idx, doc in enumerate(response, start=1):
    text = documents[idx - 1]
    print(f"\nText {idx}: {text}")

    if doc.is_error:
        print(f"Error: {doc.error}")
        continue

    entities = "\n".join(
        f" - {ent.text} ({ent.category}, Confidence: {ent.confidence_score:.2f})"
        for ent in doc.entities
    )
    print(f"\nNamed Entities:\n{entities}")

'''
OUTPUT:

Text 1: Akshay Patel is working as an Architect in Hyderabad. I have around 18+ years of experience in the IT industry. I am a Microsoft Certified Trainer since 2013. I got a 7 times C-Sharpcorner MVP award.

Named Entities:
 - Akshay Patel (Person, Confidence: 1.00)
 - Architect (PersonType, Confidence: 0.99)
 - Hyderabad (Location, Confidence: 0.99)
 - 18+ years (Quantity, Confidence: 0.87)
 - IT (Skill, Confidence: 0.92)
 - Microsoft (Organization, Confidence: 0.96)
 - Trainer (PersonType, Confidence: 0.84)
 - since 2013. (DateTime, Confidence: 1.00)
 - 7 (Quantity, Confidence: 0.80)
 - Sharpcorner (PersonType, Confidence: 0.59)
 - MVP (PersonType, Confidence: 0.48)
'''