from collections import defaultdict
from typing import Dict, List
from .models import Appointment

def revenue_summary(appointments: List[Appointment]) -> Dict[str, float]:
    completed = [item for item in appointments if item.status == "Completed"]
    return {
        "completed_appointments": len(completed),
        "total_revenue": round(sum(item.amount for item in completed), 2),
        "average_bill": round(
            sum(item.amount for item in completed) / len(completed), 2
        ) if completed else 0.0,
    }

def service_summary(appointments: List[Appointment]) -> Dict[str, Dict[str, float]]:
    grouped = defaultdict(lambda: {"completed_appointments": 0, "revenue": 0.0})
    for item in appointments:
        if item.status == "Completed":
            grouped[item.service]["completed_appointments"] += 1
            grouped[item.service]["revenue"] += item.amount
    return {
        service: {
            "completed_appointments": values["completed_appointments"],
            "revenue": round(values["revenue"], 2),
        }
        for service, values in sorted(grouped.items())
    }

def customer_visit_counts(appointments: List[Appointment]) -> Dict[str, int]:
    counts = defaultdict(int)
    for item in appointments:
        if item.status != "Cancelled":
            counts[item.customer_name] += 1
    return dict(sorted(counts.items()))
