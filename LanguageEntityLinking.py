from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
key = ""

documents = [
    "Akshay Patel is working as an Architect in Hyderabad. I have around 18+ years of experience in the IT industry. I am a Microsoft Certified Trainer since 2013. I got a 7 times C-Sharpcorner MVP award."
]

credential = AzureKeyCredential(key)
client = TextAnalyticsClient(endpoint=endpoint, credential=credential)

response = client.recognize_linked_entities(documents=documents)

for idx, doc in enumerate(response, start=1):
    text = documents[idx - 1]
    print(f"\nText {idx}: {text}")

    if doc.is_error:
        print(f"Error: {doc.error}")
        continue

    print("\nLinked Entities:")
    for entity in doc.entities:
        matches = "\n".join(
            f"     > '{m.text}' (Confidence: {m.confidence_score:.2f})"
            for m in entity.matches
        )
        print(
            f" - Name  : {entity.name}\n"
            f"   ID    : {entity.data_source_entity_id}\n"
            f"   URL   : {entity.url}\n"
            f"   Source: {entity.data_source}\n"
            f"   Matches:\n{matches}"
        )

'''
OUTPUT:

Text 1: Akshay Patel is working as an Architect in Hyderabad. I have around 18+ years of experience in the IT industry. I am a Microsoft Certified Trainer since 2013. I got a 7 times C-Sharpcorner MVP award.

Linked Entities:
 - Name  : Architecture
   ID    : Architecture
   URL   : https://en.wikipedia.org/wiki/Architecture
   Source: Wikipedia
   Matches:
     > 'Architect' (Confidence: 0.00)
 - Name  : Hyderabad
   ID    : Hyderabad
   URL   : https://en.wikipedia.org/wiki/Hyderabad
   Source: Wikipedia
   Matches:
     > 'Hyderabad' (Confidence: 0.10)
 - Name  : Information technology
   ID    : Information technology
   URL   : https://en.wikipedia.org/wiki/Information_technology
   Source: Wikipedia
   Matches:
     > 'IT industry' (Confidence: 0.39)
 - Name  : Microsoft Certified Professional
   ID    : Microsoft Certified Professional
   URL   : https://en.wikipedia.org/wiki/Microsoft_Certified_Professional
   Source: Wikipedia
   Matches:
     > 'Microsoft Certified' (Confidence: 0.71)
 - Name  : Athletic trainer
   ID    : Athletic trainer
   URL   : https://en.wikipedia.org/wiki/Athletic_trainer
   Source: Wikipedia
   Matches:
     > 'Trainer' (Confidence: 0.03)
 - Name  : Major League Baseball Most Valuable Player Award
   ID    : Major League Baseball Most Valuable Player Award
   URL   : https://en.wikipedia.org/wiki/Major_League_Baseball_Most_Valuable_Player_Award
   Source: Wikipedia
   Matches:
     > 'MVP award' (Confidence: 0.04)
'''