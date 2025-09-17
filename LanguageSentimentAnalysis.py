# pip install azure-ai-textanalytics
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
key = ""

documents = [
    "I am Akshaykumar Patel, Doing good.",
    "I am learing AI & ML, however I am not good in this tech yet."
]

credential = AzureKeyCredential(key)
client = TextAnalyticsClient(endpoint=endpoint, credential=credential)

response = client.analyze_sentiment(documents=documents)

for idx, doc in enumerate(response):
    if not doc.is_error:
        print(f"Text: {documents[idx]}")
        print(f"Sentiment: {doc.sentiment}")
        print(f"Confidence Scores:")
        print(f"Positive={doc.confidence_scores.positive:.2f}")
        print(f"Neutral={doc.confidence_scores.neutral:.2f}")
        print(f"Negative={doc.confidence_scores.negative:.2f}")
    else:
        print(f"Exception: {idx + 1}: {doc.error}")

'''
OUTPUT:

Text: I am Akshaykumar Patel, Doing good.
Sentiment: positive
Confidence Scores:
Positive=0.92
Neutral=0.08
Negative=0.00

Text: I am learing AI & ML, however I am not good in this tech yet.
Sentiment: neutral
Confidence Scores:
Positive=0.00
Neutral=0.62
Negative=0.38
'''