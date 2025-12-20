from agents.ocr_agent import ocr_agent
from agents.summarizer_agent import summarizer_agent
from agents.comparison_agent import comparison_agent
from agents.alignment_agent import alignment_agent


documents = [
    "uploads/sample1.pdf",
    "uploads/sample2.pdf",
    "uploads/sample3.pdf"
]

summaries = []

# Step 1 & 2: OCR + Summarize each document
for doc in documents:
    text = ocr_agent(doc)
    summary = summarizer_agent(text)
    summaries.append(summary)

# Step 3: Compare summaries
from agents.discrepancy_agent import discrepancy_agent

discrepancies = discrepancy_agent(summaries)

print("\n===== DISCREPANCIES DETECTED =====\n")
for d in discrepancies:
    print("-", d)

# Step 4: Find common points across summaries
common_points = [point for point in summaries[0].split('.') if all(point.strip() in summary for summary in summaries)]

alignment_score, explanation = alignment_agent(
    total_documents=len(documents),
    common_points=common_points,
    discrepancies=discrepancies
)

print("\n===== ALIGNMENT RESULT =====\n")
print("Alignment Score:", alignment_score, "%")
print("Explanation:", explanation)

