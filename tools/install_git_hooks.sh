#!/bin/sh
set -eu
cd "$(git rev-parse --show-toplevel)"
. ./.githooks/identity
check_origin
for hook in pre-commit pre-push; do
    test -x ".githooks/$hook" || { echo "Проверьте права .githooks/$hook." >&2; exit 1; }
done
git config --local user.name "$ade_name"
git config --local user.email "$ade_email"
git config --local core.hooksPath .githooks
echo "ADE использует $ade_ident и хуки .githooks."
