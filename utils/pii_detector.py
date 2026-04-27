from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
# from config import LANGUAGE_ENDPOINT, LANGUAGE_KEY
from config import *

def get_language_client():
    return TextAnalyticsClient(
        endpoint=LANGUAGE_ENDPOINT,
        credential=AzureKeyCredential(LANGUAGE_KEY)
    )


def detect_pii(text):

    client = get_language_client()

    response = client.recognize_entities(
        [text],
        language="en"
    )[0]

    entities = []

    if not response.is_error:
        for entity in response.entities:
            
            # 🔥 FILTER ONLY IMPORTANT TYPES
            if entity.category in ["Organization", "Person"]:
                
                entities.append({
                    "text": entity.text,
                    "category": entity.category,
                    "confidence": entity.confidence_score
                })

    return entities