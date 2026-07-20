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


def assign_priority(category):
    priority_map = {
        "Technical Issue": "High",
        "Refund": "High",
        "Complaint": "Medium",
        "Praise": "Low"
    }
    return priority_map.get(category, "Medium")


def route_ticket(category):
    routing_map = {
        "Technical Issue": "Tech Support",
        "Refund": "Finance Department",
        "Praise": "Customer Success",
        "Complaint": "Logistics Support"
    }
    return routing_map.get(category, "General Support")


# USER INPUT
feedback = input("Enter customer feedback: ")

# Prediction
category = predict_category(feedback)

# Priority + Routing
priority = assign_priority(category)
department = route_ticket(category)

# Final Output
print("\nSMART CUSTOMER FEEDBACK RESULT\n")
print(f"Feedback   : {feedback}")
print(f"Category   : {category}")
print(f"Priority   : {priority}")
print(f"Department : {department}")