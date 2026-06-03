from .schemas import DischargeSummary

def build_summary(text):
    diagnoses = []
    if "gastroenteritis" in text.lower():
        diagnoses.append("Acute Gastroenteritis with Dehydration")
    if "urinary tract infection" in text.lower():
        diagnoses.append("Urinary Tract Infection")

    return DischargeSummary(
        principal_diagnosis=diagnoses,
        pending_results=[],
        review_flags=[]
    )
