# pip install azure-ai-language-conversations
from azure.core.credentials import AzureKeyCredential
from azure.ai.language.conversations import ConversationAnalysisClient

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
api_key = ""
project_name = "akkimobilerechargeconversation"
deployment_name = "MobileRechargeDeployment"

client = ConversationAnalysisClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(api_key)
)

user_input = "Recharge my mobile 9769496026 with 500 INR."

with client:
    result = client.analyze_conversation(
        task={
            "kind": "Conversation",
            "analysisInput": {
                "conversationItem": {
                    "participantId": "user1",
                    "id": "1",
                    "modality": "text",
                    "language": "en",
                    "text": user_input
                }
            },
            "parameters": {
                "projectName": project_name,
                "deploymentName": deployment_name,
                "verbose": True
            }
        }
    )

top_intent = result["result"]["prediction"]["topIntent"]
entities = result["result"]["prediction"]["entities"]

print(f"Top Intent: {top_intent}")
print("Entities:")
for entity in entities:
    print(f" - {entity['category']}: {entity['text']} (Confidence: {entity['confidenceScore']:.2f})")

'''
OUTPUT:

Top Intent: MobileRecharge
Entities:
 - MobileNo: 9769496026 (Confidence: 1.00)
 - Amount: 500 (Confidence: 1.00)
'''