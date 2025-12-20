def alignment_agent(total_documents, common_points, discrepancies):
    """
    total_documents: number of documents
    common_points: list of common keywords
    discrepancies: list of detected issues
    """

    # Base score
    score = 100

    # Penalize for discrepancies
    score -= len(discrepancies) * 20

    # Penalize if no common points
    if not common_points:
        score -= 20

    # Ensure score stays between 0 and 100
    score = max(0, min(100, score))

    # Explanation
    explanation = []

    if score >= 80:
        explanation.append("Documents are largely aligned with minor differences.")
    elif score >= 50:
        explanation.append("Documents show partial alignment with notable inconsistencies.")
    else:
        explanation.append("Documents are poorly aligned and contain major discrepancies.")

    if discrepancies:
        explanation.append(f"{len(discrepancies)} discrepancy issues were detected.")

    if not common_points:
        explanation.append("No strong common themes were found across all documents.")

    return score, " ".join(explanation)
