# Pull Request Checklist

- [ ] Each case identifies its model version and links to its public source and creator.
- [ ] Every case includes a practical takeaway, evidence type, and published or clearly labeled observation date.
- [ ] New cases have stable `#case-N` anchors. Existing 1.5 aliases still resolve, and all 21 1.0 case links still reach the historical edition.
- [ ] Each language has equivalent case order, source links, media links and usage steps.
- [ ] Public sources and media were verified. Materials shared privately by sources stay outside the repository.
- [ ] New or changed R2 images, video posters, and playback URLs are publicly reachable. Open changed player pages at the current Pages hostname and repository path. Confirm the poster loads and the video plays.
- [ ] Related Repositories links to verified adjacent skill, API, prompt, guide, or use-case repositories. Changes to those repositories are handled separately.
- [ ] `python3 scripts/build_readmes.py`, `python3 scripts/validate_repo.py` and `git diff --check` pass.
