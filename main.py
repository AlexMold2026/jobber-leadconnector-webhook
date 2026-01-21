from fastapi import FastAPI, Request
import httpx
import os

app = FastAPI()

LEADCONNECTOR_API_KEY = os.getenv("LEADCONNECTOR_API_KEY", "")
LEADCONNECTOR_LOCATION_ID = os.getenv("LEADCONNECTOR_LOCATION_ID", "")


@app.post("/jobber-webhook")
async def jobber_webhook(request: Request):
    payload = await request.json()
    print("Received webhook:", payload)

    topic = payload.get("topic")
    data = payload.get("data", {}) or {}

    # Only handle client updates
    if topic == "CLIENT_UPDATE":
        client_id = data.get("id")
        archived = data.get("archived", False)

        if archived:
            print(f"Client {client_id} was archived in Jobber")
            await archive_opportunity_in_leadconnector(client_id)

    # Jobber expects a fast 2xx response
    return {"status": "ok"}


async def archive_opportunity_in_leadconnector(client_id: str):
    """
    Placeholder: archive/update an opportunity in LeadConnector.
    We'll refine mapping later.
    """
    if not LEADCONNECTOR_API_KEY:
        print("LEADCONNECTOR_API_KEY not set; skipping LeadConnector call.")
        return

    url = "https://services.leadconnectorhq.com/opportunities/update"

    payload = {
        # TODO: map Jobber client_id to the correct LeadConnector contact/opportunity
        "contactId": client_id,
        "status": "archived",
        "locationId": LEADCONNECTOR_LOCATION_ID,
    }

    headers = {
        "Authorization": f"Bearer {LEADCONNECTOR_API_KEY}",
        "Version": "2021-07-28",
        "Content-Type": "application/json",
    }

    async with httpx.AsyncClient() as client:
        resp = await client.post(url, json=payload, headers=headers)
        print("LeadConnector response status:", resp.status_code)
        print("LeadConnector response body:", resp.text)
# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
