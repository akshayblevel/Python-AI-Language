import requests
import json
import time

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
api_key = ""
project_name = "akkilanguagetextclassification"
deployment_name = "akkitextclassificationdeployment"
document_text = "I want Avocado-Corn in my breakfast."
language = "en"

submit_url = f"{endpoint}/language/analyze-text/jobs?api-version=2024-11-15-preview"
headers = {
        "Ocp-Apim-Subscription-Key": api_key,
        "Content-Type": "application/json"
}
payload = {
        "displayName": "CustomTextPortal_CustomSingleLabelClassification",
        "analysisInput": {
                "documents": [
                        {
                                "id": "1",
                                "language": language,
                                "text": document_text
                        }
                ]
        },
        "tasks": [
                {
                        "kind": "CustomSingleLabelClassification",
                        "parameters": {
                                "projectName": project_name,
                                "deploymentName": deployment_name
                        }
                }
        ]
}

response = requests.post(submit_url, headers=headers, data=json.dumps(payload))
if response.status_code != 202:
        exit(1)

operation_url = response.headers["Operation-Location"]

max_wait_seconds = 60
wait_interval = 3
elapsed = 0

while elapsed < max_wait_seconds:
        poll_response = requests.get(operation_url, headers={"Ocp-Apim-Subscription-Key": api_key})
        if poll_response.status_code != 200:
                break
        
        result = poll_response.json()
        status = result.get("status")
        
        if status in ["notStarted", "running"]:
                time.sleep(wait_interval)
                elapsed += wait_interval
                continue
        elif status == "succeeded":
                job_status = result.get("status")
                tasks = result.get("tasks", {}).get("items", [])

                classifications = []

                for task in tasks:
                    task_status = task.get("status")
                    documents = task.get("results", {}).get("documents", [])
                    for doc in documents:
                        doc_id = doc.get("id")
                        for cls in doc.get("class", []):  
                            classifications.append({
                                "doc_id": doc_id,
                                "category": cls.get("category"),
                                "confidence": cls.get("confidenceScore"),
                                "task_status": task_status,
                                "job_status": job_status,
                            })
                
                for item in classifications:
                    print(f"Doc {item['doc_id']} → {item['category']} (Confidence: {item['confidence']:.2f})")
                
                break
        else:
                break
else:
        pass

'''
OUTPUT:

Doc 1 → Food (Confidence: 0.37)
'''