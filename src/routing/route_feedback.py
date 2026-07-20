def route_ticket(category):
    routing_map = {
        "Technical Issue": "Tech Support",
        "Refund": "Finance Department",
        "Praise": "Customer Success",
        "Complaint": "Logistics Support"
    }

    return routing_map.get(category, "General Support")


# Example predictions
sample_categories = ["Technical Issue", "Refund", "Praise", "Complaint"]

print("Ticket Routing Results:\n")

for category in sample_categories:
    department = route_ticket(category)
    print(f"{category} → {department}")