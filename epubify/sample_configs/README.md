# Key-value pairs for configs, explained
All configs will have 2 main top-level keys with mandatory sub-keys as follows:

```json
{
    "from": {
        "system": "instapaper|wallabag|txt|url"
    },
    "to": {
        "mode": "local|remote",
        "system": "dropbox|local"
    },
}
```

If there are multiple articles the user would like to convert, a key, called `articles` must be present (required for `url` and `txt` systems):
```json
{
    "from": {
        "system": "txt|url"
    },
    "to": {
        "mode": "local|remote",
        "system": "dropbox|{more_coming_soon}"
    },
    "articles": []
}
```

Following, we have the system to system specific keys.

## General notes for all systems

__MANDATORY KEYS__: every dot means one level deeper

- `from`.`system` - always required in order for Epubify to process the data. Supported values: `instapaper`, `wallabag`, `url`, `txt`.
- `to`.`mode` - this is a mandatory key in order for the application to decide how to do the processing of the book.
This is also because if you have dropbox synced locally on your computer, you may still say local and have the application
saved to a path that leads to your local dropbox synced folder where your eBook reader is syncing from.
For example I have the following path: `/home/{user_id}/dropbox/apps/Dropbox PocketBook/articles/` location.
In this case, my mode will be set to "local" and `to`.`system` will be completely skipped from the config.
See `urls_to_local.json` config.

__OPTIONAL KEYS__: every dot means one level deeper
- `to`.`filePath` can be added if you wish to save the epub files to a location,
different than the default `epubify/books/` folder. The path should be a full path, for example `/home/{userid}/Desktop/books/`
and should be an already existing directory. We currently __do not create__ the directory if it doesn't exist and the
processing will fail. This will be fixed soon.

__NB!__ The path must _NOT_ have a slash at the end, e.g. `path/to/directory` instead of `path/to/directory/` and must _NOT_ include a filename, only the _directory_ where the files will be saved.
- `to`.`author` - if no author is provided, the default value `epubify` will be assigned as author.
- `to`.`system` - required only when the __`mode`__ is set to __`remote`__. The options that can be assigned to it are:
    - `dropbox` - save to dropbox (__currently in development__)
    - more coming soon
- `saveMode` - add this option inside the `to` block to tell Dropbox to save in mode either `overwrite` or `append`
- `credsFileName`: When the target system is `dropbox`, then this key will serve to give the path to the credentials file for dropbox. You can skip this key, if you create a file called 'api_keys.json' and make it look like below, put the file in `epubify/systems/vault/` directory and it will be fine.

```json
{
    "dropbox": {
        "token": "xxxxxxx",
        "app_key": "xxxxxxx",
        "app_secret": "xxxxxxx"
    }
}
```

To generate your key, go to you [App Console](https://www.dropbox.com/developers/apps/create) and follow the instructions:
```text
Click "Create app":
1. Choose an API: "Dropbox API"
2. Choose the type of access you need
    a) App folder: Select this if you want Epubify to access only a specific folder in your dropbox
    b) Full Dropbox: Epubify will be able to save anywhere on your dropbox
3. Name your app: "epubify"
```

--------

## Instapaper

[Instapaper](https://www.instapaper.com) is a read-later service and the recommended replacement for Pocket. Apply for a free API key at https://www.instapaper.com/api/apply.

__MANDATORY KEYS__ inside `from`:
- `consumer_key` — your Instapaper API consumer key
- `consumer_secret` — your Instapaper API consumer secret
- `username` — your Instapaper account email
- `password` — your Instapaper account password

```json
{
    "from": {
        "system": "instapaper",
        "consumer_key": "YOUR_CONSUMER_KEY",
        "consumer_secret": "YOUR_CONSUMER_SECRET",
        "username": "your@email.com",
        "password": "your_password"
    },
    "to": {
        "mode": "local"
    }
}
```

--------

## Wallabag

[Wallabag](https://wallabag.org) is a self-hosted, open-source read-later application. Create API client credentials inside your Wallabag instance under **Developer settings**.

__MANDATORY KEYS__ inside `from`:
- `instance_url` — URL of your Wallabag instance (e.g. `https://app.wallabag.it`)
- `client_id` — OAuth2 client ID from Developer settings
- `client_secret` — OAuth2 client secret from Developer settings
- `username` — your Wallabag username
- `password` — your Wallabag password

```json
{
    "from": {
        "system": "wallabag",
        "instance_url": "https://your-wallabag-instance.example.com",
        "client_id": "YOUR_CLIENT_ID",
        "client_secret": "YOUR_CLIENT_SECRET",
        "username": "your_username",
        "password": "your_password"
    },
    "to": {
        "mode": "local"
    }
}
```

--------

### Dropbox full config incl. optional keys

```json
{
    "from": {
        "system": "instapaper",
        "consumer_key": "YOUR_CONSUMER_KEY",
        "consumer_secret": "YOUR_CONSUMER_SECRET",
        "username": "your@email.com",
        "password": "your_password"
    },
    "to": {
        "mode": "remote",
        "filePath": "/Apps/Pocketbook/articles",
        "system": "dropbox",
        "saveMode": "overwrite"
    },
    "credsFileName": "my_keys.json"
}
```
