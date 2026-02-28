from requests_oauthlib import OAuth1Session


class Instapaper(object):
    """
    Class to connect to the Instapaper API, retrieve the user's saved article list,
    and return their original URLs for Epubify to convert into epub files.

    Requires an Instapaper API consumer key/secret (apply at https://www.instapaper.com/api/apply)
    and the user's Instapaper username (email) and password.

    Authentication uses OAuth 1.0a xAuth (username/password exchange for access token —
    no browser redirect required).

    Sample config:
        epubify/sample_configs/instapaper_to_local.json
    """

    BASE_URL = "https://www.instapaper.com/api/1"

    def __init__(self, consumer_key, consumer_secret, username, password):
        self.consumer_key = consumer_key
        self.consumer_secret = consumer_secret
        self._session = self._authenticate(username, password)

    def _authenticate(self, username, password):
        """Exchange username/password for an OAuth 1.0a access token via xAuth."""
        print(">> Authenticating with Instapaper (xAuth)..")

        oauth = OAuth1Session(self.consumer_key, client_secret=self.consumer_secret)
        token_url = "{}/oauth/access_token".format(self.BASE_URL)

        data = {
            "x_auth_username": username,
            "x_auth_password": password,
            "x_auth_mode": "client_auth",
        }

        response = oauth.post(token_url, data=data)
        response.raise_for_status()

        token_data = dict(pair.split("=") for pair in response.text.split("&"))
        access_token = token_data.get("oauth_token")
        access_token_secret = token_data.get("oauth_token_secret")

        if not access_token or not access_token_secret:
            raise Exception(
                "Instapaper authentication failed: no access token in response. "
                "Received: {}".format(token_data)
            )

        print(">> Instapaper authentication complete.")
        return OAuth1Session(
            self.consumer_key,
            client_secret=self.consumer_secret,
            resource_owner_key=access_token,
            resource_owner_secret=access_token_secret,
        )

    def fetch_bookmarks(self, limit=500):
        """Retrieve saved bookmarks from Instapaper."""
        url = "{}/bookmarks/list".format(self.BASE_URL)
        response = self._session.post(url, data={"limit": limit})
        response.raise_for_status()

        data = response.json()
        bookmarks = [item for item in data if item.get("type") == "bookmark"]

        if not bookmarks:
            print(">> No bookmarks found in Instapaper reading list.")
            return []

        print(">> {} bookmark(s) retrieved from Instapaper.".format(len(bookmarks)))
        return bookmarks

    def get_article_list(self):
        """Return articles in the format expected by Epubify."""
        bookmarks = self.fetch_bookmarks()
        return [
            {
                "url": b["url"],
                "title": b.get("title") or b["url"],
                "author": b.get("author") or "epubify",
            }
            for b in bookmarks
        ]
