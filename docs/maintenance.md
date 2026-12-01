# Maintenance Guide

## Source files

| Guide | Case data | Localized content |
|---|---|---|
| Seed Audio 1.5 | [Cases](../data/use-cases-1.5.json) | [Homepage copy](../data/seed-audio-1.5-locales.json) |
| [Seed Audio 1.0 archive](seed-audio-1.0/README.md) | [Cases](../data/use-cases.json) | [Archive translations](../data/use-case-translations.json) |

The root README files present Seed Audio 1.5 first and index the 21 Seed Audio 1.0 cases. The [public catalog](../data/usecase-catalog.md) combines both versions and is generated from the same source records as [the JSON index](../data/usecase-catalog.json). Cases 1–21 keep their 1.0 case identities and link to the full archive. The 1.5 public numbering begins at 22. The earlier `#seed-audio-1-5-case-N` links still map to the same 1.5 cases.

## Add a case

1. Confirm the public source explicitly supports the model version. Obtain the title, creator, takeaway, evidence type, and date from that source. When a public page is undated, use the date it was observed and label it accordingly.
2. Keep documented integrations and playable demonstrations accurately described. Keep the original public source URL and the corresponding R2 media URL in the case data. Check that each video has a poster and a playable file. Use the publisher’s declared media type and the response bytes to identify assets. For example, Pippit serves its coastal clip as MP4 from a URL ending in `.image`. The case data records the publisher’s video URL, poster URL and the SHA-256 shared by the publisher and R2 videos.
3. Update the 1.5 case and locale files. Include the canonical source URL in the [source index](../data/source-index.json) and record the change in the [update log](update-log.md).
4. Rebuild and validate all 11 editions.

```bash
python3 scripts/build_readmes.py
python3 scripts/validate_repo.py
git diff --check
```

Review desktop and narrow rendering, verify source links and media playback, and check [media rights](../MEDIA_RIGHTS.md) before publishing. The archive and its Pages players use the same R2 posters and playable files. Publisher URLs remain in the case records for attribution and traceability.

## GitHub About

The repository uses the [Seed Audio 1.5 landing page](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=docs&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=maintenance_landing) as its Website. The About description covers e-commerce product videos, multilingual ad dubbing, and audiobook narration. The Topics include `seed-audio-1-5` for the current guide and `seed-audio-1-0` for the historical cases.

After a repository rename, update the GitHub and Pages routes in the generators, rebuild the historical READMEs and players, and click the player links from the deployed archive. Keep the R2 media URLs stable so existing embeds continue to work.
