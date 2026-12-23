# statisfying.com

A small Jekyll site. GitHub Pages builds and publishes `main` on every push. This file is not published.

## Commit hook: switch on once per computer

```bash
git config core.hooksPath .githooks
```

On every commit, `.githooks/pre-commit` then:

- stops the commit if there is an em dash;
- moves a page's `last_modified_at` to today when its text changed (the sitemap uses it);
- refreshes `markdown/*.md` and `llms-full.txt` from the pages and adds them to the commit;
- prints reminders about the facts below.

Never edit `markdown/*.md` or `llms-full.txt` by hand. If the pull request check says a copy does not match
its page, run `python3 .github/scripts/markdown_pages.py` and commit the result.

## What still needs a person

- Product status, platforms and features are repeated in `about/index.html`, `llms.txt` and
  `_includes/structured-data.html`.
  When they change on a page, change them there too.
- When the privacy notice changes, change its visible "Last updated" date.
- A new page needs a Markdown copy: the steps are at the top of `.github/scripts/markdown_pages.py`.
- `happysync/` and `dataferry-gl/` are generated in other repositories. Do not edit them here.
