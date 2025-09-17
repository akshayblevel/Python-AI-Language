from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
key = ""

documents = [
    "Hello Everyone, I am Akshaykumar Patel. My email address is akshayblevel@gmail.com and my mobile number is 9999999999."
]

client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))

pii_response = client.recognize_pii_entities(documents=documents)

for idx, pii_doc in enumerate(pii_response, start=1):
    if pii_doc.is_error:
        print(f"Error in document {idx}: {pii_doc.error}")
        continue

    print(f"\n Text: {documents[idx - 1]}")
    print(" Detected PII Entities:")
    for entity in pii_doc.entities:
        print(f" - {entity.text} ({entity.category}, Confidence: {entity.confidence_score:.2f})")

'''
OUTPUT:

Text: Hello Everyone, I am Akshaykumar Patel. My email address is akshayblevel@gmail.com and my mobile number is 9999999999.
Detected PII Entities:
 - Akshaykumar Patel (Person, Confidence: 1.00)
 - akshayblevel@gmail.com (Email, Confidence: 0.80)
 - 9999999999 (PhoneNumber, Confidence: 0.80)
'''