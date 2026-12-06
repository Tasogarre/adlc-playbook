# Would the check notice a missing book?

This worked example uses an invented reading list. The guide promises to “export every saved book” and explains that two editions can share a title.

## Start with Normal

Normal follows a few important rules to the checks that enforce them. Here the export check compares the titles in the reading list with the titles in the exported file. It catches a missing title. It leaves an important question open. If two editions share a title and one goes missing, would anyone know?

That question is worth an Intense pass because a reader might discard their original list after exporting it. Limit the review to one promise about the export.

## Try Intense on that promise

In a disposable copy, use two made-up editions. Try a complete export, one with a missing edition and one with no books. The existing check compares sets of titles. A proposed check compares edition IDs and how many times each appears. Here is the entire trial in Python.

```python
from collections import Counter

saved = [("a", "Field Notes"), ("b", "Field Notes")]
def titles(rows):
    return {title for _, title in rows}

def editions(rows):
    return Counter(key for key, _ in rows)

for name, source, exported in [
    ("complete", saved, saved),
    ("missing edition", saved, saved[:1]),
    ("empty list", [], []),
]:
    print(name, titles(source) == titles(exported), editions(source) == editions(exported))
```

| Trial | Existing title check | Proposed edition check |
|---|---|---|
| Both editions exported | Pass | Pass |
| One edition missing | Pass | Fail |
| Empty reading list exported as empty | Pass | Pass |

## What the owner should approve

**Approve adding the missing-edition case to the export tests.** Ask the builder to run the real exporter and read back its file. A deliberately omitted edition should fail the test. A complete export and a genuinely empty list should pass. Keep the title check if it protects the spelling of titles. The small trial above compares lists in memory. It does not establish that any real exporter loses books.

**Keep the sentence about two editions sharing a title.** It explains why silently merging them would be wrong. Whether to offer readers a separate “combine editions” option is a product decision. Leave that choice with the owner. No project changes are part of the audit.
