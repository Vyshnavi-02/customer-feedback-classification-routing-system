def assign_priority(category):
    priority_map = {
        "Technical Issue": "High",
        "Refund": "High",
        "Complaint": "Medium",
        "Praise": "Low"
    }

    return priority_map.get(category, "Medium")


# Sample predictions
sample_categories = ["Technical Issue", "Refund", "Praise", "Complaint"]

print("Priority Assignment Results:\n")

for category in sample_categories:
    priority = assign_priority(category)
    print(f"{category} → {priority}")