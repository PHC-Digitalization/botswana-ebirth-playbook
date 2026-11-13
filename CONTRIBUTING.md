# Contributing

This playbook is a working draft owned by the Ministry of Health and the Ministry of Labour and Home Affairs. Changes go through review before they are published.

## How content is organised

| Path | What it holds |
| --- | --- |
| `docs/SUMMARY.md` | The table of contents. GitBook builds its navigation from this file. |
| `docs/README.md` | The home page. |
| `docs/<section>.md` | One page per section. Sections with sub-pages are folders with their own `README.md`. |
| `docs/.gitbook/assets/` | Images and the Word version of the playbook. |
| `tools/` | The local preview builder. |

## Making a change

1. Create a branch, for example `update-sprint-2`.
2. Edit the Markdown page. Keep the plain-language style: short sentences, active voice, one idea per paragraph.
3. If you add a page, add it to `docs/SUMMARY.md` in the right group.
4. If you add an image, put it in `docs/.gitbook/assets/` and reference it with a relative path, for example `../.gitbook/assets/my-diagram.png` from a page inside a folder.
5. Preview locally: `python3 tools/build_preview.py`, then open `site/index.html`.
6. Open a pull request. Describe what changed and why, and name the reviewer (product owner or MLHA co-owner).
7. Add a line to `CHANGELOG.md` when the change is part of a new version.

Edits made in the GitBook editor are committed back to this repository by Git Sync, so both routes stay in step. Avoid editing the same page in both places at the same time.

## GitBook formatting

The pages use a few GitBook blocks. They show as plain text on GitHub but render properly on GitBook and in the local preview.

```
{% hint style="info" %}      info, warning, success or danger
**Title**

Text of the callout.
{% endhint %}
```

Figures use HTML so that captions render:

```html
<figure><img src="../.gitbook/assets/timeline.png" alt="Timeline"><figcaption><p>Timeline</p></figcaption></figure>
```

## Tables of status

Readiness and risk tables use the words `Met`, `Partly met` and `Not met` in their status column. Keep these exact words; the preview colours them.
