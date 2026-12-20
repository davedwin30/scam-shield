from src.detector import analyze   # reuse the detector you already built

# Read the file: one message per line, skip blank lines
with open("data/samples.txt", encoding="utf-8") as f:
    messages = [line.strip() for line in f if line.strip()]

# Run every message through the detector and print the result
for msg in messages:
    result = analyze(msg)
    print(f"{result['verdict']:<11} score={result['score']:<3} reasons={result['reasons']}")
    print(f"   {msg[:70]}\n")