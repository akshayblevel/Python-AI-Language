from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
api_key = ""
project_name = "akkicustomner"
deployment_name = "akkicustomnerdeployment"

client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(api_key))

documents = [
    "Many students stying in CGR International School, Hyderabad from 2021.",
]

poller = client.begin_recognize_custom_entities(
    documents=documents,
    project_name=project_name,
    deployment_name=deployment_name
)

result = poller.result()

for idx, doc in enumerate(result):
    print(f"\nDocument {idx + 1}: {documents[idx]}")
    if doc.is_error:
        print(f"Error: {doc.error}")
    else:
        for entity in doc.entities:
            print(f" - {entity.text} ({entity.category}, Confidence: {entity.confidence_score:.2f})")

'''
OUTPUT:

Document 1: Many students stying in CGR International School, Hyderabad from 2021.
 - CGR International School (SchoolName, Confidence: 0.97)
 - Hyderabad (City, Confidence: 0.99)
 - 2021 (Year, Confidence: 1.00)
'''
