def comparison_agent(summaries):
    """
    summaries: list of summary strings
    returns: common keywords across documents
    """

    if not summaries or len(summaries) < 2:
        return []

    # Convert first summary into a set of words
    common_words = set(summaries[0].lower().split())

    # Intersect with remaining summaries
    for summary in summaries[1:]:
        words = set(summary.lower().split())
        common_words = common_words.intersection(words)

    # Remove very short words (noise)
    common_words = [word for word in common_words if len(word) > 4]

    return common_words
