import requests
import time
import json


# Configuration
BASE_URL = "http://127.0.0.1:8000/api"
TEXT_TO_TRANSLATE = "Django and Celery are a powerful combination for AI"

# define request
payload = {
    "text": TEXT_TO_TRANSLATE,
    "source": "eng_Latn",
    "target": "spa_Latn",
}

print(f"🔵 Sending request: '{TEXT_TO_TRANSLATE}'")

# send POST request
try:
    response = requests.post(f"{BASE_URL}/translate/", json=payload)
    response.raise_for_status()
    data = response.json()

    task_id = data.get("task_id")
    print(f"✅ Order Received! Ticket ID: {task_id}")

except Exception as e:
    print(f"❌ Failed to send request: {e}")
    exit()

# poll for status
print("⏳ Waiting for translation...", end="")

for _ in range(10):
    time.sleep(1)
    print(".", end="", flush=True)

    status_response = requests.get(f"{BASE_URL}/status/{task_id}/")
    status_data = status_response.json()

    # Part of test_endpoints.py
    if status_data["status"] == "completed":
        print("\n\n🎉 Task Finished!")
        result = status_data["result"]

        # DEBUG: Print the raw result to see the error
        print(f"🔍 RAW RESULT: {result}")

        if result.get("status") == "error":
            print(f"❌ AI Error: {result.get('error')}")
        else:
            print(f"✅ Translated: {result['translated']}")
        break
    elif status_data["status"] == "error":
        print("\n❌ Task Failed!")
        print(status_data)
        break
else:
    print("\n⚠️ Timed out waiting for result.")
