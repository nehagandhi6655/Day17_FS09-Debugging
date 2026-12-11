import json
import urllib.request

with open("evaluation/queries.json", encoding="utf-8") as f:
    queries = json.load(f)

results = []

for i, query in enumerate(queries, 1):
    data = json.dumps({"query": query}).encode("utf-8")
    req = urllib.request.Request(
        "http://127.0.0.1:8002/search",
        data=data,
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read())

    print(f"\nQuery {i}: {query}")
    for item in result["suggestions"]:
        print(item["ticket_id"], item["similarity_score"])

    results.append({
        "query": query,
        "suggestions": result["suggestions"]
    })

with open("evaluation/results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nAll 10 queries evaluated.")
