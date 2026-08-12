from rag.memory.profile_extractor import ProfileExtractor

extractor = ProfileExtractor()

test_cases = [

    "My name is Sanaya",

    "I am studying Software Engineering",

    "I am in my Final Year",

    "I have too many assignments",

    "I have exams next week",

    "My family is putting pressure on me",

    "I have financial problems",

    "My relationship recently ended",

]

print("=" * 70)
print("PROFILE EXTRACTION TEST")
print("=" * 70)

for i, text in enumerate(test_cases, start=1):

    profile = extractor.extract(text)

    print(f"\nTest Case {i}")
    print("-" * 60)

    print("Input")
    print(text)

    print("\nExtracted")

    print(profile)