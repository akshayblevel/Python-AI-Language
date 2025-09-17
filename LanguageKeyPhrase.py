from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
key = ""

documents = [
    "Akshay Patel is working as an Architect in Hyderabad. I have around 18+ years of experience in the IT industry. I am a Microsoft Certified Trainer since 2013. I got a 7 times C-Sharpcorner MVP award.",
]

credential = AzureKeyCredential(key)
client = TextAnalyticsClient(endpoint=endpoint, credential=credential)

response = client.extract_key_phrases(documents=documents)

for idx, doc in enumerate(response, start=1):
    text = documents[idx - 1]
    print(f"\nText {idx}: {text}")

    if doc.is_error:
        print(f"Error: {doc.error}")
        continue

    key_phrases = "\n".join(f" - {phrase}" for phrase in doc.key_phrases)
    print(f"\nKey Phrases:\n{key_phrases}")

'''
OUTPUT:

Text 1: Akshay Patel is working as an Architect in Hyderabad. I have around 18+ years of experience in the IT industry. I am a Microsoft Certified Trainer since 2013. I got a 7 times C-Sharpcorner MVP award.

Key Phrases:
 - 7 times C-Sharpcorner MVP award
 - Microsoft Certified Trainer
 - Akshay Patel
 - 18+ years
 - IT industry
 - Architect
 - Hyderabad
 - experience
'''
