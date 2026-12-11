def get_resolved_tickets(tickets):
    resolved_tickets = [
        ticket for ticket in tickets
        if ticket["status"] == "resolved"
    ]
    return resolved_tickets


def main():
    tickets = [
        {"id": "T001", "status": "resolved"},
        {"id": "T002", "status": "resolved"},
        {"id": "T003", "status": "resolved"}
    ]

    result = get_resolved_tickets(tickets)

    print("Expected resolved tickets: 2")
    print("Actual resolved tickets:", len(result))
    print("Retrieved tickets:", result)


if __name__ == "__main__":
    main()
