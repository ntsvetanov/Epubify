<img src="img/epubify.png" alt="drawing" width="300"/>

![status](https://img.shields.io/badge/status-active-green)
![release](https://img.shields.io/badge/release-v1.0-green)
![Black Logo](https://img.shields.io/badge/code%20style-black-000000.svg)

# ePubify

Have you ever wanted to read that huge article, but in a more readable format AND on your EBOOK reader? Maybe you started reading it, but didn't have time to finish? Your eyes hurt?

ePubify is the answer to all that - it's a small application that will fetch the text from any article URL and convert it to an epub file, saved locally or directly to your Dropbox. If your Dropbox contains the folder which your Pocketbook or Kindle syncs from, that means you automatically get that long and interesting article ready for you to sync down on your device and read on your way to work! :)

> **Note:** The Pocket service was shut down by Mozilla. ePubify now integrates with **Instapaper** and **Wallabag** as read-later sources, and can also work directly with article URLs or local text files.

Enjoy!

### Architecture
------------

<img src="img/epubify_diagram.jpg" alt="drawing" width="1000"/>

### Installation
------------

```shell
git clone git://github.com/adimitrova/Epubify.git
cd Epubify
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt
```

--------

## Reading articles

#### Instapaper (recommended Pocket replacement)
[Instapaper](https://www.instapaper.com) is the most popular Pocket alternative — save articles from any browser and ePubify will fetch and convert your entire reading list.

To use Instapaper you need a free API key: apply at https://www.instapaper.com/api/apply.

Then create a config file and run:

```shell
python3 -m epubify -cf '/path/to/config.json'
```

__NB!__ Sample config available: `epubify/sample_configs/instapaper_to_local.json`

#### Wallabag (self-hosted, open-source)
[Wallabag](https://wallabag.org) is a self-hosted, open-source read-later application. If you run your own instance you can connect ePubify directly to it.

API credentials are created in your Wallabag instance under **Developer settings**.

__NB!__ Sample config available: `epubify/sample_configs/wallabag_to_local.json`

#### From a URL
Provide one or more article URLs in a JSON config file and ePubify will fetch the content and convert it to epub.

You can also pass a single URL directly on the command line:

```shell
python3 -m epubify -url 'https://example.com/my-article'
```

__NB!__ Sample config available: `epubify/sample_configs/urls_to_local.json`

#### From a text file
You can also convert a plain `.txt` file to epub format.

__NB!__ Sample config available: `epubify/sample_configs/txt_to_local.json`

--------

## Saving ebooks

#### Local machine
You can save to local machine by providing the path to a directory where you want to get your books in the end of the processing. You can pass this in the json config, or via CLI with the `-fp` argument. If this argument is skipped, files will be saved in the project directory, inside the `books` folder.

#### Remotely - to Dropbox
You can save remotely to Dropbox by providing setting the system key to `dropbox` and mode to `remote` in the config file. Read more [here](epubify/sample_configs/)

If no path is provided, the file will be saved in the project directory, inside the `root` of your Dropbox.


## Project Structure

```text
epubify/
├── __init__.py
├── __main__.py
├── ascii_art.py
├── books/
│   └── README.md
├── epubify.py
├── main.py
├── sample_configs/
│   ├── README.md
│   ├── instapaper_to_dropbox.json
│   ├── instapaper_to_local.json
│   ├── txt_to_local.json
│   ├── urls_to_dropbox.json
│   ├── urls_to_local.json
│   ├── wallabag_to_dropbox.json
│   └── wallabag_to_local.json
├── systems/
│   ├── __init__.py
│   ├── drop_box.py
│   ├── instapaper.py
│   ├── wallabag.py
│   └── vault/
│       ├── __init__.py
│       └── my_keys.json
├── txt_files/
│   ├── cold_war_bulgaria_romania_fixed.txt
│   └── fall_of_the_cabal_fixed.txt
└── utils.py

