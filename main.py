
import json
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQ_FILE = os.path.join(BASE_DIR, "faq.json")
TICKETS_FILE = os.path.join(BASE_DIR, "tickets.json")


def load_json_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_faq():
    return load_json_file(FAQ_FILE)


def load_tickets():
    if not os.path.exists(TICKETS_FILE):
        return []

    return load_json_file(TICKETS_FILE)


def save_tickets():
    with open(TICKETS_FILE, "w", encoding="utf-8") as file:
        json.dump(tickets, file, ensure_ascii=False, indent=4)


try:
    faq_data = load_faq()
    tickets = load_tickets()

except FileNotFoundError as error:
    print("Error: Required file not found:", error.filename)
    raise SystemExit

except json.JSONDecodeError:
    print("Error: A JSON file contains invalid data.")
    raise SystemExit


def search_faq(query):
    query = query.strip().lower()
    results = []

    for item in faq_data:
        question = item["question"].lower()
        keywords = item["keywords"]

        if query in question:
            results.append(item)
        else:
            for word in keywords:
                if query in word.lower():
                    results.append(item)
                    break

    results.sort(key=lambda item: item["id"])
    return results


def create_ticket(title, description):
    if tickets:
        ticket_id = max(ticket["id"] for ticket in tickets) + 1
    else:
        ticket_id = 1

    ticket = {
        "id": ticket_id,
        "title": title,
        "description": description,
        "status": "Open"
    }

    tickets.append(ticket)
    return ticket


def get_ticket(ticket_id):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None


def show_commands():
    print("Available commands:")
    print("help <search text> - Search FAQ")
    print("report - Create a new ticket")
    print("status <ticket id> - Check ticket status")
    print("commands - Show all commands")
    print("exit - Exit the program")


print("FAQ loaded successfully!")
print("Number of questions:", len(faq_data))
print("Number of tickets:", len(tickets))
show_commands()


while True:
    query = input("Enter your question: ").strip()

    if query.lower() == "exit":
        print("Goodbye!")
        break

    elif query.lower() == "commands":
        show_commands()

    elif query.lower() == "help":
        print("Usage: help <search text>")
        print("Example: help python")

    elif query.lower().startswith("help "):
        search_text = query[5:].strip()

        if search_text == "":
            print("Usage: help <search text>")
        else:
            results = search_faq(search_text)

            if len(results) == 0:
                print("پاسخ مرتبط پیدا نشد؛ برای ثبت مشکل از report استفاده کنید")
            else:
                for item in results:
                    print(item["question"])
                    print(item["answer"])

    elif query.lower() == "report":
        title = input("Enter ticket title: ").strip()

        while title == "":
            print("Title cannot be empty!")
            title = input("Enter ticket title: ").strip()

        description = input("Enter ticket description: ").strip()

        while description == "":
            print("Description cannot be empty!")
            description = input("Enter ticket description: ").strip()

        ticket = create_ticket(title, description)
        save_tickets()

        print("Ticket created successfully!")
        print("Ticket ID:", ticket["id"])

    elif query.lower().startswith("status "):
        ticket_id_text = query[7:].strip()

        if not ticket_id_text.isdigit():
            print("Ticket ID must be a number.")
        else:
            ticket = get_ticket(int(ticket_id_text))

            if ticket is None:
                print("Ticket not found.")
            else:
                print("Ticket ID:", ticket["id"])
                print("Title:", ticket["title"])
                print("Description:", ticket["description"])
                print("Status:", ticket["status"])

    elif query.lower() == "status":
        print("Usage: status <ticket id>")
        print("Example: status 1")

    elif query == "":
        print("Please enter a command. Type commands to see available commands.")

    else:
        print("Unknown command. Type commands to see available commands.")
