from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
import json

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
key = ""


input_texts = [
    "બધાને નમસ્તે, કેમ છો?"
]
credential = AzureKeyCredential(key)
client = TextAnalyticsClient(endpoint=endpoint, credential=credential)

response = client.detect_language(documents=input_texts)

print(json.dumps([doc.__dict__ for doc in response], indent=2, default=str))

for idx, doc in enumerate(response, start=1):
    if doc.is_error:
        print(f"Error detecting language for doc {idx}: {doc.error}")
        continue

    lang = doc.primary_language
    print(
        f"Text: {input_texts[idx - 1]}\n"
        f"Detected Language: {lang.name} "
        f"(ISO: {lang.iso6391_name}, Confidence: {lang.confidence_score:.2f})\n"
    )

'''
OUTPUT:

[
  {
    "id": "0",
    "primary_language": "{'name': 'Gujarati', 'iso6391_name': 'gu', 'confidence_score': 1.0}",
    "warnings": [],
    "statistics": null,
    "is_error": false,
    "kind": "LanguageDetection"
  }
]
Text: બધાને નમસ્તે, કેમ છો?
Detected Language: Gujarati (ISO: gu, Confidence: 1.00)
'''