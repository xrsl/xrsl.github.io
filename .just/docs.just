# The site (zensical.toml, docs/). Pushing to main publishes it to
# https://xrsl.github.io (.github/workflows/docs.yml).
import 'shared.just'

set working-directory := '..'

[doc("Serve the site locally, drafts included")]
_default: serve

# `-` so no running server is not an error; without the `pkill` a second
# `just docs` dies on "Address already in use".
[doc("Serve at localhost:8000, drafts included, reloading on edits, and open the browser")]
serve:
    -pkill -f "zensical serve"
    uv run zensical serve --open

[doc("Build into site/ exactly as it deploys; any warning, such as a broken link, fails")]
build: && (_ok "built the site under site/")
    uv run zensical build --clean --strict

[doc("Refresh the latest notes on the homepage")]
latest: && (_ok "homepage is up to date")
    uv run python scripts/notes.py

# Copies, not `git checkout`: the note may hold edits that were never committed.
[arg("slug", pattern='[a-z0-9-]+', help="the note's file name without .md")]
[doc("Make a draft ready to go live: drop `draft`, date it today, refresh the homepage, run `just ci`")]
[no-exit-message]
[positional-arguments]
[script]
ready slug:
    slug=$1 note="docs/notes/posts/$1.md" home=docs/index.md
    [[ -f $note ]] || { echo "no such note: $note" >&2; exit 2; }
    sed -n '2,/^---$/p' "$note" | grep -q '^draft: true' || { echo "not a draft: $note" >&2; exit 2; }
    old=$(mktemp -d)
    cp "$note" "$old/note"; cp "$home" "$old/home"
    trap 'code=$?; if ((code)); then cp "$old/note" "$note"; cp "$old/home" "$home"; echo "failed: $slug is a draft again" >&2; fi; rm -r "$old"' EXIT
    sed -e '2,/^---$/{/^draft:/d;' -e "s/^date:.*/date: $(date +%F)/;" -e '}' "$old/note" > "$note"
    just docs latest
    just ci
    just _done "$slug is ready. Commit it; pushing to main publishes it."
