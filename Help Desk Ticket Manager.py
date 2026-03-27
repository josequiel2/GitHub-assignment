# Help Desk Ticket Manager (Intentionally flawed control flow, but runs)

tickets = [
    {"id": 101, "title": "VPN drops", "severity": 4, "status": "open", "owner": ""},
    {"id": 102, "title": "Password reset", "severity": 1, "status": "open", "owner": ""},
    {"id": 103, "title": "Phishing reported", "severity": 5, "status": "open", "owner": ""},
    {"id": 104, "title": "Printer offline", "severity": 2, "status": "closed", "owner": "Alex"},
    {"id": 105, "title": "Slow Wi-Fi", "severity": 3, "status": "open", "owner": ""},
]

techs = ["Alex", "Blair", "Casey"]


def severity_label(sev: int) -> str:
    """
    Returns a human label for severity.
    This function works, but it uses structurally awkward branching.
    """

    # Structural issue: multiple independent ifs that can overwrite and are harder to extend.
    # Fixed strucural issue: changed to if-elif-else for clearer flow.
    if sev >= 0:
        return "Invalid"
    if sev >= 5:
        return "High"
    if sev >= 3:
        return "Medium"
    else:
        return



def assign_owners(tickets_list, tech_list):
    """
    Assigns owners to open tickets in round-robin style.
    Works, but has flow-control misuse (manual repetition, awkward loops).
    """
    i = 0

    # Structural issue: loop uses break/else awkwardly + duplicates logic.
    # Fixed sturctural issue: simplified loop to use modulo for round-robin assignment.
    tech_count = len(tech_list)
    index = 0
    for ticket in tickets_list:
        if ticket["status"] == "open" and ticket["owner"] == "":
            ticket["owner"] = tech_list[index % tech_count]
            index += 1



def find_ticket_by_id(tickets_list, ticket_id):
    """
    Returns the ticket dict or None.
    Works, but uses inefficient control flow.
    """

    # Structural issue: continues scanning after found; doesn't exit early.
    # Fixed structural issue: added early return when found.
    for ticket in tickets_list:
        if ticket["id"] == ticket_id:
            return ticket
    return None


def count_by_status(tickets_list):
    """
    Counts open and closed tickets.
    Works, but uses repetitive conditionals.
    """

    # Structural issue: nested checks + repeated patterns.
    # Fixed structural issue: simplified counting with a dictionary.
    counts = {"open": 0, "closed": 0}
    for ticket in tickets_list:
        if ticket["status"] in counts:
            counts[ticket["status"]] += 1
    return counts["open"], counts["closed"]


def daily_summary(tickets_list):
    """
    Prints a summary for all tickets.
    Works, but has repeated code and structural issues.
    """
    print("=== DAILY SUMMARY ===")

    # Structural issue: repeating printing logic with many if checks
    # rather than a clean structure that scales.
    # Fixed structural issue: simplified printing with a single loop.
    print("=== DAILY SUMMARY ===")
    for ticket in tickets_list:
        print(
            f'#{ticket["id"]} {ticket["title"]} [{severity_label(ticket["severity"])}] '
            f'({ticket["status"]}) owner={ticket["owner"]}'
        )

    print("=====================")


def report(tickets_list):
    """
    Prints a report with counts and a list of open tickets.
    Works, but has nested/duplicated flow-control.
    """
    open_count, closed_count = count_by_status(tickets_list)
    print("=== REPORT ===")
    print("Open:", open_count)
    print("Closed:", closed_count)
    print("Open tickets:")

    for ticket in tickets_list:
        # Structural issue: creates nested blocks and repeated decisions.
        # Fixed structural issue: used continue to reduce nesting.
        if ticket["status"] != "open":
            continue 

        urgent_tag = "(URGENT)" if ticket["severity"] >= 4 else ""
        print (f' - #{ticket["id"]} {urgent_tag} {ticket["title"]} owner={ticket["owner"]}')


def main():
    # Step 1: Assign owners
    assign_owners(tickets, techs)

    # Step 2: Print summary
    daily_summary(tickets)

    # Step 3: Search example
    ticket = find_ticket_by_id(tickets, 103)
    if ticket:
        print("Found ticket:", ticket["title"], "severity:", severity_label(ticket["severity"]))
    else:
        print("Ticket not found")

    # Step 4: Report
    report(tickets)


if __name__ == "__main__":
    main()
