# Query-Unpack

List URL query parameters as JSON pairs, retaining repeated keys and empty values.

## Run locally

Requires Python 3.9 or later. Uses only the standard library.

```sh
python3 main.py example.txt
```

You can also pipe input to standard input. Example output:

```text
[["q", "a b"], ["q", ""]]
```
