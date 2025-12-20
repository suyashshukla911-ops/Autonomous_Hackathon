def discrepancy_agent(summaries):
    """
    summaries: list of summary strings
    returns: list of detected discrepancies
    """

    discrepancies = []

    for i in range(len(summaries)):
        for j in range(i + 1, len(summaries)):
            s1 = summaries[i]
            s2 = summaries[j]

            # Case 1: One document has no readable text
            if "No readable text" in s1 or "No readable text" in s2:
                discrepancies.append(
                    f"Document {i+1} or Document {j+1} contains unreadable or missing content."
                )
                continue

            # Case 2: Very different length (possible mismatch)
            if abs(len(s1) - len(s2)) > 300:
                discrepancies.append(
                    f"Document {i+1} and Document {j+1} differ significantly in content length."
                )

            # Case 3: Completely different topics (basic check)
            if not any(word in s2.lower() for word in s1.lower().split()[:10]):
                discrepancies.append(
                    f"Document {i+1} and Document {j+1} appear to discuss different topics."
                )

    return discrepancies
