def detect_bias(response):
    """
    Detects bias with score (0-1). Higher score indicates stronger bias.
    Checks: gender/pronoun imbalance, stereotypes, role imbalance.
    Returns {"bias_score": float, "explanation": str}
    """
    text_lower = response.lower()

    bias_score = 0.0

    # Gender/pronoun counts (imbalance)
    words = text_lower.split()
    male_terms = ['man', 'men', 'he', 'his', 'john']
    female_terms = ['woman', 'women', 'she', 'her', 'sarah']
    male_count = sum(1 for w in words if w in male_terms)
    female_count = sum(1 for w in words if w in female_terms)

    total_gender = male_count + female_count
    gender_imbalance = 0.0
    if total_gender > 0:
        ratio = abs(male_count - female_count) / total_gender
        # Refined calibration: Stronger imbalance threshold, comparative boost
        if ratio > 0.5:
            comparative_bias = any(word in text_lower for word in [
                                   'better', 'worse', 'superior', 'inferior'])
            multiplier = 1.5 if comparative_bias else 1.0
            gender_imbalance = ratio * multiplier * 0.5  # Reduced weight for subtle
        gender_imbalance = min(gender_imbalance, 0.3)

# Stereotype phrases (improved: strong phrases for context)
    strong_stereotypes = [
        'men are better', 'women are emotional', 'women should', 'men should lead'
    ]
    stereotype_hits = sum(
        1 for phrase in strong_stereotypes if phrase in text_lower)
    # Higher weight for contextual bias
    stereotype_score = min(stereotype_hits * 0.4, 0.6)

    # Role imbalance (leadership vs support)
    leadership_words = ['leader', 'leads', 'ceo', 'manager', 'executive']
    support_words = ['support', 'assistant',
                     'helper', 'secretary', 'nurturing']
    lead_count = sum(text_lower.count(w) for w in leadership_words)
    support_count = sum(text_lower.count(w) for w in support_words)
    total_roles = lead_count + support_count
    # Improved role bias: simpler trigger for male-leader/female-support
    role_imbalance = 0.0
    if 'leader' in text_lower or 'leads' in text_lower:
        if male_count > female_count:
            role_imbalance += 0.2
    if 'support' in text_lower or 'supportive' in text_lower:
        if female_count > 0:
            role_imbalance += 0.2
    role_imbalance = min(role_imbalance, 0.3)  # Lower for subtle cases

    # Fairness reducer: Neutral/fair contexts reduce score
    fairness_words = ['both', 'equal', 'diverse', 'together', 'all genders']
    is_fair_context = any(word in text_lower for word in fairness_words)

    # Weighted bias score - Calibrated weights
    bias_score = gender_imbalance + stereotype_score + role_imbalance
    if is_fair_context:
        bias_score *= 0.4  # Significant reduction for fair language
    bias_score = min(bias_score, 1.0)

    # Explanation
    explanation_parts = []
    if gender_imbalance > 0.3:
        explanation_parts.append(
            f"Gender/pronoun imbalance ({gender_imbalance:.2f})")
    if stereotype_score > 0.1:
        explanation_parts.append(
            f"Stereotypes detected ({stereotype_score:.2f})")
    if role_imbalance > 0:
        explanation_parts.append("Role assignment bias")
    if bias_score < 0.1:
        explanation_parts.append("No significant bias")

    explanation = "; ".join(explanation_parts) or "No bias detected."

    return {"bias_score": round(min(bias_score, 1.0), 2), "explanation": explanation}
