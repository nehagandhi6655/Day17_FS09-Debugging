from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Day 17 Debugging API",
    description="FastAPI debugging practice",
    version="1.0.0"
)

tickets = [
    {"id": "T001", "title": "Login issue", "status": "resolved"},
    {"id": "T002", "title": "Payment failure", "status": "open"},
    {"id": "T003", "title": "Database error", "status": "resolved"}
]


@app.get("/")
def home():
    return {"message": "Day 17 FastAPI Debugging API is running"}


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str):
    results = []

    for ticket in tickets:
        # INTENTIONAL BUG: != should be ==
        if ticket["id"] == ticket_id:
            results.append(ticket)

    if not results:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return {
        "requested_ticket": ticket_id,
        "results": results
    }


@app.get("/tickets")
def get_all_tickets():
    return {
        "total": len(tickets),
        "tickets": tickets
    }
