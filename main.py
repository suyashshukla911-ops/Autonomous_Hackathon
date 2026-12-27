from pathlib import Path

from ocr_agent import ocr_agent
from summarizer_agent import summarizer_agent
from discrepancy_agent import discrepancy_agent
from alignment_agent import alignment_agent


def main():
    root = Path(__file__).resolve().parent
    documents = [root / f"sample{i}.pdf" for i in range(1, 4)]
    summaries = [summarizer_agent(ocr_agent(doc)) for doc in documents]
    discrepancies = discrepancy_agent(summaries)

    print("Discrepancies")
    for issue in discrepancies:
        print("-", issue)
    if not discrepancies:
        print("No issues flagged by the comparison rules.")

    common_points = [
        point.strip() for point in summaries[0].split(".")
        if point.strip() and all(point.strip() in summary for summary in summaries)
    ]
    score, explanation = alignment_agent(len(documents), common_points, discrepancies)
    print(f"Alignment score: {score}%")
    print("Explanation:", explanation)


if __name__ == "__main__":
    main()
