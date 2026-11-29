# Maintenance Guide

## Source files

| Guide | Case data | Localized content |
|---|---|---|
| Seed Audio 1.5 | [Cases](../data/use-cases-1.5.json) | [Homepage copy](../data/seed-audio-1.5-locales.json) |
| [Seed Audio 1.0 archive](seed-audio-1.0/README.md) | [Cases](../data/use-cases.json) | [Archive translations](../data/use-case-translations.json) |

The root README files cover Seed Audio 1.5. The archive retains all 21 Seed Audio 1.0 case identities. Root fragments such as `#case-20` link to their 1.0 archive counterparts. Seed Audio 1.5 uses `#seed-audio-1-5-case-N`.

## Add a case

1. Confirm the public source explicitly supports the model version. Obtain the title, creator, takeaway, evidence type, and date from that source. When a public page is undated, use the date it was observed and label it accordingly.
2. Keep documented integrations and playable demonstrations accurately described. Attribute all recordings to the source. Use public source links for examples that are hosted by their publishers.
3. Update the 1.5 case and locale files. Include the canonical source URL in the [source index](../data/source-index.json) and record the change in the [update log](update-log.md).
4. Rebuild and validate all 11 editions.

```bash
python3 scripts/build_readmes.py
python3 scripts/validate_repo.py
git diff --check
```

Review desktop and narrow rendering, verify source links and media playback, and check [media rights](../MEDIA_RIGHTS.md) before publishing. The historical archive links to the Pages players. They serve the repository's existing thumbnails and load the original media without a referrer because the source rejects cross-site requests with a referrer. The return links open the rendered case on GitHub.

## GitHub About

For the version migration, use a description that mentions Seed Audio 1.5 workflows and the Seed Audio 1.0 archive. Use the `seed-audio-1-5` topic and verify the homepage URL before changing it.
