# Kandaka Library quality audit — 1 January 2027

**Scope:** A repository-wide structural review of the bilingual `data/library.json` catalogue, sampled publisher-link checks and verification of seven corrected institutional Arabic author credits. Research/Library maintenance only; no standalone article approval or publication.

## Confirmed repository checks

- Catalogue snapshot following verified fixes: **647 records** (GitHub default branch; snapshot count changes during other independent catalogue audit commits). Earlier in this pass another current snapshot held 648 records, with both live Library pages also displaying 648. An older December snapshot held 685; this is **not** a live 685-record baseline today. Do not infer accidental loss from changing counts without reviewing the deduplication commits.
- **Zero exact repeated English titles; zero repeated nonempty DOI values; zero missing English/Arabic title or description fields; zero missing source URLs** in the current snapshot.
- **149 missing `author_ar` fields** remain after seven institutional author-credit fixes. They need verified transliteration or institutional Arabic naming; they are not equivalent to missing Arabic summaries.
- **228 records lack a standalone `citation` property**. Some contain bibliographic data across title, author, year and source; review before assuming citations are absent from the public card.
- **One exact publisher-source URL is shared by two different entries**: `A First Look at the 5th Cataract and Plant Use in Ancient Sudan` and `The Textual Corpus from Wadi Sarga: A New Study`, both associated with `https://www.britishmuseum.org/sites/default/files/2020-06/british-museum_egypt_sudan_newsletter1_2014.pdf`. This is a **shared source document, not evidence of a duplicate work**; retain both pending page-level citation verification.
- No automatic deletion or deduplication was performed in this audit.

## Seven metadata repairs committed

The `author_ar` field was supplied without altering English author identification, body text, record count or URLs for: World Bank press release; FAO's Sorghum Value Chain Analysis and Land Cover Atlas; Sudan CBD Strategy and Action Plan; US Trade Representative's Foreign Trade Barriers; McKinsey Global Institute's Urban World; and International Union of Railways' Railways of Africa. Commit `2ffdb078186fb706d30f55593d74ef39b781300f`. All seven values were read back in GitHub.

## Original-source link spot check (six URLs, not full crawl)

- World Bank 21 December 2026 Sudan families press release — publisher page retrieved.
- OCHA briefing to Security Council — publisher page retrieved.
- Convention on Biological Diversity Sudan 2015 national strategy PDF — document retrieved as extractable text (not downloaded/archived by Kandaka).
- Brookings *Six Ways Cities Can Reach Their Economic Potential* — publisher article retrieved.
- FAO *The Land Cover Atlas of Sudan* (old `www.fao.org/3/a-be896e.pdf`) — **HTTP 403 to this checker**; could be an access restriction, not confirmed deleted. Find an official stable landing page or alternate published URL before replacing.
- HAL *A Glimpse of Dubai in Khartoum and Nouakchott* — bot challenge presented; **not proof that the article was removed**. Review an alternate original repository or DOI route.

**No downloads, uploads, photo copying or article publishing.** Publisher link-only remains the fallback, per owner rule. The check is a sample, not a full 647-link health audit.

## Priority next steps

1. Investigate why the catalogue count changed while concurrent deduplication commits were being made; compare commit-by-commit before reverting or restoring anything. Verify English and Arabic live counts after the latest production deployment.
2. Check two shared-newsletter entries against the actual British Museum page references and make separate article/page anchors only if substantiated.
3. Review the 149 missing Arabic author labels, prioritizing actual Sudanese authors and institution-author entries, with correct sources and transliteration.
4. Review 228 optional citation fields for genuinely missing bibliographic details; preserve existing sources, avoid invented pagination or dates.
5. Check restricted FAO/HAL source URLs through publisher alternatives without claiming that HTTP 403 or a bot challenge equals a broken URL.
6. Keep new bibliographic acquisitions from blocking on PDF storage; direct article links remain sufficient when copyright, access or practical retrieval are limiting.

This record reports **repository data checks and sample link access**, not page-by-page live proof or a claim that all Library source links work.
