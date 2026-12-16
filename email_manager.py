
from api_client import MailTMClient


class EmailManager:

    def __init__(self, client):
        self.client = client
        self.seen_messages = set()

    def initialize(self):
        """
        Mark existing messages to prevent
        processing them again on startup.
        """

        try:
            messages = self.client.get_messages()

            for message in messages:
                message_id = message.get("id")

                if message_id:
                    self.seen_messages.add(message_id)

            print(
                f"[*] Previous messages: "
                f"{len(self.seen_messages)}"
            )

        except Exception as error:
            print("[ERROR] Initialization error:", error)

    def get_new_messages(self):

        new_messages = []

        messages = self.client.get_messages()

        for item in messages:

            message_id = item.get("id")

            if not message_id:
                continue

            if message_id in self.seen_messages:
                continue

            self.seen_messages.add(message_id)

            try:
                details = self.client.get_message_details(
                    message_id
                )

                new_messages.append(details)

            except Exception as error:
                print(
                    f"[ERROR] Failed to retrieve message {message_id}:",
                    error
                )

        return new_messages
