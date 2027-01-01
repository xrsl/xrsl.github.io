# Recipes live in .just/<module>.just; the root holds what spans modules, plus aliases.
import '.just/shared.just'

set default-list

# the site: serve (bare `just docs`), build, latest, ready
mod docs '.just/docs.just'
# every check: hooks, spelling, secrets, tests, build
mod ci '.just/ci.just'

alias prek := ci::prek
alias t := ci::test
