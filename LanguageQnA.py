import requests

endpoint = "https://akkilanguageservice.cognitiveservices.azure.com/"
prediction_key = ""
project_name = "akkiquestionanswerkb"
deployment_name = "production"
question = "What are Data Types?"

prediction_url = f"{endpoint}/language/:query-knowledgebases?projectName={project_name}&deploymentName={deployment_name}&api-version=2021-10-01"

headers = {
    "Ocp-Apim-Subscription-Key": prediction_key,
    "Content-Type": "application/json"
}

body = {
    "question": question,
    "top": 1
}

response = requests.post(prediction_url, headers=headers, json=body)

if not response.ok:
    print(f"Request failed [{response.status_code}]: {response.text}")
else:
    result = response.json()
    answers = result.get("answers", [])

    if answers:
        best_answer = answers[0]
        print(f"Q: {question}")
        print(f"A: {best_answer['answer']}")
    else:
        print("No answers found.")

'''
OUTPUT:

Q: What are Data Types?
A: What are Data Types?
A variable holds data of a specific type. When you  declare a variable to store data in an application,  
you need to choose an appropriate data type for  that data.
'''