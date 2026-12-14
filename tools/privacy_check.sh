#!/usr/bin/env bash
# Fails if any tracked file contains the maintainer's personal data. Run before every push.
cd "$(dirname "$0")/.."
PATTERN='sofia|trujillo osorio|fifitrujilloux|trujillosofia|3225387459|322 538|978-690|9786907174|highland st|01852|lowell|portafoliosofiat|06615233b|tradeview|kashio|netforemost|pereira|aut[oó]noma de occidente|emorea|bookword|migratemate|cv work'
FILES=$(git ls-files 2>/dev/null || find . -type f -not -path './.git/*')
HITS=$(echo "$FILES" | grep -v '^tools/privacy_check.sh$' | xargs grep -n -i -E "$PATTERN" 2>/dev/null || true)
if [ -n "$HITS" ]; then echo "❌ Personal data found:"; echo "$HITS"; exit 1; fi
echo "✅ No personal data found in $(echo "$FILES" | wc -l | tr -d ' ') files"
