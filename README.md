# Birch

A tiny command-line JSON formatter. Pretty-print JSON or pull a single value
out of it, straight from a pipe.

## Install

```
pip install birch
```

## Usage

Pretty-print JSON from stdin:

```
cat data.json | birch
```

Extract a value by dotted path:

```
echo '{"user": {"roles": ["admin", "ops"]}}' | birch user.roles.0
# admin
```

Options:

- `-i, --indent` — indent width (default: 2)

## Development

```
pip install -e .
pytest
```

## License

MIT — see [LICENSE](LICENSE).
