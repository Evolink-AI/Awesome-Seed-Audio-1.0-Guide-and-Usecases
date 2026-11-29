# Maintenance Guide

## Source files

| Guide | Case data | Localized content |
|---|---|---|
| Seed Audio 1.5 | [Cases](../data/use-cases-1.5.json) | [Homepage copy](../data/seed-audio-1.5-locales.json) |
| [Seed Audio 1.0 archive](seed-audio-1.0/README.md) | [Cases](../data/use-cases.json) | [Archive translations](../data/use-case-translations.json) |

The root README files present Seed Audio 1.5 first and index the 21 Seed Audio 1.0 cases. The public catalog combines both versions. Cases 1–21 keep their 1.0 case identities and link to the full archive. The 1.5 public numbering begins at 22. The earlier `#seed-audio-1-5-case-N` links still map to the same 1.5 cases.

## Add a case

1. Confirm the public source explicitly supports the model version. Obtain the title, creator, takeaway, evidence type, and date from that source. When a public page is undated, use the date it was observed and label it accordingly.
2. Keep documented integrations and playable demonstrations accurately described. Keep the original public source URL and the corresponding R2 media URL in the case data. Check that each video has a poster and a playable file.
3. Update the 1.5 case and locale files. Include the canonical source URL in the [source index](../data/source-index.json) and record the change in the [update log](update-log.md).
4. Rebuild and validate all 11 editions.

```bash
python3 scripts/build_readmes.py
python3 scripts/validate_repo.py
git diff --check
```

Review desktop and narrow rendering, verify source links and media playback, and check [media rights](../MEDIA_RIGHTS.md) before publishing. The archive and its Pages players use the same R2 posters and playable files. Publisher URLs remain in the case records for attribution and traceability.

## GitHub About

For the version migration, use a description that mentions Seed Audio 1.5 workflows and the Seed Audio 1.0 archive. Use the `seed-audio-1-5` topic and verify the homepage URL before changing it.
