# Developer Community Forum

A platform where developers post questions and share solutions. Data is stored in `posts.json` next to the code. Use it from the
command line or from the web app below.

## Web app

```bash
cd developer-community-forum
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser. The web app covers posting questions, browsing by category and status, replying, upvoting and marking questions solved. Set
the `PORT` environment variable to run on a different port.

## Requirements

- Python 3.12+
- Flask (for the web app only; see `requirements.txt`)

## Command line

```bash
cd developer-community-forum
python3 forum.py --help
```

## Commands

### Add a record

```bash
python3 forum.py add --title "How do I use pytest fixtures?" --author arslan --category Python --body "When should I use a fixture instead of setup code?"
```

### List records

```bash
python3 forum.py list
python3 forum.py list --search "keyword"
python3 forum.py list --category Python
python3 forum.py list --status open
```

### Show one record

```bash
python3 forum.py show 1
```

### Edit a record

```bash
python3 forum.py edit 1 --title "New title"
```

### Delete a record

```bash
python3 forum.py delete 1
```

### Statistics

```bash
python3 forum.py stats
```

### Reply to a question

```bash
python3 forum.py reply 1 --author hamza --body "Try clearing the cache first."
```

### Upvote and mark solved

```bash
python3 forum.py vote 1
python3 forum.py solve 1
```


## Data

Records are saved in `posts.json` in this folder. Each record has an id,
the fields listed above, and a creation date. The file ships with a
small set of clearly-labelled demo records so the interface is not
empty on first run; delete them from the web UI or with
`python3 forum.py delete <id>` to start fresh.
