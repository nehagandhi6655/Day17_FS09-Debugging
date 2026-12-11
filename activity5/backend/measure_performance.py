
import time
import statistics
import urllib.request
import json

url = "http://127.0.0.1:8002/search"

times = []

for i in range(20):
    data = json.dumps({
        "query": "I cannot log in to my account"
    }).encode()

    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"}
    )

    start = time.perf_counter()

    with urllib.request.urlopen(request) as response:
        response.read()

    elapsed = (time.perf_counter() - start) * 1000
    times.append(elapsed)

times.sort()

p95 = times[18]

print("Total requests:", len(times))
print("Average latency:", round(statistics.mean(times), 2), "ms")
print("P95 latency:", round(p95, 2), "ms")
print("Required target: Below 1500 ms")
print("Target achieved:", p95 < 1500)
