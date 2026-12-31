#!/bin/sh
# Mark's rule: never use an em dash. Run by the commit hook and by the pull
# request check, so the rule is written down once.
#
# Catches the character itself and its HTML entities, which show up as one on
# the page. Looks at what is staged, which on GitHub is the whole commit.
# happysync/ is left out: it is generated in another repository and copied as
# is. So are the .txt files in any assets/fonts/ folder: they are the fonts'
# licences, which are other people's words.

pattern="$(printf '\342\200\224')|&mdash;|&#0*8212;|&#[xX]0*2014;"
hits=$(git grep --cached -n -I -E -e "$pattern" -- '*.html' '*.css' '*.md' '*.txt' \
  ':!happysync/' ':(exclude,glob)**/assets/fonts/*.txt')
status=$?
if [ "$status" -eq 1 ]; then
  echo "No em dashes found."
  exit 0
elif [ "$status" -ne 0 ]; then
  exit "$status"
fi
echo "Em dash found. Use a colon, comma, brackets or a full stop instead."
printf '%s\n' "$hits"
if [ -n "$GITHUB_ACTIONS" ]; then
  # One annotation per hit, so each shows on its line in the pull request.
  printf '%s\n' "$hits" | awk -F: '{ print "::error file=" $1 ",line=" $2 "::Em dash. Use a colon, comma, brackets or a full stop instead." }'
fi
exit 1
