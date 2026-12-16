
import json
import os
import time

from api_client import MailTMClient
from email_manager import EmailManager
from otp_extractor import extract_otp
from browser import start_browser, open_website

from config import (
    CHECK_INTERVAL,
    ACCOUNTS_FILE
)


def print_header():

    print("=" * 60)
    print("              MAJ EMAIL MANAGER")
    print("=" * 60)


def load_accounts():

    if not os.path.exists(ACCOUNTS_FILE):
        return []

    try:
        with open(
            ACCOUNTS_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

            return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        print("[ERROR] Cannot read accounts file.")
        return []


def save_account(account):

    accounts = load_accounts()

    accounts.append(account)

    with open(
        ACCOUNTS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            accounts,
            file,
            ensure_ascii=False,
            indent=4
        )


def print_email(message):

    sender = message.get("from", {})

    if not isinstance(sender, dict):
        sender = {}

    sender_address = sender.get(
        "address",
        "Unknown"
    )

    subject = message.get(
        "subject",
        "No Subject"
    )

    recipients = message.get("to", [])

    recipient_addresses = [
        item.get("address", "")
        for item in recipients
        if isinstance(item, dict)
    ]

    otp = extract_otp(message)

    print("\n" + "=" * 60)
    print("[+] New email received")

    print("From:", sender_address)
    print("Subject:", subject)

    print(
        "To:",
        ", ".join(recipient_addresses) or "Unknown"
    )

    print("Date:", message.get("createdAt", "Unknown"))

    if otp:
        print("\n[OTP] Extracted code:", otp)
    else:
        print("\n[-] No numeric verification code found.")

    print("=" * 60)


def main():

    print_header()

    client = MailTMClient()

    accounts = load_accounts()

    print("\n1. Create a new mailbox")
    print("2. Login to a saved mailbox")

    choice = input("\nSelect an option: ").strip()

    try:

        if choice == "1":

            print("\n[*] Fetching active domains...")

            account = client.create_account()

            save_account(account)

            print("\n[+] Mailbox information saved.")
            print("[+] Address:", account["address"])

        elif choice == "2":

            if not accounts:
                print("[ERROR] No saved mailboxes found.")
                return

            for index, account in enumerate(
                accounts,
                start=1
            ):
                print(
                    f"{index}. {account['address']}"
                )

            try:
                number = int(
                    input("\nSelect mailbox number: ")
                )

                account = accounts[number - 1]

            except (ValueError, IndexError):
                print("[ERROR] Invalid selection.")
                return

            client.load_account(account)

        else:

            print("[ERROR] Invalid selection.")
            return

        print("\n[*] Checking existing messages...")

        manager = EmailManager(client)
        manager.initialize()

        driver = None

        try:

            open_browser = input(
                "\nOpen browser? (y/n): "
            ).strip().lower()

            if open_browser == "y":

                print("[*] Starting browser...")

                driver = start_browser()
                open_website(driver)

            print("\n[+] Mailbox is ready to receive messages.")
            print("[*] Press Ctrl+C to stop.\n")

            while True:

                try:

                    messages = manager.get_new_messages()

                    for message in messages:
                        print_email(message)

                except Exception as error:

                    print("[ERROR] Message retrieval failed:", error)

                time.sleep(CHECK_INTERVAL)

        except KeyboardInterrupt:

            print("\n[!] Program stopped by user.")

        finally:

            if driver:
                driver.quit()

    except Exception as error:

        print("\n[ERROR]", error)


if __name__ == "__main__":
    main()
