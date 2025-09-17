from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
key = ""

document = """
Akshay Patel is working as an Architect in Hyderabad. I have around 18+ years of experience in the IT industry. 
I am a Microsoft Certified Trainer since 2013. I got a 7 times C-Sharpcorner MVP award.
"""
credential = AzureKeyCredential(key)
client = TextAnalyticsClient(endpoint=endpoint, credential=credential)

summary_poller = client.begin_abstract_summary(
    documents=[document],
    sentence_count=3
)

summary_results = summary_poller.result()

for idx, summary_doc in enumerate(summary_results, start=1):
    if summary_doc.is_error:
        print(f"Error in document {idx}: {summary_doc.error}")
        continue

    print(f"\nSummary for document {idx}:")
    for sentence in summary_doc.summaries:
        print(f"- {sentence.text}")

'''
OUTPUT:

Summary for document 1:
- Akshay Patel is an accomplished Architect based in Hyderabad, showcasing a significant professional background. 
With over 18 years of experience in the IT sector, Patel demonstrates a deep understanding and contribution to the field. 
Adding to his expertise, Patel is a certified Microsoft Trainer since 2 extraday, 
highlighting his commitment to professional development and knowledge dissemination. 
His exceptional skills and dedication have been recognized through his receipt of the 7 times C-Sharpcorner MVP award, 
marking him as a distinguished figure in the IT community. 
This summary encapsulates Patel's professional journey, expertise, and accolades without delving into specific questions 
or outcomes. It presents a coherent and non-redundant overview of Patel's notable career achievements.
'''