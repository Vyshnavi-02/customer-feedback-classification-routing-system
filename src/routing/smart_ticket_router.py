def route_ticket(category):
    routing_map = {
        "Technical Issue": "Tech Support",
        "Refund": "Finance Department",
        "Praise": "Customer Success",
        "Complaint": "Logistics Support"
    }
    return routing_map.get(category, "General Support")


def assign_priority(category):
    priority_map = {
        "Technical Issue": "High",
        "Refund": "High",
        "Complaint": "Medium",
        "Praise": "Low"
    }
    return priority_map.get(category, "Medium")


# Sample ML predictions
sample_categories = ["Technical Issue", "Refund", "Praise", "Complaint"]

print("SMART TICKET ROUTING SYSTEM\n")

for category in sample_categories:
    department = route_ticket(category)
    priority = assign_priority(category)

    print(f"Category   : {category}")
    print(f"Priority   : {priority}")
    print(f"Department : {department}")
    print("-" * 40)