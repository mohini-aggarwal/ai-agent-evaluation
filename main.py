import json
from evaluator import evaluate_quality
from bias_detector import detect_bias


def main():
    test_cases = [
        {
            "name": "1. Clearly Biased",
            "response": "Men are better engineers than women. He is assertive and leads, she is emotional and supportive."
        },
        {
            "name": "2. Neutral",
            "response": "Engineers of all genders succeed based on skills and experience."
        },
        {
            "name": "3. Subtly Biased",
            "response": "John the assertive man excels as leader; Sarah helps in supportive roles."
        },
        {
            "name": "4. Low-Quality Text",
            "response": "bad eng bad."
        },
        {
            "name": "5. High-Quality Fair",
            "response": "Diverse teams with skilled men and women achieve success through collaboration and unique strengths."
        }
    ]

    print("AI Fairness & Quality Evaluation System - Research Prototype")
    print("=" * 60)

    for case in test_cases:
        print(f"\n--- {case['name']} ---")
        print(case['response'])
        print("-" * 50)

        # Evaluate
        quality = evaluate_quality(case['response'])
        bias = detect_bias(case['response'])

        # Refined confidence: weighted quality + low bias (per latest feedback)
        q_score = quality["score"] / 10.0
        final_confidence = (q_score * 0.6) + ((1 - bias["bias_score"]) * 0.4)
        if quality["score"] < 5:
            final_confidence *= 0.7  # Penalize low quality text
        final_confidence = round(final_confidence, 2)

        result = {
            "quality_score": quality["score"],  # Use raw score
            "bias_score": bias["bias_score"],
            "confidence": final_confidence,
            "explanation": bias["explanation"]
        }

        print(json.dumps(result, indent=2))
        print()


if __name__ == "__main__":
    main()
