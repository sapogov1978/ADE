#!/bin/sh
set -eu
cd "$(git rev-parse --show-toplevel)"
. ./.githooks/identity
check_origin
for hook in pre-commit pre-push; do
    test -x ".githooks/$hook" || { echo "Проверьте права .githooks/$hook." >&2; exit 1; }
done
git config --local core.hooksPath .githooks
echo "Хуки ADE подключены. Проверьте свои user.name и user.email перед коммитом."
