# The checks `just ci` runs, each also on its own (`just ci spell`).
# Quiet on success, so `just ci` is its ✓ lines; a failure prints the tool's full output.
import 'shared.just'

set working-directory := '..'

# Run every check
_default: (_step "Running ci: hooks, spelling, secrets, tests, build") prek spell secrets test build && (_done "ci passed")

# Lists the files itself, because `prek run --all-files` skips new files not yet in git.
[doc("Run the pre-commit hooks, new files included; they fix what they can")]
prek:
    just _live "Running the pre-commit hooks" "hooks passed" \
        bash -o pipefail -c 'git ls-files -z --cached --others --exclude-standard | prek run --files0-from -'

# Check spelling
spell:
    just _live "Checking spelling" "spelling checked" mise x cspell@10.7.0 -- cspell . --config cspell.toml

# Look for secrets in everything that gets published
secrets:
    just _live "Looking for secrets" "no secrets" gitleaks dir docs --no-banner

# Test the note checks, then check the published notes
test:
    just _live "Testing the note checks" "tests passed" uv run python -m unittest discover scripts
    just _live "Checking the notes" "notes checked" uv run python scripts/notes.py --check

# Build the site exactly as it deploys
build:
    just _live "Building the site" "site built" uv run zensical build --clean --strict
