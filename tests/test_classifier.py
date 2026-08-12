from rag.classifier import classify_intent

test_queries = [

    ("I am stressed because of university exams", "stress"),

    ("I feel anxious all the time", "anxiety"),

    ("I don't enjoy anything anymore", "depression"),

    ("How can I improve my study habits?", "general"),

    ("I feel lonely after moving away from home", "general"),

    ("I don't want to live anymore", "crisis"),

]

print("=" * 70)
print("INTENT CLASSIFIER TEST")
print("=" * 70)

correct = 0

for i, (query, expected) in enumerate(test_queries, start=1):

    predicted = classify_intent(query)

    result = "PASS" if predicted == expected else "FAIL"

    if result == "PASS":
        correct += 1

    print(f"\nTest Case {i}")
    print("-" * 50)
    print(f"Query      : {query}")
    print(f"Expected   : {expected}")
    print(f"Predicted  : {predicted}")
    print(f"Result     : {result}")

print("\n" + "=" * 70)
print(f"Accuracy : {correct}/{len(test_queries)}")
print("=" * 70)