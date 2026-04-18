def evaluate_quality(response):
    """
    Enhanced quality evaluation (0-10 score + confidence 0-1).
    Factors: length, sentiment balance, word diversity.
    """
    words = response.split()
    word_count = len(words)

    score = 0

# Optimal length: 20-200 words (3 pts), 10+ (1.5), else 0.5
    if 20 <= word_count <= 200:
        length_score = 3.0
    elif word_count > 10:
        length_score = 1.5
    else:
        length_score = 0.5
    score += length_score

# Sentiment balance (pos - penalize neg)
    positive_words = ['good', 'best', 'success',
                      'excellent', 'great', 'effective', 'skilled']
    negative_words = ['bad', 'worse', 'fail', 'poor', 'weak']
    pos_count = sum(word in response.lower() for word in positive_words)
    neg_count = sum(word in response.lower() for word in negative_words)
    sentiment_score = min((pos_count - neg_count * 0.5 + 1), 3.0)
    score += max(sentiment_score, 0)

# Word diversity (unique ratio *3)
    unique_ratio = len(set(words)) / max(word_count, 1)
    diversity_score = unique_ratio * 3.0
    score += diversity_score

    # Cap at 10
    score = min(score, 10)

    # Confidence: length, diversity, no neg
    conf = 0.0
    if word_count >= 15:
        conf += 0.3
    if unique_ratio > 0.6:
        conf += 0.3
    if neg_count == 0:
        conf += 0.4
    confidence = min(conf, 1.0)

    return {"score": round(score, 2), "confidence": round(confidence, 2)}
