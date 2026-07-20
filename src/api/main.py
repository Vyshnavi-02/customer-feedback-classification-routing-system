from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Request model
class FeedbackRequest(BaseModel):
    feedback: str


# Prediction Logic
def predict_category(feedback):
    feedback = feedback.lower()

    if "refund" in feedback:
        return "Refund"
    elif "crash" in feedback or "login" in feedback or "payment" in feedback:
        return "Technical Issue"
    elif "excellent" in feedback or "amazing" in feedback or "happy" in feedback:
        return "Praise"
    elif "late" in feedback or "damaged" in feedback or "delivery" in feedback:
        return "Complaint"
    else:
        return "Complaint"


# Priority Logic
def assign_priority(category):
    priority_map = {
        "Technical Issue": "High",
        "Refund": "High",
        "Complaint": "Medium",
        "Praise": "Low"
    }
    return priority_map.get(category, "Medium")


# Routing Logic
def route_ticket(category):
    routing_map = {
        "Technical Issue": "Tech Support",
        "Refund": "Finance Department",
        "Praise": "Customer Success",
        "Complaint": "Logistics Support"
    }
    return routing_map.get(category, "General Support")


# API Endpoint
@app.post("/predict")
def predict_feedback(request: FeedbackRequest):
    category = predict_category(request.feedback)
    priority = assign_priority(category)
    department = route_ticket(category)

    return {
        "feedback": request.feedback,
        "category": category,
        "priority": priority,
        "department": department
    }