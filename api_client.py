
import requests
import secrets
import string

from config import API_BASE_URL, REQUEST_TIMEOUT


class MailTMClient:

    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "Accept": "application/json",
            "User-Agent": "MAJ-Email-Client/1.0"
        })

        self.token = None
        self.account_id = None
        self.address = None
        self.password = None

    def request(self, method, endpoint, **kwargs):

        url = API_BASE_URL + endpoint

        try:
            response = self.session.request(
                method,
                url,
                timeout=REQUEST_TIMEOUT,
                **kwargs
            )

            if response.status_code == 429:
                raise RuntimeError(
                    "API rate limit exceeded."
                )

            if response.status_code >= 400:

                try:
                    detail = response.json()
                except ValueError:
                    detail = response.text

                raise RuntimeError(
                    f"HTTP Error {response.status_code}: {detail}"
                )

            if response.status_code == 204:
                return {}

            return response.json()

        except requests.RequestException as error:
            raise RuntimeError(
                f"API connection error: {error}"
            ) from error

    def get_domains(self):

        data = self.request("GET", "/domains")

        if isinstance(data, dict):
            domains = data.get("hydra:member", [])

        elif isinstance(data, list):
            domains = data

        else:
            raise RuntimeError(
                f"Invalid domain response structure: {type(data).__name__}"
            )

        active_domains = []

        for item in domains:

            if isinstance(item, str):
                active_domains.append(item)

            elif isinstance(item, dict):

                domain = item.get("domain")

                if domain and item.get("isActive", True):
                    active_domains.append(domain)

        if not active_domains:
            raise RuntimeError(
                "No active domains available."
            )

        return active_domains

    @staticmethod
    def generate_username():

        characters = string.ascii_lowercase + string.digits

        return "maj" + "".join(
            secrets.choice(characters)
            for _ in range(12)
        )

    @staticmethod
    def generate_password():

        characters = (
            string.ascii_letters
            + string.digits
            + "!@#$%^&*"
        )

        return "".join(
            secrets.choice(characters)
            for _ in range(24)
        )

    def create_account(self):

        domains = self.get_domains()

        print("[+] Active domains:", len(domains))

        domain = domains[0]

        username = self.generate_username()

        self.address = f"{username}@{domain}"
        self.password = self.generate_password()

        payload = {
            "address": self.address,
            "password": self.password
        }

        data = self.request(
            "POST",
            "/accounts",
            json=payload
        )

        if not isinstance(data, dict):
            raise RuntimeError(
                "Invalid account creation response."
            )

        self.account_id = data.get("id")

        if not self.account_id:
            raise RuntimeError(
                f"Account ID missing from response: {data}"
            )

        print("[+] Mailbox created successfully:", self.address)

        self.login()

        return {
            "address": self.address,
            "password": self.password,
            "account_id": self.account_id,
            "token": self.token
        }

    def login(self):

        if not self.address or not self.password:
            raise RuntimeError(
                "Mailbox credentials are missing."
            )

        data = self.request(
            "POST",
            "/token",
            json={
                "address": self.address,
                "password": self.password
            }
        )

        self.token = data.get("token")
        self.account_id = data.get("id")

        if not self.token:
            raise RuntimeError(
                f"Authentication token not received: {data}"
            )

        self.session.headers.update({
            "Authorization": f"Bearer {self.token}"
        })

        print("[+] Mailbox login successful.")

    def load_account(self, account):

        self.address = account["address"]
        self.password = account["password"]
        self.account_id = account.get("account_id")

        self.login()

    def get_messages(self, page=1):

        if not self.token:
            raise RuntimeError(
                "Please authenticate first."
            )

        data = self.request(
            "GET",
            "/messages",
            params={"page": page}
        )

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("hydra:member", [])

        raise RuntimeError(
            "Invalid messages response structure."
        )

    def get_message_details(self, message_id):

        return self.request(
            "GET",
            f"/messages/{message_id}"
        )
