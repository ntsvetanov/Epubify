import requests


class Wallabag(object):
    """
    Class to connect to a Wallabag instance, retrieve the user's saved article list,
    and return their original URLs for Epubify to convert into epub files.

    Wallabag is a self-hosted, open-source read-later application.
    See https://wallabag.org for more information.

    Authentication uses OAuth 2.0 with the password grant type.
    Requires a running Wallabag instance and API client credentials
    (create them at https://<your-instance>/developer).

    Sample config:
        epubify/sample_configs/wallabag_to_local.json
    """

    def __init__(self, instance_url, client_id, client_secret, username, password):
        self.instance_url = instance_url.rstrip("/")
        self._access_token = self._authenticate(client_id, client_secret, username, password)

    def _authenticate(self, client_id, client_secret, username, password):
        """Obtain an OAuth 2.0 access token using the password grant."""
        print(">> Authenticating with Wallabag..")

        url = "{}/oauth/v2/token".format(self.instance_url)
        data = {
            "grant_type": "password",
            "client_id": client_id,
            "client_secret": client_secret,
            "username": username,
            "password": password,
        }

        response = requests.post(url, data=data)
        response.raise_for_status()

        access_token = response.json().get("access_token")
        if not access_token:
            raise Exception(
                "Wallabag authentication failed: no access_token in response. "
                "Status: {}, Body: {}".format(response.status_code, response.text[:200])
            )

        print(">> Wallabag authentication complete.")
        return access_token

    def fetch_entries(self):
        """Retrieve unread entries from the Wallabag instance."""
        url = "{}/api/entries.json".format(self.instance_url)
        headers = {"Authorization": "Bearer {}".format(self._access_token)}
        params = {"archive": 0, "perPage": 500, "page": 1}

        all_entries = []
        while True:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()

            data = response.json()
            items = data.get("_embedded", {}).get("items", [])
            all_entries.extend(items)

            total_pages = data.get("pages", 1)
            if params["page"] >= total_pages:
                break
            params["page"] += 1

        print(">> {} entry/entries retrieved from Wallabag.".format(len(all_entries)))
        return all_entries

    def get_article_list(self):
        """Return articles in the format expected by Epubify."""
        entries = self.fetch_entries()
        return [
            {
                "url": e["url"],
                "title": e.get("title") or e["url"],
                "author": (e.get("published_by") or ["epubify"])[0]
                if isinstance(e.get("published_by"), list) and e.get("published_by")
                else "epubify",
            }
            for e in entries
        ]
