from .pdf_reader import extract_text
from .tools import find_pending_results
from .summary import build_summary

def run_agent(pdf_path):
    trace = []

    text = extract_text(pdf_path)
    trace.append("Step 1: Read PDF")

    pending = find_pending_results(text)
    trace.append("Step 2: Detect Pending Results")

    summary = build_summary(text)
    summary.pending_results = pending

    trace.append("Step 3: Generate Summary")

    return summary, trace
