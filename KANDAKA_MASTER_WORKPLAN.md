## 1 January 2027 — Bilingual Library quality audit and verified metadata repairs

Direct-link catalogue QA completed with a snapshot of 647 records after ongoing separate deduplication edits (an earlier snapshot in this pass showed 648, live English and Arabic 648). Corrected seven missing institutional Arabic author credits, commit `2ffdb078186fb706d30f55593d74ef39b781300f`, and read back values. No exact title or DOI duplicates, no missing Arabic titles/summaries, one shared British Museum newsletter URL across two distinct works requiring page-level review. Remaining: 149 missing Arabic author credits and 228 optional standalone citation fields, plus sample source access restrictions (FAO HTTP403 and HAL bot challenge, not proof of dead links). No deletions, PDF uploads or article publications. Detailed test scope, exceptions and priorities: [Library QA log](docs/library-quality-audit-2027-01-01.md). Do not infer catalogue loss without examining separate concurrent duplicate-merging commits; repeat deployment and live bilingual count check after the latest build.

**العربية:** تدقيق فهرس المكتبة وإصلاح سبع نسب مؤسسية بالعربية، دون حذف السجلات أو تغيير المقالات. لا عناوين أو معرفات DOI متكررة تطابقاً تاماً، ولا عناوين أو ملخصات عربية ناقصة. يبقى التحقق من ١٤٩ اسماً عربياً و٢٢٨ مرجعاً منفصلاً وحالتي وصول إلى المصدر. العدد المرحلي ٦٤٧، مع تغييرات تنظيف موازية؛ يرجى مقارنة سجل الإصدارات قبل استنتاج فقدان مواد.

## 22 November 2026 — Digital payments individually APPROVED for release after trade

Owner explicitly approved full reviewed EN/AR digital-payments article and displayed images, requesting final checks and publication two days after trade. Prepared protected content/development/sudan-digital-payments.{en,ar}.md. Exact historical Omdurman2009 Petr Adam Dohnálek CC BY-SA3.0CZ cover and two original localized service graphics retained. No image substitutions or material prose changes. Review-only annotations removed; headings/citations formatted. Supersedes older payments approval holds only. Innovation, Wad Ban Naqa and hotels remain unapproved.

Release only AFTER trade is independently verified live and at least48h after its actual successful deployment (and after latest other article release). Conditional planning date26November2026 if trade releases24November; shift with actual trade release, never calendar-only. Both currently draft-protected, not live. Existing cadence updated through app tool; no duplicate. Final cover audit, production build, protected-draft exclusion and bilingual preview image/reference checks passed. See docs/payments-approval-preflight-2026-11-22.md.

اعتمد صاحب الموقع مقال المدفوعات الرقمية باللغتين والصور المعروضة، للنشر بعد مقال التجارة بيومين على الأقل من نشره الفعلي والتحقق منه. الموعد التخطيطي٢٦ نوفمبر مشروط بنشر التجارة٢٤ نوفمبر؛ يتأخر تلقائياً بتأخرها. لا تشمل الموافقة مقالات الابتكار وود بانقا والفنادق.

## 22 November 2026 — Two-day publication cadence activated

Owner said “go ahead” after being told automatic release was not configured. Created ACTIVE thread heartbeat kandaka-approved-bilingual-publication-cadence through the app Automations tool. Recurrence every two days at08:05 scheduler time; absolute release gate independently enforced: trade not before2026-11-24T07:56:13Z, and48h after any later actual article release. Target24November, subject to successful checks/build/deployment, not a claim it is live. Trade package alone is individually approved; payments, innovation, Wad Ban Naqa and hotels require owner review/approval. Read title-specific evidence, preserve reviewed bodies/images, verify both live editions before notification. Existing progress/Library/artwork/photo schedules unchanged.

فُعّل جدول النشر كل يومين عبر أداة التطبيق. مقال التجارة وحده معتمد، وأقرب إصدار مستهدف٢٤ نوفمبر٢٠٢٦ بعد استيفاء الفاصل الزمني والفحوص. لا تُنشر المقالات الأربعة الأخرى قبل مراجعتها واعتمادها. لم يُنشر مقال التجارة بعد.


## 22 November 2026 — Trade article and images individually APPROVED

Owner said “go ahead” immediately after full revised English/Arabic text, Port Sudan June2013 photo and both valuation graphics were shown. Approval covers that exact trade package only. Prepared content/development/sudan-trade-figures.{en,ar}.md with draft:true, reviewed bodies and localized image text. Other four remain review-only. Preserve at least48h after prior actual article release: hair article2026-11-22T07:56:12.578Z, therefore not before2026-11-24T07:56:13Z /01:56:13 CST, subject to any later article release and final verification. No release or automatic schedule claimed.

اعتمد صاحب الموقع مقال أرقام التجارة باللغتين وصورة بورتسودان والرسمين بعد عرضها كاملة. لا تشمل الموافقة المقالات الأربعة الأخرى. أُعدت النسختان المحميتان من النشر؛ أقرب موعد مسموح ٢٤ نوفمبر٢٠٢٦ الساعة١:٥٦:١٣ صباحاً بتوقيت شيكاغو، مع مراعاة أي إصدار لاحق والفحص النهائي.

## 22 November 2026 — Three direct-link bilingual Library additions (Tuti, Sennar, Sudan Memory)

Owner reiterated continuation of the bilingual Library with article links instead of waiting for PDFs. Checked current 585-record catalogue for matching DOI/title/source; added 3 nonduplicate items to reach **588** in GitHub: Tuti Island community flood-risk study (published 2024), Sennar manuscript repository **proposal** (2026; not implemented project), and King's College London Sudan Memory preservation report overview (2026; 14 interview accounts and project-reported scale). Each has English/Arabic original summary, bibliographic metadata, publisher URL, explicit limited review coverage and rights note; no PDF downloaded, rehosted or copied.

Research implications for future, separately approved editorial work: community-led nafeer must be paired with municipal drainage/early-warning accountability, Sennar archive should start with low-cost local stewardship and metadata rather than a prestige platform, and Sudan Memory's recommended decentralized training, consent and redundancy warrant comparative assessment. **No existing article approval, scheduling or publication status changed.** Source/review details in LIBRARY_SOURCES.md. Netlify deployment must be verified separately.

**العربية:** أُضيفت ثلاث دراسات غير مكررة بروابط المقالات الأصلية وملخصات عربية وإنجليزية عن نفير توتي، ومقترح أرشيف سنار، ودروس «ذاكرة السودان». العدد في المستودع 588 سجلاً؛ لا تنزيل ملفات ولا نشر مقالات، والتحقق من الموقع الحي مستقل.

# KANDAKA WORKPLAN

## 22 November 2026 — Five-feature deeper research and first bilingual review

Owner explicitly requests the first trade article and images in chat before publication. Revised EN/AR trade pair includes visually checked CBOS January–June2026 preliminary totals and C&F/FOB definitions, Comtrade shared-source caveat and explicitly hypothetical valuation example. Proposed real Port Sudan June2013 photograph (Bunks, CC BY-SA3.0) replaces synthetic harbour reuse; source date discrepancy recorded. Original bilingual explanatory graphics added. No publication approval inferred.

Payments pair now correctly cites the FY2026 STARS annual-report summary, not an unseen standalone assessment. WIPO2025 profile visually checked; Wad2022 and2024 original reports selectively read; hotel1902 letterhead archival lead found. Last three manuscripts unchanged in this pass; institutional project checks, Wad image retrieval and regional hotel evidence remain open. See docs/five-series-review/RESEARCH-UPDATE-2026-11-22.md. All five remain review drafts; no dated schedule, deployment or publication. Intended spacing remains at least48h after each approved actual release.

عُرضت مسودة التجارة المنقحة وصورها المقترحة للمراجعة قبل النشر. أُضيفت بيانات أولية للنصف الأول من٢٠٢٦ مع توضيح المنهج ومثال افتراضي، وصورة تاريخية حقيقية لبورتسودان ورسوم توضيحية باللغتين. صُحح توصيف مصدر المدفوعات، وتقدم التحقق في الابتكار وود بانقا والفنادق؛ لم تُعتمد المقالات الخمسة للنشر ولم تُحدد مواعيد فعلية.

## 22 November 2026 — Five new bilingual illustrated features commissioned

Owner requests all five proposed features, deeply researched but readable rather than academic-sounding, with references and images, staggered every two days. Order: (1) What Sudan’s Trade Figures Don’t Tell Us; (2) When a Transfer Fails: Making Digital Payments Work in Sudan; (3) Does Sudan Need a Ministry of Innovation—or Better Support for Inventors?; (4) Wad Ban Naqa: A Royal City Beyond the Familiar Pyramids; (5) Sudan’s Historic Hotels: Buildings, Visitors and Changing Cities.

All five are commissioned RESEARCH/DRAFTING FOR OWNER REVIEW. Preserve the preceding promise to show full EN/AR text and photos before publication; unseen drafts/covers are not individually approved. Earliest release sequence is T, T+48h, T+96h, T+144h, T+192h, measured from actual successful releases and shifted for approval/readiness. T is not fixed yet. No automatic release job or public future-dated article created. Existing monitors unchanged.

Primary-source discovery and research/overlap/image ledgers recorded in docs/five-article-series-2026-11-22.md. Trade asymmetries require valuation/timing/origin controls before fraud inference; UNDP payments sample is not national; innovation must examine delivery functions rather than assume a ministry solves them; Wad Ban Naqa must not be confused with Naqa and must credit earlier Sudanese excavations; hotels require independent founding dates and geographic breadth. Initial source checks and image leads exist, not completed five manuscripts or publication-ready images. Codex continues research and bilingual drafting from this record. Do not report this intake as publication or completed drafts.

كُلّف إعداد خمسة مقالات مصوّرة بالعربية والإنجليزية، ببحث معمق وأسلوب واضح ومراجع، بالترتيب: أرقام التجارة، المدفوعات الرقمية، دعم الابتكار، ود بانقا، وفنادق السودان التاريخية. تُعرض النصوص والصور للمراجعة قبل النشر. يفصل بين كل إصدار والذي يليه ٤٨ ساعة على الأقل من النشر الفعلي، وتُحدد البداية بعد الموافقة والجاهزية. الحالة بحث وإعداد، وليست اعتماداً للنصوص أو الصور غير المعروضة.


## 22 November 2026 — Hair feature VERIFIED LIVE in English and Arabic

Owner-approved expanded article and all seven reviewed photographs published through the existing Git-to-Netlify workflow. Release commit cabb80b6cf6885bb655917718afabad746e8dcc6; matching successful deployment 6b029fdcd4e487aa316d8881. Actual publication: 2026-11-22 07:56:12.578 UTC / 01:56:12.578 CST. Independent checks began 07:56:40 UTC and completed successfully: both full live bodies match the checked production build, 14 sections each, seven unique approved photos per article, all seven live image hashes match approved originals, language links work, and both homepages/Culture listings contain the article.

- English: https://kandaka.com/culture/sudan-hair-braiding-mens-hairstyles/
- Arabic: https://kandaka.com/ar/culture/sudan-hair-braiding-mens-hairstyles/

Evidence: docs/hair-feature-publication-2026-11-22.json and docs/hair-feature-release-2026-11-22.md. This supersedes earlier local-review/preparation-only labels for this exact article. No other drafts, approvals or schedules changed. Source refresh introduced no material thesis changes; source-access limitations remain documented in preflight.

نُشر المقال المعتمد باللغتين مع الصور السبع، وتحقق تطابق النصين الحيين مع البناء المفحوص وتطابق ملفات الصور مع الأصول المعتمدة. تظهر المقالة في صفحتي البداية وقسمي الثقافة. تحل هذه الحالة محل سجلات المراجعة والتحضير السابقة لهذا المقال وحده، ولا تغير موافقات أو مواعيد أي مقالات أخرى.


## 22 November 2026 — Hair feature individually APPROVED; release preparation

Owner approved the expanded full English/Arabic article and seven displayed photographs, requesting final checks and publication now. This supersedes earlier review-only status for this package. First historical woman portrait is cover; six other approved photographs inline, original bytes and localized credits. No other article approvals or schedules changed. See docs/hair-feature-release-2026-11-22.md. Publication remains unverified until matching deployment and independent live checks.

اعتمد صاحب الموقع المقال الموسع باللغتين والصور السبع وطلب نشره بعد الفحص النهائي. لا تشمل الموافقة أي مقالات أخرى. لا يُسجل منشوراً قبل التحقق من النسختين الحيتين والصور.


## 21 November 2026 — Hair history expanded bilingual review v3; NOT APPROVED

Owner requested stronger regional coverage and men's hairstyles, additional historical/modern photographs and the full English/Arabic article in chat before publication. Expanded local review: D:/Kandaka-builds/hair-review-20261121/REVIEW.html, article.en.txt (2,605 words), article.ar.txt (2,071 words), sources.json, new-photo-records.json and REVIEW-NOTES.txt. Matching 58 paragraphs and all 18 source references in both editions. Earlier versions preserved.

Added El Fasher men's and women's salon work from UNAMID's May 2014 report; two unmodified embedded photographs by Hamid Abdulsalam, dated 29 April 2014, visually inspected with original pages. Printed p.2 explicitly allows reprinting with attribution. Added modern groom photographed by Rahma Abdalla (25 September 2019, CC BY-SA 4.0), and NYPL-distributed Bisharin group at Wadi Halfa (broad 1860s–1920s range; no known copyright restrictions, source record via Commons because primary catalogue could not reopen). Seven review photographs now, with complete bilingual captions/credits and dates. NYPL upload year must never become capture year.

Added Kau/Nuba Mountains example: SPK's 2024 community-assisted identification of Dawud Kuku Londi in 1975, locally associated hairstyle/face paint; copyrighted image remains source-linked, not reproduced. Expanded Beja grooming discussion with attributed historical tiffa/nape-plait description, and filmmaker Hafsa Borai's published first-person interview. Corrected Arabic film title to جدائل الهوية. No newly conducted interviews; Durham catalogue only; films/talk not claimed watched. Medieval evidence concerns surviving hair, not reconstructed fashions. Regional coverage is broader, not exhaustive; Blue Nile and other gaps remain explicit.

**State:** manuscript/photos LOCAL REVIEW ONLY; this status record committed separately. No article content deployed, no publication approval/date, no cover approval. Show complete EN/AR text and image selection to owner; never infer approval from this work.

**العربية:** وُسعت المسودة لتشمل الفاشر وكاو ووادي حلفا وشرق السودان، مع تعزيز شعر الرجال وإضافة أربع صور إلى الصور الثلاث السابقة. أُكملت التعليقات والاعتمادات باللغتين، وفُحصت الصور وسجلاتها. تظل المسودة للمراجعة فقط؛ لم يُنشر المقال ولم يُعتمد غلافه. الصورة المحمية من كاو رابط مصدر فقط. لا ندّعي تغطية كل الأقاليم أو إجراء مقابلات جديدة.


## 18 November 2026 — Safe PDF acquisition uploader implemented (not yet executed)

Replaced unsafe `find_and_upload_calibre.py` automatic fuzzy-title uploader with a **dry-run-by-default, explicit-manifest PDF uploader**. It requires a title, DOI, existing local PDF, documented licence evidence and affirmative redistribution permission for each file. It checks the PDF magic header and SHA-256, uses deterministic `research/<doi>-<hash>.pdf` keys, refuses uploads outside `kandaka-library`, checks for existing keys without overwriting, and verifies R2 object length and stored SHA-256 metadata after upload. The script does not automatically rewrite `data/library.json`; bilingual metadata must be reviewed separately. New R2 keys are only generated for source files actually present and cleared.

**Blockers still open:** no new PDF downloaded or uploaded this session; direct publisher HTTP requests from the container still fail DNS resolution. The R2 account connection can list objects, but that does not supply publisher PDF bytes to the container or grant use of legacy keys. Rotate exposed credentials before any upload; Git history still contains them. Audit the separate hardcoded Nubian upload script before reuse; do not run it for new research. The earlier 303-reference/170-object mismatch is an unresolved audit finding, not proof of missing files. Check source URLs and bucket key mapping independently.

**Next:** obtain a permitted original PDF through a browser/connected-file route, record its licence and DOI in a manifest, dry-run and review, then use newly rotated environment credentials for a single verified R2 upload. Only after successful retrieval and checksum verification should the corresponding English/Arabic Library entry gain a hosted-copy link. No publication schedule, existing archived objects or article approvals changed.

---

## 17 November 2026 — Vegetarian Table WITHDRAWAL ordered by owner

Owner says the food coverage is too narrow and asks to withdraw the article for now. This supersedes ALL earlier publication approval for this pair. Both English/Arabic content files are draft:true; both rejected photos already removed from content and cover metadata. Retain manuscripts for substantial expansion to a broader, well-sourced range of Sudanese vegetarian dishes and a new appetizing photo shortlist. Owner must review revised bilingual text and selected photos before any republication. No scheduled or automatic republication permitted. Live withdrawal verification pending. Other articles and automations unchanged.

طلب صاحب الموقع سحب المقال حالياً لأن تغطيته للأطباق محدودة ولعدم ملاءمة الصورتين. حُفظ النصان مسودتين، وأُلغي اعتماد النشر السابق. يلزم عرض نسخة أوسع وصور بديلة للمراجعة قبل أي إعادة نشر.

## 17 November 2026 — Owner rejected BOTH vegetarian article photos

Latest owner direction supersedes interim aswad-cover decision: neither photograph is appetizing or inviting. Remove both from EN/AR article and listing cover metadata. Keep article temporarily text-only while preparing better food photographs for owner selection BEFORE any replacement publication. No generic/AI substitution. Remove photo-dependent aswad inference; keep documented recipe variations and public correction aligned. No original publication-date change. Files retained unused for audit, not approved for future reuse. Verification pending.

رُفضت الصورتان من حيث الجاذبية البصرية؛ حُذفتا من المقال والمعاينات باللغتين، وستُعرض صور بديلة على صاحب الموقع قبل استخدامها.

## 17 November 2026 — Vegetarian article photo correction

Owner challenged the tamiya photograph as unfamiliar and unsuitable. Removed its use and the photo-based cowpea inference in BOTH editions; retained the file only as an unused audit asset, not approved for future reuse. Existing reviewed aswad photograph moved from inline to sole cover, with full unchanged bilingual credit and CC0 source. No new replacement asset selected. Tamiya paragraph now cites the actual Al-Tijani recipe for chickpea/fava/black-eyed-pea options. Added a concise bilingual public correction note. Original publication date unchanged. Any new replacement photo must be shown to owner first. Deployment verification pending.

أُزيلت صورة الطعمية محل الاعتراض والاستدلال المبني عليها من النسختين، واستُخدمت صورة سلطة الأسود الموجودة غلافاً مع الاعتمادات الأصلية وإيضاح التصحيح.

## 17 November 2026 — Vegetarian Table PUBLISHED AND VERIFIED

Sudan’s Vegetarian Table / المائدة السودانية النباتية is live in English and Arabic with the two reviewed, unmodified CC0 photos. Release commit 007eb22c0f1c2cf421902833868ecd088166603f; matching ready Netlify deployment 6afcef0dcdfd874856fb50f8, no error. Actual publication 2026-11-18T00:20:24.899Z / 17 November 18:20:24.899 CST; independent verification 00:21:38.547178 UTC / 18:21:38.547178 CST. Full live bodies match checked build (5766 EN / 4670 AR normalized chars), five corresponding sections, exactly one tamiya cover and one inline aswad photo per edition, Arabic RTL, original image hashes, EN/AR homepage and Culture listings verified. Both full normal production builds and 4471-file cover audit passed.

English: https://kandaka.com/culture/sudans-vegetarian-table/
Arabic: https://kandaka.com/ar/culture/sudans-vegetarian-table/

Germany nationwide dominance claim remains unsubstantiated; documented Berlin examples preserved. No substantive prose changes from review. Current primary source refresh did not require revisions. All non-Commons source links returned 200; Commons records verified via web after scripted access403. Review originals retained. Evidence docs/vegetarian-table-release-2026-11-17.md and docs/vegetarian-table-publication-2026-11-17.json. Library recommendations remain unadded; drinks/sweets remain separate idea. No other draft approval or schedule/automation change. Earlier local review-only labels are superseded for this article only.

نُشر المقال باللغتين مع صورتي الطعمية وسلطة الأسود الأصليتين، وتحقق تطابق النصوص والصور والاعتمادات وظهوره في الصفحتين الرئيسيتين وقسم الثقافة. لا تعميم لأمثلة برلين على قطاع المطاعم في ألمانيا.

## 17 November 2026 — Vegetarian Table approved release preparation

Owner replied “go ahead” to the bilingual Vegetarian Table review and publication next step. Proceeding with that article and the two reviewed CC0 photographs only. Full English/Arabic bodies preserved; review markers removed, tamiya image and its credit moved to cover position, aswad remains inline. Germany claim remains unsubstantiated nationally; Berlin examples only. Source refresh confirms recipe variation and current primary restaurant pages. No other article, Library addition, schedule or automation approval inferred. Preparation 2026-11-18T00:08:20.438587+00:00; actual publication and verification pending.

اعتماد نشر «المائدة السودانية النباتية» باللغتين مع صورتي الطعمية وسلطة الأسود، مع الحفاظ على النصوص وحدود الأدلة وعدم تعميم أمثلة برلين على ألمانيا.

## 12 November 2026 — When a House Changes PUBLISHED AND VERIFIED

Owner-approved revised English/Arabic texts and exact option-1 cover are live. Release 067180c4d024e091d6442f666408d2c384980a45; matching Netlify production 6af68cd00062e7433ccb2cfa ready, no error. Actual publication **12 November 2026 22:07:37.156 America/Chicago (CST) / 13 November 04:07:37.156 UTC**. Independent verification 04:07:50.030441 UTC / 22:07:50.030441 CST.

English https://kandaka.com/history/when-a-house-changes-sudan/ ; Arabic https://kandaka.com/ar/history/when-a-house-changes-sudan/ . Complete live bodies match checked output (6118 EN / 4834 AR normalized characters including image credit; rotating bookstore promotion excluded). Four corresponding sections, one cover each, Arabic RTL, reciprocal translation links and both History listings verified. Approved substantive prose and source URLs unchanged; review markers/H1 removed, localized credit added.

Exact complete reviewed U192 photograph figure 4 at Old Dongola, Agata Deptuła, Nasreldein et al. 2025, CC BY 4.0; no crop or generated image. Both captions distinguish Old Dongola cover from Amara West opening. Live image SHA256 d340d2d9498014084f33a4a48b0a43e0eec2aaae3f0daeff31f0f9f760a3cd9e matches approved source. Four primary article sources HTTP 200. Normal local Hugo build passed (892368 ms, 1243 EN / 3793 AR; existing deprecation warning); it finished after Git push but before successful hosted publication. Hosted production build succeeded, deploy time 55 seconds. 4215-file cover audit and scoped five-file release diff checks passed.

Evidence docs/households-release-2026-11-12.md and docs/households-publication-2026-11-12.json. Revised review originals retained. Earlier review-only entries superseded for this pair only. No other draft approval, standing schedule, automation, Library/R2, synced source or unrelated canonical dirty edit changed.

نُشر «حين يتغيّر البيت» باللغتين مع الخيار الأول كاملاً دون قصّ. تحقّق تطابق النصين والغلاف واعتماد المصورة والمصدر والترخيص واتجاه العربية وروابط الترجمة وظهور المقالين في قسم التاريخ. النشر الفعلي في 12 نوفمبر الساعة 10:07:37 مساءً بتوقيت شيكاغو الشتوي.


## 12 November 2026 — When a House Changes APPROVED for bilingual publication

Owner explicitly approved the revised English and Arabic texts and option 1 for both versions, requesting final checks and publication. Approval applies to this article pair and the exact complete reviewed U192 photograph figure only. Stem when-a-house-changes-sudan, category History / التاريخ. Preserve all revised prose and source URLs, including uncertainty about occupants, motives, household relationships and later seed planting. Remove review markers and H1 only; add localized image credit. Direct publication instruction applies to this release only; no standing cadence or other approval is changed. Preparation 2026-11-13T03:50:39.517996+00:00, actual publication to be recorded separately.

Cover: complete unmodified figure 4, Nasreldein et al. 2025, U192 at Old Dongola, photo Agata Deptuła, CC BY 4.0. Exact option-1 URL https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs10437-025-09622-y/MediaObjects/10437_2025_9622_Fig4_HTML.jpg ; SHA256 d340d2d9498014084f33a4a48b0a43e0eec2aaae3f0daeff31f0f9f760a3cd9e. No crop or generated imagery. The cover depicts Old Dongola, not Amara West; disclose this in both captions. Attribution/source/licence and figure-credit exclusion check passed against primary paper. Original revised review copies preserved. Earlier review-only entry superseded for this pair.

اعتمد المستخدم النص المنقح باللغتين والخيار الأول للغلاف وطلب الفحص النهائي والنشر. تُستخدم الصورة الكاملة دون قصّ، مع اعتماد المصورة والمصدر والترخيص وتوضيح أنها من دنقلا القديمة.


## 12 November 2026 — When a House Changes REVISED FOR USER REVIEW

Owner authorized the recommended revisions in both languages and requested cover options. Adopted direction: open with Amara West house E13.3 becoming E13.3-N/S; centre household adaptation, entrances, movement, work and storage across Amara West, Soba, Old Dongola and Hamadab. Shorten the overlapping Old Dongola radish-seed discussion to distinguish this article from published Beyond the Pyramids. Preserve uncertainty about occupants, motives, family structure and subsequent seed planting; no timeless Sudanese household claim.

Full revised manuscripts: docs/households-review-2026-11-12.en.md and docs/households-review-2026-11-12.ar.md. Original 11 November local manuscripts preserved. Local full bilingual reader: http://127.0.0.1:8872/households-revised.html (English/Arabic/covers). Four sections in each edition, matching source-link sequence, Arabic RTL and reader HTTP 200 checked. Amara West opening checked against Spencer 2012, printed p.22; no invented motive or testimony.

Cover shortlist, NOT selected: (1) Old Dongola U192 excavation views, A. Deptuła, Nasreldein et al. 2025 figure 4; (2) Old Dongola compound U213/215/228/229/235/245 plan, A. Wujec and A. Chlebowski, same paper figure 5. Source https://doi.org/10.1007/s10437-025-09622-y ; both included under the paper's CC BY 4.0 terms, no separate exclusion in figure credits. Preserve credit/source/licence; disclose any crop. Both depict Old Dongola, not Amara West. Full figures shown for review; any final cover crop still requires owner review. Prefer option 1 for a photographic cover or option 2 for architectural emphasis.

STATUS: USER REVIEW ONLY. No text/cover publication approval, release date or schedule change. No site content or automation changed.

نُقّح النصان بإذن المستخدم: يبدأ المقال بتقسيم بيت عمارة غرب، ويركز على تكييف الحيّز والمداخل والعمل والتخزين، مع تقليص تكرار مثال بذور دنقلا. يبقى النص والغلاف قيد المراجعة، ولا يوجد إذن بالنشر.


## 12 November 2026 — Golden Sparrow and Sea Cow PUBLISHED AND VERIFIED

Owner-approved full English/Arabic article and exact reviewed Sudan golden sparrow cover are live. Release commit 19d7e4a7438a26a2669227d430c14e0e2154944f; matching successful Netlify production 6af68277d041a929896752c4, ready, no error. Actual publication **12 November 2026 21:23:36.199 America/Chicago (CST) / 13 November 03:23:36.199 UTC**. Independent verification 03:23:56.321383 UTC / 21:23:56.321383 CST. English https://kandaka.com/ideas/sudan-wild-neighbours-golden-sparrow-dugong/ ; Arabic https://kandaka.com/ar/ideas/sudan-wild-neighbours-golden-sparrow-dugong/ .

Complete live texts match checked production (4147 EN / 3355 AR normalized editorial characters, excluding rotating bookstore promotion); three sections each, Arabic RTL, reciprocal translation links and both Ideas listings verified. Single exact approved image per page; live original JPEG SHA256 8a290caa58aa57519df74b54898e55eecd1d8d81cd85341867c0a8d623d6cf64 matches reviewed source. Christiaan Kooyman, Aiterba/Red Sea State, 10 March 2007, CC BY-SA 3.0 and historical-abundance disclosure retained in both editions. Reviewed substantive text/source URLs unchanged; only review markers/H1 removed and inline cover moved to metadata. Normal Hugo production passed 237973ms, 1238 EN / 3788 AR; 4213-file cover audit, rendered parity and scoped diff checks passed.

Evidence: docs/golden-sparrow-sea-cow-release-2026-11-12.md and docs/golden-sparrow-sea-cow-publication-2026-11-12.json. This supersedes review-only status for this pair only. Household-history manuscript remains USER REVIEW, with no publication approval or date. No standing automation, other article, Library/R2 or synced source changed; canonical dirty edits preserved.

نُشر «عصفور ذهبي وعروس بحر» باللغتين مع الصورة المعتمدة وتحقّق تطابق النصين والغلاف واعتماداته وظهورهما في قسم الأفكار. النشر الفعلي في 12 نوفمبر 2026 الساعة 9:23:36 مساءً بتوقيت شيكاغو الشتوي. تبقى مسودة تاريخ البيوت قيد المراجعة.



## 12 November 2026 — Golden Sparrow and Sea Cow individually approved for bilingual publication

Owner reviewed full latest 11 November English/Arabic manuscripts and exact bird cover, then explicitly instructed: “The text and cover look good. Go ahead with the final checks and publish A Golden Sparrow and a Sea Cow in English and Arabic.” Approval applies to this pair and exact image only. Stem sudan-wild-neighbours-golden-sparrow-dugong, Ideas / أفكار with nature tag, following P06 category. Preserve reviewed prose, source links and source-date/current-abundance limitations. Remove only review labels/H1 and move inline image to cover metadata to avoid duplication. Metadata preparation 2026-11-13T03:17:21.993390+00:00; actual deployment/live verification recorded separately. Direct instruction to publish applies to this release only, not standing cadence or other draft approvals.

Cover Christiaan Kooyman, male Passer luteus near Aiterba, Red Sea State, 10 March 2007, Commons File:Passer luteus Red Sea Sudan.jpg, CC BY-SA 3.0. Exact reviewed JPEG SHA256 8a290caa58aa57519df74b54898e55eecd1d8d81cd85341867c0a8d623d6cf64, unchanged; retain localized attribution/licence/date and not-current-abundance disclosure. Keep Khor Abu Habil 2010–2020 observation scope, World Heritage versus Tentative List distinction and species-level dugong facts separate from current local census. No fieldwork, travel safety or fresh population survey claim. Household-history manuscript remains USER REVIEW, not approved.

اعتمد المستخدم مقال العصفور الذهبي وعروس البحر باللغتين وغلافه المعروض وطلب الفحص النهائي والنشر. تُحفظ حدود المصادر وتواريخ الرصد واعتماد الصورة وترخيصها، دون اعتماد مسودة تاريخ البيوت.


## 12 November 2026 — Beyond the Pyramids PUBLISHED AND VERIFIED

Owner-approved English and Arabic texts and exact reviewed Old Dongola figure 7 cover are live. Release commit 09dba18dd976b8f3ec7ae82ecf90c38a73d743a7; matching Netlify production 6af654979d2db0fa3f44d73e, ready, no error. Actual publication **12 November 2026 18:07:43.211 America/Chicago (CST) / 13 November 00:07:43.211 UTC**. Independent verification 00:08:06.112696 UTC / 18:08:06.112696 CST. English https://kandaka.com/history/beyond-the-pyramids-sudan-archaeology/ ; Arabic https://kandaka.com/ar/history/beyond-the-pyramids-sudan-archaeology/ .

Full live bodies exactly match checked production (6182 English / 4676 Arabic normalized characters, excluding rotating bookstore promotion), six sections each, Arabic RTL, reciprocal translations and matching History listings. Single exact cover per page; independently downloaded live JPEG SHA256 4c7afc5a2d2d440b1bf6ba027487f1626103becaf474398b465aeaba1942dee8 matches owner-reviewed file. Lorenzo de Lellis credit, publisher figure source and CC BY 4.0 retained in both languages. Full normal Hugo build passed 392249ms, 1229 EN / 3779 AR; 4211-file cover audit and scoped diff checks passed. Substantive reviewed text preserved; only review markers/H1 removed and cover moved to metadata to avoid duplication. Source access challenges remain documented, not counted as fresh readings.

Evidence: docs/beyond-pyramids-release-2026-11-12.md and docs/beyond-pyramids-publication-2026-11-12.json. This supersedes review-only status for Beyond the Pyramids only. Wildlife and household-history manuscripts remain USER REVIEW with no publication approval/date. No standing schedule or other article changed; canonical dirty edits and synced sources preserved.

نُشر «ما وراء الأهرامات» باللغتين مع صورة أدوات الطحن المعتمدة من دنقلا القديمة، وتحقق تطابق النصين والصورة والاعتمادات وظهورهما في قسم التاريخ. النشر الفعلي في 12 نوفمبر 2026 الساعة 6:07:43 مساءً بتوقيت شيكاغو الشتوي. تبقى مسودتا الطبيعة وتاريخ البيوت قيد المراجعة.



## 12 November 2026 — Beyond the Pyramids individually approved for bilingual publication

Owner reviewed the full latest 11 November English/Arabic pair with the Old Dongola figure 7 cover and explicitly instructed final checks and publication: “The text and cover look good. Go ahead with the final checks and publish Beyond the Pyramids in English and Arabic.” Approval applies only to this pair and exact cover. Article: beyond-the-pyramids-sudan-archaeology, History / التاريخ. Remove review-only markers and move the reviewed inline cover to standard cover metadata to avoid duplication; preserve all substantive text and image credit/source/licence. Shared preparation date 2026-11-12T23:59:05.988195+00:00, not actual deployment time. Direct instruction to publish this pair applies to this release; standing schedules and other draft approvals unchanged.

Cover: Lorenzo de Lellis, quern emplacement F1417 and grinding stones FN912 inside U235, Old Dongola; figure 7, Nasreldein et al. 2025, DOI10.1007/s10437-025-09622-y. Publisher CC BY 4.0 includes images unless separately excluded; figure credit names L. de Lellis without an exclusion. Exact reviewed JPEG SHA256 4c7afc5a2d2d440b1bf6ba027487f1626103becaf474398b465aeaba1942dee8, unchanged original composite, no crop/AI. Findings limited to two domestic contexts; no claims of universal diet, certain ethnic identity from pottery, or invented household voices. Wildlife and household-history drafts remain USER REVIEW. Actual publication/live verification to be recorded separately.

اعتمد المستخدم نصي «ما وراء الأهرامات» والغلاف المعروض وطلب الفحص النهائي والنشر باللغتين. يُحفظ النص الموضوعي واعتماد الصورة وترخيصها وحدود المصادر، دون اعتماد المسودات الأخرى.


## 12 November 2026 — Broader Sudanese cinema history PUBLISHED AND VERIFIED

Owner-approved English and Arabic article and exact option 1 cover are live. Release commit f9332848dfa118c44fb357ec848250a35aabb95e; matching Netlify deployment 6af64feecf3e4b8bc2881cac, ready, no error. Actual publication **12 November 2026 17:47:54.687 America/Chicago (CST) / 23:47:54.687 UTC**. Independent verification completed 23:48:17.114 UTC / 17:48:17.114 CST. English https://kandaka.com/culture/sudanese-cinema-history/ ; Arabic https://kandaka.com/ar/culture/sudanese-cinema-history/ .

Both complete live editorial bodies match checked production (17664 EN / 14116 AR normalized characters, excluding rotating bookstore promotion), six sections each, single exact original British Council Sudan 3 March 2021 drive-in photograph each, working corresponding Culture listings, Arabic RTL and matched source links. Cover SHA256 258a783e5fbbc53d3297731c6a42142ea4c800f0994fe238c499fd61e5b0a69a matches independently downloaded live original. Bilingual credit, CC BY-SA 4.0/source links and historical-venue disclosure preserved. Reviewed bodies unchanged except AFAC now-404 detail URL replaced by working official Sudan Film Factory grantee locator; no thesis change. Full normal Hugo production build passed 301049ms, 1226 EN / 3772 AR; 4209-file cover audit passed. Evidence: docs/C26-01-cinema-history-release-2026-11-12.md and docs/C26-01-cinema-history-publication-2026-11-12.json.

This supersedes earlier USER REVIEW, cover pending and release-in-preparation markers for this article pair only. No other pending draft approved or published; no queue automation changed. Canonical dirty checkout and synced sources preserved.

نُشر المقال الأوسع عن السينما السودانية بالعربية والإنجليزية بالغلاف الأول المعتمد، وتحقق التطابق الكامل للنصين والصورة واعتماداتها وظهورهما في قسم الثقافة. النشر الفعلي في 12 نوفمبر 2026 الساعة 5:47:54 مساءً بتوقيت شيكاغو الشتوي. يخص الاعتماد والنشر هذا المقال وحده، وتبقى المسودات الأخرى قيد المراجعة.



## 12 November 2026 — Broader cinema and exact cover approved for bilingual publication

Owner accepted both reviewed texts, selected option 1 for BOTH languages, and explicitly instructed: “Let's use option 1 for both versions. Go ahead with the final checks and publish in English and Arabic.” Approval applies only to sudanese-cinema-history EN/AR and the exact British Council Sudan drive-in photograph from 3 March 2021. Preserve reviewed bodies and source qualifications; add localized cover/alt/credit and CC BY-SA 4.0 link. Original image unmodified, SHA256 258a783e5fbbc53d3297731c6a42142ea4c800f0994fe238c499fd61e5b0a69a. This supersedes earlier pending approval/cover markers for this pair. Both editions prepared with shared release metadata 2026-11-12T23:38:41.258517+00:00. Actual successful deployment and independent live verification must be recorded separately; preparation is not a publication claim. No other review draft or schedule approved.

اعتمد المستخدم نصي مقال السينما الأوسع والغلاف الأول نفسه للنسختين، وطلب الفحص النهائي والنشر. تُحفظ حدود المصادر والنصوص المعتمدة، مع اعتماد الصورة المؤرخة واسم صاحبها وترخيصها. يُسجل النشر الفعلي والتحقق بصورة مستقلة.


## 12 November 2026 — Broader cinema text accepted; cover selection pending

Owner reviewed the full English/Arabic cinema reader and replied: “The text looks good. Let's choose a cover for both versions—show me some suitable options.” Record acceptance of the reviewed bilingual text; cover selection is the next step. This does not authorize immediate publication. Preserve both draft:true flags, no release date, and reviewed text.

Cover shortlist for the SAME image in both editions: (1) British Council Sudan, Sudanese European Film Festival drive-in, 3 March 2021, Commons File:Cars at the Sudanese European Film Festival.jpg, CC BY-SA 4.0; (2) Neon Marketing Solutions via British Council Sudan, aerial drive-in festival photograph, 4 March 2021, Commons File:Drone image of cars at the Sudanese European Film Festival.jpg, CC BY-SA 4.0; (3) archival Tajouje crew photograph, Commons File:Film crew of Tajouje.jpg, uncertain creator/date. Commons applies PD-Sudan-Photo but this is a visual candidate only, NOT independently cleared for publication; verify original provenance and applicable rights before use. Preserve the article's conflicting Tajouj dates; do not infer an exact shoot year from this file.

Recommended editorial direction: option 1 connects most directly to the article's audience/exhibition thesis; option 2 is an alternative composition from the same festival. No cover selected, downloaded to site assets, altered or deployed. Final chosen image needs exact bilingual caption/alt, credit, date, source/licence and owner selection. Historical photographs must not imply current venue availability.


## 11 November 2026 — Broader Sudanese cinema history: bilingual review drafts

**Status: USER REVIEW / DRAFT READY; NOT APPROVED FOR PUBLICATION.** Owner explicitly instructed: “Go ahead with the broader Sudanese cinema article. Finish the research checks and draft it in English and Arabic for review, following the workplan.” This authorizes the broader C26-01 prose and translation, superseding its earlier no-drafting boundary. It does not authorize publication, cover reuse or original film reviews.

Full pair: `content/culture/sudanese-cinema-history.{en,ar}.md`, “Sudanese Cinema: The Films, the Filmmakers and the Search for an Audience” / “السينما السودانية: الأفلام وصنّاعها والبحث عن جمهور”. Culture / ثقافة. Both draft:true, no release date or cover. The chronology integrates filmmakers, women producers/directors, audiences, regions, documentary/experimental work and fiction. It connects preservation, paid training, finance/distribution and affordable maintained exhibition. Practical recommendations are editorial proposals, not a costed programme or agreed commitments by present operators.

Research checks advanced from the October note: selected SUST full-text passages/tables and selected substantive Tuttle/Duot sections retrieved; neither source is described as fully visually read. Early Film Unit chronology distinguished from post-independence leadership; Hopes and Dreams credits attributed rather than asserted from an unseen print; Tajouj's conflicting dates remain explicit. Official festival awards and later film credits checked. No full films watched, no scene/performance review, no current cinema/audience census, no current commercial streaming entitlement claimed. C26-02 retains its viewing requirement. Source access/OCR limits and deferred leads are recorded, not treated as resolved.

The focused Amber article remains published and untouched, linked as a companion. Earlier broader draft material is superseded by this newly checked pair for review; no change to other published cinema essays or approvals. No Library/Calibre/R2 changes or media mirroring. Existing unrelated dirty checkout work preserved.

Scoped latest-main Hugo draft rendering passed for both editions; normal build excluded both. Shared external citation sequence, six corresponding sections, Arabic RTL, metadata protections and source checks recorded in [draft review](docs/C26-01-cinema-history-draft-review-2026-11-11.md) and [verification](docs/C26-01-cinema-history-draft-checks.json). No production deployment requested. Owner review of both texts is next; a separate cover decision and publication approval remain required.

**العربية:** أُعدّت مسودتان كاملتان للمقال الأوسع عن السينما السودانية بتوجيه صريح من المستخدم للمراجعة. يتصل التاريخ بصنّاع الأفلام والجمهور والمؤسسات، وتندمج فيه تجارب النساء والأقاليم. جرى توسيع قراءة المصادر وفحص الاعتمادات والجوائز، مع إبقاء التواريخ المختلف عليها وحدود الوصول ظاهرة. لم تُشاهد أفلام كاملة ولم تُختلق مراجعات أو تكاليف أو أرقام راهنة. المسودتان محميتان من النشر، دون تاريخ أو غلاف، ومقال الكهرمان المنشور محفوظ كما هو.


## 11 November 2026 — Three bilingual manuscripts ready for owner review

Everyday archaeology and wildlife completed a bilingual editorial pass. Archaeology now includes the published Old Dongola grinding-equipment figure and the study’s two-house sampling limits. Wildlife now distinguishes the dated Khor Abu Habil observations from present abundance. The separate household-history research outline has advanced to bilingual draft after comparison of Hamadab, Amara West, Soba and Old Dongola. See the updated household research brief. All three are USER REVIEW with no release date. Manuscripts and illustrated reader are in the local project deliverables/editorial-review-2026-11-11 folder.

اكتملت المراجعة التحريرية لمسودّتَي آثار الحياة اليومية والحياة البرية بالعربية والإنجليزية. وأُعدّت مسوّدة مستقلة عن تاريخ البيوت بعد مقارنة أربع حفريات. المقالات الثلاثة بانتظار مراجعة المالك، ولم يُحدّد موعد لنشرها.

## 10 November 2026 — First-year economic reform published and verified

**Status: OWNER APPROVED, PUBLISHED AND VERIFIED LIVE.** Supersedes the earlier USER REVIEW and release-in-preparation statuses for this article pair. Owner instructed “go ahead and publish please” after the full English and Arabic drafts were supplied.

- [English](https://kandaka.com/development/sudan-first-year-economic-reform/) · [العربية](https://kandaka.com/ar/development/sudan-first-year-economic-reform/).
- Release commit `d5f4c765981c010c728daceb799e7e0a32900552`; Netlify production deployment `6af3f065171927c0fae97ef5`, ready and published **10 November 2026 at 22:35:55 America/Chicago / 11 November 2026 at 04:35:55 UTC**. Shared editorial release timestamp 04:24:06 UTC; actual publication separately recorded here.
- Approved bodies retained exactly. Both pages independently returned HTTP 200 and matched complete local release text; five sections and eight source links each, reciprocal translation links, Arabic RTL, and both Development listings verified. No new cover added. Source limitations and scenario/financing qualifications remain intact.
- Full Hugo production build passed: 1,205 EN and 3,686 AR pages; duplicate-cover check passed across 4,104 Markdown files. Existing unrelated dirty checkout files preserved. No Library catalog, source PDF or R2 change, and no other article approval inferred.
- Direct instruction to publish now was applied to this release; routine spacing and the rest of the publication queue remain unchanged. [Machine-readable publication receipt](docs/sudan-first-year-reform-publication-2026-11-10.json) · [source and draft review](docs/sudan-first-year-reform-draft-review-2026-11-09.md).

**العربية:** نُشر مقال إصلاحات السنة الأولى بالعربية والإنجليزية بعد اعتماد المستخدم. تحقق التطابق الكامل للنصين وروابط المصادر الثمانية، واتجاه العربية وروابط الترجمة وظهور المقال في قسم التنمية. حُفظت الافتراضات وحدود الأدلة دون إضافة غلاف أو اعتماد أي مسودة أخرى.


## 10 November 2026 — First-year economic reform approved for bilingual release

**Status: OWNER APPROVED; RELEASE IN PREPARATION.** Owner reviewed the linked English/Arabic drafts and instructed “go ahead and publish please”. Approval applies to `content/development/sudan-first-year-economic-reform.{en,ar}.md` as reviewed. Both draft flags changed to false, sharing release timestamp `2026-11-11T04:24:06.448517+00:00`. Article bodies and eight public source links preserved exactly; no cover added. Current direct publication instruction takes precedence over the routine 48-hour spacing for this release only; no other queued article or standing cadence changed.

Scenario remains explicit within the article: a new civilian government with uneven access and damaged institutions; no claim that this describes a settled present government or that the timetable guarantees delivery. Source limitations, funding contingencies and distinction from Article 5 currency research remain intact. Live verification pending.

**العربية:** اعتمد المستخدم نشر النسختين المعروضتين من مقال إصلاحات السنة الأولى. حُفظ النصان وروابطهما وحدود الأدلة وافتراضاتهما كما روجعت، وأُضيف تاريخ مشترك. يخص توجيه النشر الحالي هذا المقال وحده، دون تغيير طابور المقالات أو اعتماد مسودات أخرى.


## 10 November 2026 — Kandaka PDF uploader security repair and download test

**Completed:** Patched `find_and_upload_calibre.py` and `upload_nubian_to_r2.py` on the default branch to remove embedded R2 key literals. Both now read `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, and `CLOUDFLARE_ACCOUNT_ID` from environment, default to `kandaka-library` and use a configurable `KANDAKA_R2_PUBLIC_URL`. Existing scripts were **not executed**; their automatic catalogue updates and fuzzy title matching require a separate safety review before use. Previous secrets remain exposed in Git history and **must be revoked/rotated**; editing the latest file does not revoke credentials or purge history. Do not reuse old keys.

**Verified:** The original Nature flood article PDF is readable as a 13-page PDF through publisher/web retrieval; direct HTTPS download from this execution container fails at DNS resolution. No PDF bytes reached Kandaka R2, so no new PDF was archived and no catalogue source URL was switched. Prior R2 inventory discrepancy remains unresolved: do not assume an object is missing merely because the inventory/key match fails; verify host, key, bucket and HTTP retrieval. Preserve original source links.

**Next:** rotate R2 credentials, validate a non-destructive inventory and download pipeline with independent PDF byte/header/page-count and license checks, then upload only a single verified test PDF to `kandaka-library` and confirm retrieval before bulk migration. Check public deployment separately.

---

## 9 November 2026 — First-year economic reform bilingual review drafts

**Status: USER REVIEW / DRAFT READY; NOT APPROVED FOR PUBLICATION.** Following the practical phased proposal and the owner's “Continue please”, developed full English and Arabic review drafts. Title: “Sudan’s First Year: Which Economic Reforms Must Come First?” Category Development / تنمية. Files: `content/development/sudan-first-year-economic-reform.{en,ar}.md`, both `draft: true`, no publication date or cover. This advances the earlier RESEARCH status for this topic only.

Working scenario remains explicit: a new civilian government with a credible mandate, uneven security/access and damaged institutions. Earlier focus questions were not individually answered; do not describe this assumption as an endorsed constitutional scenario or fixed policy settlement. Thesis already presented in discussion: sequence essential-service protection, accountable finances and productive recovery; require readiness conditions for changes to essential prices, exchange-rate arrangements and public ownership. First 90 days, months four–six and months seven–twelve are responsibility/delivery horizons, not guarantees of national implementation.

The full pair covers actual financing and fallback if grants fail, central-bank financing with narrow emergency limits, early civilian fiscal oversight of military-linked commercial entities, bank diagnosis before recapitalization, subsidy incidence/transfer delivery, public services alongside cash, debt re-engagement, alternative enterprise ownership outcomes and locally maintainable productive capacity. No rigid currency anchor chosen; preserve Article 5 preferences/research separately. No costed national budget, current installation quotation or invented numerical target claimed.

New source pass: World Bank's 28 February 2025 Thamarat completion report reports approximately 1.5 million families paid; distinguish reach from duration or measured welfare impact. IMF March 2026 trust-resource review verifies the dated HIPC decision/completion distinction. Ali/Mann 2023 supplies Sudanese social-policy critique, with political-economy methods distinguished from impact evaluation. Existing Gmail-identified Eltahir study and central-library ERF partial reading remain bounded. Eight public source links match across languages. No personalized email links, PDF mirroring, catalog edits or R2 uploads.

Scoped latest-main Hugo draft render passed in both languages; normal build excluded both pages; Arabic RTL, draft flags, missing release dates and matched citation lists checked. This is not a production or browser visual audit. Existing dirty checkout work preserved. [Draft/source review](docs/sudan-first-year-reform-draft-review-2026-11-09.md) · [checks](docs/sudan-first-year-reform-draft-checks.json). Owner review is next; research/drafting permission is not publication approval.

**العربية:** أُعدّت مسودتان كاملتان للمراجعة عن أولويات الإصلاح خلال تسعين يوماً وستة أشهر وسنة. افتراض الحكومة المدنية وتفاوت الأمن معلن ولم يُعامل كقرار نهائي للمستخدم. يربط المقال حماية الخدمات والمساءلة المالية باستعادة الإنتاج، ويقيّد تغييرات الأسعار والصرف والملكية بالجاهزية والتمويل، مع خطة لتعثر المساعدات. تتطابق روابط المصادر الثمانية وتبقى حدود الدراسات واضحة. المسودتان محميتان من النشر، دون تاريخ أو غلاف أو اعتماد للنشر.


## 9 November 2026 — New government economic reform horizons

**Status: RESEARCH / OWNER DISCUSSION; NOT APPROVED FOR ARTICLE PUBLICATION.** Owner requested thinking through structural adjustment needed in the first 90 days, six months and year, using the library, Gmail, a remembered meta-analysis and outside sources, following this workplan. Category: Development / تنمية. Proposed focus: sequencing stabilization, public accountability, social protection and productive recovery, including which reforms require readiness conditions rather than fixed dates. This is distinct from Article 5 on monetary stability; its existing currency preferences/questions remain intact.

Working analytical assumption, pending owner clarification: a civilian transition with uneven security/access, with a narrower emergency scenario if major conflict continues. Four questions sent: government/security scenario; practical agenda versus critique of IMF adjustment; policy priorities/red lines; identity/outcome of remembered meta-analysis. No final thesis, title, cover, article date or publication permission inferred.

**Likely remembered source found:** Academia email discovery identified Eltahir et al. (2021), *The Sudan economy “challenge and suggestions” Meta study*, already in Kandaka Library; original publisher PDF read with methodological caveats. It is a four-study synthesis using author-assigned scores, not strong causal evidence of today's reform effects. Earlier ScienceDirect email matches identified Balima/Sokolova (2021), a distinct cross-country IMF-growth meta-analysis; distinguish it from its 2020 working paper and a 2026 unreviewed robustness preprint. Private email access/tracking links are not stored in public research records.

Consulted existing central calibre-2776 original EPUB, with selected partial reading recorded in its note/CATALOG; ERF July 2022 PRR 40 distinguished from November 2022 PB 99. Historical 1986 structural-adjustment entry located; full-text retrieval failed, not claimed read. Current institutional evidence, Sudanese critique and interrupted Thamarat delivery also reviewed with access limits. No new Kandaka catalog records or R2 uploads in this research pass.

Provisional direction: immediate essential-service protection, payment/bank diagnosis, transparent cash budgeting and civilian fiscal oversight; by six months demonstrated transfer delivery, better revenue/FX/debt information and conditional reform preparation; by one year selective bank/enterprise restructuring and locally maintainable productive recovery. No blanket austerity, automatic privatization, unfunded exchange-rate promise or invented macro targets adopted. Cheap staged administration, repair and inclusive payments must be evaluated alongside larger projects. Document funding gaps and actual delivery; distinguish projections, programme commitments and measured outcomes.

[Discussion brief](docs/sudan-first-year-reform-research-2026-11-09.md) · [Source/access record](docs/sudan-first-year-reform-sources-2026-11-09.md). Further drafting follows scope discussion and the existing editorial workflow. No site deployment or other article status change.

**العربية:** طلب المستخدم بحث إصلاحات الاقتصاد لحكومة جديدة خلال تسعين يوماً وستة أشهر وسنة، بالرجوع إلى المكتبة والبريد والمصادر الخارجية. عُثر على الدراسة التجميعية عن الاقتصاد السوداني المنشورة عام 2021، مع تقييد الاستنتاجات بحدود منهجها وبياناتها السابقة للحرب. تُناقش أولوية الخدمات والحماية الاجتماعية والرقابة على المال العام، وشروط الإصلاح النقدي والضريبي والمصرفي وإصلاح الشركات العامة. المسار بحث ومناقشة فقط، دون اعتماد مقال للنشر أو تغيير قرارات مقال العملة.


## 9 November 2026 — Cool-roofs article published and verified

**Status: OWNER APPROVED, PUBLISHED AND VERIFIED LIVE.** Supersedes this article's earlier pending-review/release-in-preparation statuses. Owner instructed “Go ahead and publish” after reviewing the English/Arabic drafts and displayed Ideogram cover.

- [English](https://kandaka.com/development/sudan-cool-roofs-pilot/) · [العربية](https://kandaka.com/ar/development/sudan-cool-roofs-pilot/).
- Release commit `8193ae0592ba37ec8f99a9c56f2f711a4c2e63d0`; Netlify deployment `6af1f8a1fc60b3f6f3df5e20`, ready and published **9 November 2026 at 10:46:21 America/Chicago / 16:46:21 UTC**. Shared editorial release date 16:40:33 UTC; actual publication recorded separately here.
- Full Hugo production build passed; duplicate-cover check passed across 4,021 Markdown files. EN/AR each HTTP 200; complete article bodies matched release output, with five section headings, translation links, Arabic RTL and both Development listings. The same approved 2560×1440 WebP cover matched SHA-256 `6a0f14a0e27e481f5f2e14426984d521e45882313780932483b4860d0498ca03` on public retrieval.
- AI conceptual illustration disclosure and research access limits preserved. Substantive approved text unchanged; review-only captions removed. No other draft approvals, Library catalog edits or file uploads inferred. Existing dirty checkout work preserved.
- Machine-readable receipt: [verification](docs/cool-roofs-publication-2026-11-09.json). Source/cover provenance: [research record](docs/cool-roofs-draft-2026-11-09.md).

**العربية:** نُشر المقال بنسختيه مع الغلاف المعتمد، وتحقق التطابق الكامل للنصين والصورة على الموقع وظهورهما في قسم التنمية. حُفظ الإفصاح عن الرسم المولّد وحدود المصادر. لا يشمل الاعتماد أي مسودة أخرى.


## 9 November 2026 — Cool-roofs article approved for bilingual publication

**Status: OWNER APPROVED; RELEASE IN PREPARATION.** Following review of both linked drafts and the displayed Ideogram cover, the owner instructed “Go ahead and publish”. Approval applies to this English/Arabic article pair and the exact cover only. Both draft flags changed to false, with a shared release timestamp `2026-11-09T16:40:33.959726+00:00`; review-only caption wording removed, substantive text preserved. Pages: `/development/sudan-cool-roofs-pilot/` and `/ar/development/sudan-cool-roofs-pilot/`. AI illustration disclosure and source-access limitations retained. No other article approval or Library change inferred. Live deployment verification will be recorded separately.

**العربية:** اعتمد المستخدم نشر المقال بنسختيه العربية والإنجليزية والغلاف المعروض. حُفظ النص الموضوعي وحدود المصادر والإفصاح عن الرسم المولّد بالذكاء الاصطناعي. يقتصر الاعتماد على هذا المقال وغلافه؛ ويُسجّل التحقق من النشر الفعلي لاحقاً.


## 9 November 2026 — Permanent Kandaka Library ingestion and continuity rules (owner instruction)

**Owner direction: execute Kandaka Library PDF work to completion with minimal routine prompts; persist the workflow so future Kandaka tasks do not restart from zero.** These instructions apply to all future Kandaka Library tasks. Do not confuse Library acquisition with approval to publish editorial articles.

1. **Read this master workplan first** and consult the existing repository scripts, prior acquisition logs, `data/library.json`, `LIBRARY_SOURCES.md`, and R2 inventory before planning a new upload method. Use `find_and_upload_calibre.py` as the existing environment-variable-based upload precedent; do not reinvent a Worker or request user uploads until existing capabilities have been checked. Existing local Calibre/Sudan PDF sources may already contain the desired file.
2. **Use Kandaka-only storage:** `kandaka-library` R2 bucket. Never upload Kandaka files to Nile Book Store buckets or modify Nile objects. The Library previously used multiple R2 locations; reconcile legacy URL prefixes, objects, and catalog counts before declaring hundreds of files missing. Distinguish catalogue records, `download` fields, and physically verified R2 objects.
3. **Direct-download-first for legally eligible PDFs:** verify exact publisher source, title, PDF signature, pages, checksum, attribution, applicable CC/public-domain/permission status and third-party images. Prefer storing verified eligible PDFs in Kandaka R2, preserving DOI/source and bilingual source-critical summaries. If rights are unclear or upload fails, keep the working original source link and document the blocker. Never label an unverified URL as a hosted PDF download. A source-linked entry may be added without waiting for PDF archiving, per the 6 November Library acquisition decision.
4. **Execution order:** inspect existing objects and avoid duplicates; obtain eligible original PDF; upload binary using an existing supported R2 mechanism; verify stored object and public GET/Content-Type; only then update the existing `data/library.json` entry (no duplicate record); check both language views and Netlify deployment; log exact result in this workplan and `LIBRARY_SOURCES.md`. Continue the queue without routine approval requests, but do not fabricate successful operations or run unattended background work without an actual automation.
5. **Security:** older repository upload scripts were observed containing embedded R2 credentials. Treat those credentials as compromised, rotate/revoke them through authorized account controls, and remove embedded secrets from scripts and history where feasible. Never quote, reuse, log or commit credentials; use environment secrets. Do not claim rotation until verified. Avoid disturbing unrelated existing services during rotation.
6. **Current pending batch:** first `fbuil-12-1868485.pdf` (Suakin urban regeneration, Frontiers DOI 10.3389/fbuil.2026.1868485, CC BY; inspect third-party figures), then seven further candidates in `docs/library-direct-download-audit-2026-11-03.md`. The Suakin file was supplied in the ChatGPT conversation, but a successful R2 upload and public retrieval have **not** yet been verified. Do not mark completed. Continue and document item-level blockers, rather than repeatedly telling the owner to switch modes or manually download files.
7. **Editorial safety:** preserve article ideas, theses, categories, references and approvals. DRAFT, IDEA and RESEARCH are never permission to publish. Library PDF ingestion is not editorial publication approval.

**Status at entry:** workflow continuity recorded; PDF upload, credential rotation, catalog edits and live deployment verification remain pending until independently confirmed.


## 9 November 2026 — Cool roofs: bilingual article and Ideogram cover drafted

**Status: DRAFT FOR OWNER REVIEW; NOT APPROVED FOR PUBLICATION.** Owner authorized starting the recommended cool-roofs focus and requested advertising-book-informed Leonardo/Ideogram artwork. English/Arabic drafts: `content/development/sudan-cool-roofs-pilot.{en,ar}.md`, both `draft: true`, no release date. Working title: “Can Cooler Roofs Make Sudanese Homes More Livable?” Category: Development / تنمية.

Thesis: a modest Sudanese occupied-home pilot must measure indoor conditions, household cooling behaviour, local total costs and maintenance; do not promise imported temperature savings. Mukhtar's 1980 Khartoum model-hut research is acknowledged with abstract-only access. Delhi RCT institutional summary reports near-zero indoor temperature reductions; reduced water use is an attributed possible explanation. No fieldwork, Sudanese quotations or health benefits invented. Basher 2023 model paper screened out as numerical evidence due to locality/results limitations. Full source/access and cover provenance: [research record](docs/cool-roofs-draft-2026-11-09.md).

One Ideogram 4.5 conceptual cover generated using 6 existing credits; no purchase. Same candidate in both languages, explicit AI illustration disclosure, no documentary/temperature-result claim. Applied existing partial notes for Ogilvy, visual storytelling, Marketing Made Simple and StoryBrand from the Nile/Kandaka work; no Nike branding. Cover and both article texts await owner review. No unapproved article published or Library catalog changed.

**العربية:** أُعدّت مسودتان لمقال عن اختبار جدوى الأسقف العاكسة في البيوت السودانية، وغلاف تصوري باستخدام Ideogram. يميّز المقال بين حرارة السقف والغرفة، وبين خفض التعرّض للحرارة وتوفير موارد الأسرة، ويقترح قياسات وتكاليف وصيانة محلية. لم تُنفّذ تجربة أو تُجر مقابلات. المقال والغلاف قيد مراجعة المستخدم، ولا يوجد اعتماد للنشر.

## 8 November 2026 — Tombos photograph restored; Kordofan still withheld

Owner-requested deeper location research positively identified the Commons “Kerma Statue” photograph as the unfinished royal statue at Tombos, using inspected archaeological comparison photographs from Munich University and a Purdue thesis. Restored with corrected full English/Arabic captions, uncertain king identity, 2016 camera date, MustafaO credit and CC BY-SA 4.0. Original image preserved.

Verified live EN/AR: [English](https://kandaka.com/images/2026-11-03-image-1-7911fa0c/) · [العربية](https://kandaka.com/ar/images/2026-11-03-image-1-7911fa0c/). Release f3c4094c3f0464216b17b54dd52fa6bf95ab5efa; Netlify 6af153b0fed3c12f1052dc25; actual publication 2026-11-09T05:02:40.636Z; independent complete-body/image verification 05:03:11Z. Full receipt: [photo-location-review-2026-11-08](docs/photo-location-review-2026-11-08.md).

Kordofan steamer Af I 2523 remains withheld: conflicting museum geography, no identified landing place. Archive-study retrieval failed; not claimed read. Next evidence needed is the original inventory caption or independently located matching photograph. No museum outreach sent. Other queues unchanged.

**العربية:** أُعيد نشر صورة التمثال الملكي غير المكتمل في تمبس بعد التحقق من الموقع، مع تصحيح نسبة الصورة السابقة إلى كرمة وإكمال النصوص العربية والإنجليزية وبيانات التصوير والرخصة. ما زالت صورة الباخرة كردفان محجوبة لعدم التحقق من موضع التصوير؛ اسم الباخرة لا يثبت الموقع.

## 8 November 2026 — Inline bookstore rotation deployed; live visual checks complete

**Status: APPROVED, DEPLOYED AND VERIFIED LIVE.** Supersedes the earlier pending-review and browser-timeout status for this change only. Owner explicitly approved the finished preview and instructed deployment.

- Production commit: [`959e0044e8462bcc158882b78b65f1f852d1e38e`](https://github.com/beewax/Kandaka/commit/959e0044e8462bcc158882b78b65f1f852d1e38e).
- Successful [Netlify production deployment `6af1019f3bd87b9897f4e486`](https://app.netlify.com/sites/7b3b219d-135d-4dc8-a000-0d041eca1e08/deploys/6af1019f3bd87b9897f4e486), published 8 November 2026 at **17:12:35 America/Chicago / 23:12:35 UTC**.
- Inline offers now rotate automatically at midnight UTC, synchronized between article translations, and refresh on tab/page return. Existing placement, copy, covers, links, exclusions and no-JavaScript fallback remain intact.
- Live HTML verification: English/Arabic Khartoum-in-1850 pages returned 200, with matching article seed, ten inert offers, one fallback and correct LTR/RTL directions. Served JavaScript exactly matched the reviewed implementation; aid-page exclusions passed. Midnight/lifecycle tests and full Hugo build passed before deployment.
- **Live visual retry succeeded:** both [English article](https://kandaka.com/history/khartoum-in-1850/#nile-promotion-title) and [Arabic article](https://kandaka.com/ar/history/khartoum-in-1850/#nile-promotion-title) checked at **1280 × 900 desktop** and **390 × 844 mobile**. All four views displayed the Meroë offer with loaded cover, readable description and price, and visible call-to-action. No horizontal overflow or clipped advert content; mobile cards stacked correctly; Arabic alignment, cover placement and RTL layout correct. Both languages showed the same offer. No corrective changes were needed. Scope: these sampled live article translations and viewport sizes, not every article/device.

Screenshot evidence: [English desktop](../deliverables/site-updates/inline-ad-rotation-2026-11-07/live-check/english-desktop.png) · [English mobile](../deliverables/site-updates/inline-ad-rotation-2026-11-07/live-check/english-mobile.png) · [Arabic desktop](../deliverables/site-updates/inline-ad-rotation-2026-11-07/live-check/arabic-desktop.png) · [Arabic mobile](../deliverables/site-updates/inline-ad-rotation-2026-11-07/live-check/arabic-mobile.png). Screenshots are local evidence outside the website repository; not public site assets.

**العربية:** نُشر تدوير إعلانات مكتبة النيل داخل المقالات بنجاح بعد اعتماد المالك. اكتملت إعادة الفحص البصري على المقال الحي بالعربية والإنجليزية، بعرض ١٢٨٠ بكسل للحاسوب و٣٩٠ بكسل للهاتف. ظهرت الأغلفة والنصوص والأسعار والأزرار كاملة دون تجاوز أفقي أو قصّ، مع ترتيب صحيح للهاتف واتجاه RTL صحيح للعربية، والعرض نفسه في اللغتين. تجاوزت هذه النتيجة حالة تعذّر الفحص البصري السابقة، ولم تلزم تعديلات إضافية. لا يتغير اعتماد أي مقال أو مسودة أخرى.


## 8 November 2026 — R2 archive reconciliation requires urgent verification

Read-only inspection confirmed `kandaka-library` exists in the connected Cloudflare account and its R2 object-list API returned **170 objects** (all 170 in the response). Current `data/library.json` has **567 records**, including **303 R2 source URLs**. An exact URL-path-to-object-key comparison found **zero matches** against that returned list. This is a serious discrepancy, **not yet proof that 303 public links are broken**: investigate API pagination, alternate bucket/domain provenance, encoded key names, and independent HTTP HEAD/GET checks before changing any source URLs or removing records. The current public r2.dev domain is `pub-0c3bb637d5f54b239fe4a4ef9b08bfe3.r2.dev`; older entries also refer to `pub-a5e3b47fe87749f491660d68e2029284.r2.dev`. Do not assume either hostname is a reliable archive without testing actual files.

The legacy scripts `find_and_upload_calibre.py` and `upload_nubian_to_r2.py` contain **hardcoded R2 credentials** and target `nilebookstore-books`, not `kandaka-library`. **Security action required:** revoke/rotate exposed keys, remove credentials from tracked code/history using a reviewed process, and replace with environment/secret-based Kandaka-specific upload configuration. Do not execute these legacy scripts or reuse the keys. No PDF files were downloaded or uploaded in this read-only investigation. Container network DNS for Nature PDF still fails.

**Next:** confirm bucket inventory and source-link availability; reconcile R2 objects against the 303 records; establish a safe download-to-R2 workflow with verified source rights, PDF magic bytes/page counts, checksums, upload and retrieval verification. Then backfill permitted missing originals without overwriting existing records or changing article approvals. Preserve source-linked entries as fallback until their archive copies are proven accessible.

---

## Amber VERIFIED LIVE — 7 November 2026 / نُشر انتزاع الكهرمان

Published the individually approved English and Arabic article with the exact approved unmodified Bertramz Suakin photograph. Release commit 70355940af3cc5db42365977520c72df7040893e; matching Netlify 6aeff1b87d5e7b79333a7933. Actual publication 2026-11-08T03:52:25.895Z / 7 November 21:52:25.895 CST. Independent live verification matched both complete article bodies and the cover image hash. Both editions retain source links, reading limitations, localized alt text and CC BY 3.0 attribution. [Release evidence](docs/amber-release-2026-11-07.md).

نُشر المقال المعتمد باللغتين مع صورة سواكن المعتمدة في 7 نوفمبر الساعة 21:52 بتوقيت شيكاغو الشتوي. تحققنا مستقلاً من النصين كاملين ومن تطابق صورة الغلاف وظهورها مرة واحدة في كل نسخة.



## 7 November 2026 — Amber article and exact cover approved for bilingual release

Owner explicitly approved the full Arabic draft and the displayed Bertramz Suakin cover and directed publication in English and Arabic, following earlier acceptance of the full English draft. Approved bodies are preserved. The unmodified November 2008 location photograph is the single cover in each edition, with localized alt text and CC BY 3.0 attribution. Publication metadata and release evidence: [release record](docs/amber-release-2026-11-07.md). The previous verified article release was Kisra and Asida on 6 November 00:02:53.473 UTC, more than 48 hours before this release preparation.

اعتمد المالك المسودة العربية والغلاف المعروض، ووجّه بنشر المقال بالإنجليزية والعربية بعد استحسان النص الإنجليزي. حُفظ النصان المعتمدان، واستُخدمت صورة سواكن في نوفمبر 2008 غلافاً واحداً لكل نسخة مع النسبة والترخيص والوصف البديل.



## 7 November 2026 — Amber English accepted, Arabic and cover under review

Owner said “Looks good” after reading the full English draft and requested a suitable cover and the Arabic draft before publication. Preserve the reviewed English text. The full Arabic draft is presented for review alongside a visually inspected Bertramz Suakin location photograph (November 2008, CC BY 3.0). Exact asset and checksum: [review record](docs/C26-01-amber-draft-review-2026-11-07.md). Both article files retain draft:true while the Arabic and cover review is pending.

استحسن المالك النص الإنجليزي، وطلب عرض المسودة العربية وصورة غلاف مناسبة قبل النشر. الصورة المقترحة لسواكن في نوفمبر 2008، بعدسة Bertramz وبترخيص CC BY 3.0. النسخة العربية والغلاف قيد المراجعة.



## 7 November 2026 — C26-01 focused Amber article drafted for owner review

Owner accepted the proposed focus on how The Dislocation of Amber survived, was restored and returned to audiences, and explicitly requested drafting. Completed English draft and full Arabic counterpart: content/culture/from-suakin-to-the-archive.{en,ar}.md. Working title: From Suakin to the Archive: How The Dislocation of Amber Survived / من سواكن إلى الأرشيف: كيف بقي «انتزاع الكهرمان» حياً. Focus and drafting are authorized. Status is USER REVIEW, draft:true. The wider C26-01 cinema history retains its research brief. Source coverage and outstanding checks are recorded in [the review note](docs/C26-01-amber-draft-review-2026-11-07.md).

وافق المالك على التركيز على رحلة بقاء «انتزاع الكهرمان» وترميمه وعودته إلى الجمهور، وطلب كتابة المقال. أُعدّت المسودة الإنجليزية ونسختها العربية الكاملة للمراجعة، مع توثيق حدود المشاهدة والمصادر والحاجة إلى اعتماد الصور والنشر.



## Research acquisition — 6 November 2026 / متابعة البحوث

3 source-linked bilingual catalogue records prepared for Sudan museum collections, displaced living heritage and implemented East African community drainage. See docs/research-acquisition-2026-11-06.md for full critical review and new ART-ICH, ARCH-MUSEUM and URBAN-DRAINS editorial candidates. No PDF archived or protected article altered, and no live deployment verified. Local Calibre database reconciliation remains pending.



## Kisra and Asida VERIFIED LIVE — 5 November 2026

Published English and Arabic with both approved, unmodified photographs. Release commit 95009e92e0919c9498756232db981b364814375e; matching successful Netlify deployment 6aed18f082a30d991b4457d1. Actual publication 2026-11-06T00:02:53.473Z / 5 November 18:02:53 CST. Complete live bodies match checked production: 5857 EN / 4456 AR characters, six sections, one cover and one asida image each. Both live image SHA256 hashes match reviewed originals; credits, licences, alt text and Arabic RTL retained. Receipt docs/kisra-asida-release-2026-11-05.md. No other draft approvals or schedules changed.

نُشر مقال الكسرة والعصيدة باللغتين مع الصورتين المعتمدتين، وتحققنا من النصين كاملين والصورتين والاعتمادات والتراخيص. لا تغيير في اعتماد المسودات الأخرى.


## 5 November 2026 — Kisra and Asida individually approved for bilingual publication

Owner reviewed the complete English article and both actual photographs, then explicitly authorized final checks and publication in Arabic and English with those photos. Prepared culture/kisra-asida-sudan-food-history.{en,ar}.md from the existing full bilingual review drafts. Kisra photograph is the single cover; asida is the body image. Preserve source links, Evon2023 CC BY-SA 4.0 and Shiraz Shosho CC0, date/locality limits. Final source refresh supports the reviewed claims; no thesis change. Removed internal draft/review labels only and retained public source-scope disclosures. Other review drafts remain unapproved. Release/deployment/live verification recorded separately in docs/kisra-asida-release-2026-11-05.md.

اعتمد المالك نشر مقال الكسرة والعصيدة باللغتين مع الصورتين المعروضتين. تُستخدم صورة الكسرة غلافاً وصورة العصيدة داخل النص، مع حفظ الاعتمادات والتراخيص وحدود التواريخ والمصادر. لا يشمل الاعتماد المسودات الأخرى.


## 3 November 2026 — Rewind Forward / الرجوع إلى الأمام

Added one bilingual film preservation project profile. AFAC lists Cimatheque and Sudan Film Factory under its 2024 grant cycle. NACP confirms the 27-month project scope. The 2026 FIAF symposium identifies the Shariffe and Al-Abnoudy archival focus. The primary sources describe scope, with no final restoration inventory or public availability verified. AFAC reserves rights. The record links to the funder profile. No duplicate found in either live Library edition, repository data, inventory, Calibre export, live Calibre database or central reference catalog. Repository count is 564.

أضيف سجل ثنائي اللغة لمبادرة «الرجوع إلى الأمام» لحفظ الأرشيف السينمائي. عام 2024 هو سنة المنحة. يربط السجل بصفحة المموّل، ويبيّن الملخص حدود التحقق من الترميم والإتاحة للجمهور.

[AFAC project record](https://www.arabculturefund.org/Projects/7488) · [NACP project profile](https://na-cp.org/en/project/rewind-forward) · [FIAF symposium](https://www.fiafnet.org/pages/Events/2026-Rabat-Symposium-Session-3.html)


## 3 November 2026 — Library direct-download-first policy

**Owner preference approved:** When lawful and technically feasible, host eligible full-text documents in Kandaka's own Library storage and provide a direct on-site download, rather than relying solely on publisher hyperlinks. Preserve original publisher/DOI link, author, citation, provenance, rights and checksum. Eligible: public-domain works, appropriately licensed redistribution (verify third-party figures separately), or explicit permission. When rights are uncertain/restrictive or binary access/upload fails, retain the official source/download link and clearly label the blocker; do not imply a file has been archived. Use the dedicated Kandaka library storage path/bucket, not Nile Book Store storage. Audit existing source-only entries for rights, duplicates, downloadable full texts and priority; add PDFs only after actual storage and retrieval verification. Show 'Download PDF' only for a verified direct file; otherwise 'Read at source'. Keep English/Arabic summaries, original citation, and newly added entries first. No article publication authorization is implied.



## A18 VERIFIED LIVE — approved queue complete / اكتملت سلسلة النشر المعتمدة

Miseeda is independently verified live in English and Arabic. Release 0f6fc626f9fbd894bb164cddf7cf6f20ac5f7134; matching Netlify 6ae93f3215ff2dea3cb93de8. Actual publication 2026-11-03T01:56:54.581Z / 2 November 19:56:54.581 CST. Verified by 2026-11-03T03:30:20Z: complete bodies match checked build, single exact approved S. Lenarczyk cover/hash each. Approved bodies unchanged; only release metadata changed. See docs/A18-release-2026-11-02.md. Do not republish A18 or completed queue items. The approved sequence through A18 is complete; remove only its publication automation. Other monitors and all review-only draft approval boundaries remain unchanged.

نُشر «مسيدة» باللغتين مع الغلاف المعتمد وتحققنا من النصين كاملين. اكتملت سلسلة المقالات المعتمدة حتى A18؛ تُنهى أتمتة نشر هذه السلسلة وحدها، وتبقى المسودات غير المعتمدة والجداول الأخرى على حالها.


## 2 November 2026 — Standing research-to-Library and article workflow / قاعدة دائمة للبحث والمكتبة والمقالات

**Automation:** Existing Kandaka Research Watch prompt updated 2 November 2026 to carry these same instructions on future scheduled runs; its Monday/Thursday schedule was preserved. This does not guarantee unattended PDF uploads when permissions or binary access are unavailable.

**Owner direction:** Do not stop at research recommendations. For every meaningful research watch, search for additional worthy original papers, datasets, official reports, art/cinema/heritage sources and implemented international comparators; screen current Library and Calibre export first; verify sources, dates, licenses, duplicates and whether the full text was actually reviewed. Where legally permitted and technically accessible, obtain and verify PDF files for Kandaka's library storage; otherwise link the official source, explain the blocker and never claim storage. Write substantive bilingual Library summaries, revise editable articles or create review-gated new article ideas, and update this master workplan and `LIBRARY_SOURCES.md` on each substantive pass. Preserve individual article approval, cover, translation and publication controls. Record real commit/deployment evidence separately.

**Executed this pass:** Five new bilingual source-linked entries in `data/library.json`: SUM Middle Stone Age database; Sudan Nile flood susceptibility; Omdurman heat; World Bank *Urban Awakening*; Suakin urban regeneration. Repository catalogue count **563** (previously 558), live site not independently verified. Four urban/transport article language files received dated November evidence addenda. No PDFs were stored: official Nature PDF download failed and no verified binary upload path to Kandaka R2/Calibre was available. Full rights, source review level, download limitations, commits and next steps: [2 November acquisition log](docs/library-acquisition-2026-11-02.md). This is not authorization to alter A17's approved published text or the A18 release package.

**Next editorial candidates:** Sudan cool-roofs pilot (original bilingual case-study draft, no automatic publication); Suakin heritage-led regeneration; safe archaeological data stewardship; local municipal finance and flood-safe 5–10-minute neighborhoods. For each, compare measured outcomes, implementation and maintenance costs, skills, cheaper alternatives and Sudan-specific risks. Verify Netlify live catalogue and article deployment separately.

**العربية:** تعليمات دائمة: لا تتوقف المتابعة عند التوصيات. افحص المكتبة وفهرس كاليبر والتكرار والحقوق أولاً؛ ابحث عن أبحاث جديدة جديرة بالإضافة؛ حاول تنزيل ملفات PDF المسموح بها والتحقق منها وحفظها عند توفر مسار رفع موثوق، وإلا فاربط المصدر الأصلي. أضف ملخصات عربية وإنجليزية، وحدّث المقالات المسموح تعديلها، وسجّل ما تم وما تعذر في خطة العمل وسجل المصادر في كل دورة. أُضيفت خمسة سجلات بحثية وأربعة تحديثات للمقالات في المستودع؛ عدد السجلات 563، ولم يُثبت النشر الحي أو حفظ ملفات PDF. لا تتغير صلاحيات نشر المقالات المعتمدة.

---

## 1 November 2026 — Library acquisition reconciliation

Owner authorized continuation of the three-source Library acquisition. All three were already committed in 8ce2c61 and independently found live once in each language. Correct count: 558 (557 minus two reconciled duplicates plus three). This continuation corrects the stale introduction count, completes metadata and refines bilingual source limitations. See [acquisition verification](docs/library-acquisition-2026-11-01.md) for publisher evidence, rights, Calibre checks and Rewind Forward's later-candidate status. No article text, approval, cover, draft flag, release date or automation is changed. A18's existing gate remains in force.

تحققنا من وجود المصادر الثلاثة باللغتين مرة واحدة لكل مصدر؛ العدد الصحيح 558. صُححت البيانات وحدود المراجعة، وبقيت مبادرة حفظ الأفلام مرشحاً لاحقاً. لا تغيير في المقالات أو اعتمادها أو تسلسل نشرها.

## 3 November 2026 — V26-01 on hold at owner's request

Pause the bilingual video section and its first entry, كبرنارتي (Kobernarti), until the owner asks to resume. Preserve the existing drafts. Video sourcing, transcription, translation, site integration, and publication are on hold. The earlier preparation decision is retained below for context.

## 31 October 2026 — V26-01 bilingual video collection approved for preparation

Owner requests adding videos to kandaka.com in the vein of the supplied @lmsatzool Kobernarti clip and agrees to Arabic/English presentation and translation. Working collection: Sudan in Focus / السودان عن قرب. Scope: original platform embeds with creator credit, translated title/introduction, verified filming dates when available, and translated speech only after actual audio/reliable transcript review. No rehosting, altered subtitles, creator outreach, recurring automation, or changes to article release cadence authorized by this exchange.

V26-01 candidate: https://www.tiktok.com/@lmsatzool/video/7686927744877284630 (owner short link https://www.tiktok.com/t/ZPLPLy9yw/). Browser accessed original Arabic description: «كبرنارتي.. القرية السودانية التي أدهشتني بنظافتها!». English description translation prepared; complete playback, spoken transcript and filming date unverified. Do not invent spoken translation, claim an independent cleanliness ranking, or present footage as current. Source/platform viewing problems are recorded as access limits, not absence of content.

Implementation prepared in project workspace kandaka-video-work: paired draft section and entry, reusable TikTok iframe shortcode with original-source fallback. Not committed or deployed. First candidate stays draft pending playback/transcript and embed review; no public publication claim. SUDIA YouTube and Living in Nubia are discovery leads, not reviewed/approved video entries. Preserve all existing article approvals and 48-hour publication rules.

وافق المستخدم على إعداد مختارات فيديو لموقع كنداكة، مع تقديم عربي وإنجليزي وترجمة دقيقة. فيديو كبرنارتي هو المرشح الأول؛ أمكن قراءة وصفه الأصلي فقط، ولم يُتحقق من الصوت الكامل أو تاريخ التصوير. تبقى الصفحات مسودات حتى المراجعة، ولا تتغير قواعد نشر المقالات.


## A17 VERIFIED LIVE — 31 October 2026 / نُشر مقال حماية ذاكرة السودان

Protecting Sudan’s Memory is published and independently verified in English and Arabic. Release commit3d6aa9435410e5a03aa7f7c6c87a7fa410aa343b; matching Netlify6ae66030774281fbc2353c35. Actual publication2026-10-31T21:40:58.737Z /16:40:58.737CDT; verified by21:41:12.610UTC. Complete live bodies match checked production; single exact David Stanley2013 cover/hash in each. Approved bodies unchanged; seven-source limitations preserved. See docs/A17-release-2026-10-31.md. Do not republish A17.

NEXT ONLY A18 Miseeda, exact final bilingual package approved30October. NOT BEFORE2026-11-02T21:40:59Z /15:40:59America/Chicago(CST), and final checks; at least48hours after A17 actual release. DST changes local clock, not spacing. Preserve exact approved bodies/cover and30October hashes. Review-only drafts remain excluded.

نُشر «حماية ذاكرة السودان» باللغتين وتحققنا من النصين والغلاف. التالي «مسيدة» بنسخته النهائية المعتمدة، لا قبل2نوفمبر2026 الساعة3:40:59مساءً بتوقيت شيكاغو الشتوي وبعد الفحوص النهائية. لا تغيير في اعتماد المسودات الأخرى.


## 30 October 2026 — A18 exact final-review package approved

The owner explicitly approved Miseeda in both English and Arabic with the reviewed cover: “I approve Miseeda in both English and Arabic with this cover. Publish it in the agreed sequence and keep the shared work file updated so Claude knows.” This confirms the precision-edited A18-final-review-2026-10-29 pair, superseding its historical NOT APPROVED markers and resolving the version uncertainty identified in the 30 October audit. Earlier 29 October approval remains part of the history. Exact approved draft hashes and scope are recorded in docs/A18-approved-package-2026-10-30.md. Both editions remain draft:true until the release gate.

A17 remains next, no earlier than 2026-10-31T21:35:42Z and after final checks. A18 follows at least 48 hours after A17's actual successfully deployed and independently verified publication; no fixed A18 publication date is promised. Preserve the reviewed full bilingual text, exact S. Lenarczyk cover, attribution, CC BY 4.0 licence and source limitations. Only release metadata/draft flags may change without further approval; substantive changes require owner direction. Batch preparation/documentation without an extra Netlify build; publish articles separately in the agreed sequence.


## 29 October 2026 — Expanded research scope: art, archaeology and urban planning

**Status:** Research-source expansion approved; no article publication authorized. The full requirements and implementation tests are preserved in [the research addendum](docs/kandaka-research-scope-art-archaeology-urban-2026-10-29.md).

Standing searches now explicitly include Sudanese visual art and creative industries; Nubian/Kushite/Funj archaeology, conservation and community-led heritage; and climate-adapted urban planning, housing, dedicated public transport, accessibility and 5–10-minute essential-services neighborhoods. Look for demonstrated low-cost projects from Africa, Asia, the Middle East and Latin America that Sudan could adapt using local skills and materials. Each example requires documented outcomes, cost/maintenance where available, institutional capacity, Sudan-specific adaptation, risks, cheaper alternatives and an implementation horizon. Screen Kandaka/Calibre for duplicates, confirm source/rights, and prepare bilingual editorial summaries and rights-cleared marketing images for review. Research findings do not change article-specific approval statuses or publication schedules.


## A16 VERIFIED LIVE — 29 October 2026 / نُشر مقال كسب العيش

Making a Living in Sudan is published and independently verified in English and Arabic. Release commit584532d887e27840d8dfb7945a318537df16fcb0; matching Netlify deployment6ae3bbf2b8d1622b16271601. Actual publication2026-10-29T21:35:41.267Z /16:35:41.267CDT; verified by21:35:59UTC. Both complete bodies match checked build, single approved Omdurman cover/hash. Sources refreshed without substantive body changes. See docs/A16-release-2026-10-29.md. This supersedes older A16-next/draft statements.

NEXT A17 Protecting Sudan’s Memory, individually approved29October, NOT BEFORE31October2026 21:35:42UTC /16:35:42CDT and final checks. Then approved A18 Miseeda, minimum48hours after A17 actual verified release. Preserve reviewed source limitations/covers. No permissions expanded to other drafts.

نُشر مقال كسب العيش باللغتين وتحققنا من النصين والغلاف. التالي «حماية ذاكرة السودان» بعد48ساعة على الأقل، ثم «مسيدة»، وفق الاعتماد الفردي المسجل والفحوص النهائية.


## 29 October 2026 — A17 and A18 individually approved / اعتماد A17 وA18

After the final bilingual A17 evidence review and A18 text/cover preview, the owner replied “Approved :)” to the explicit statement that Protecting Sudan’s Memory and Miseeda awaited approval. Approval covers both reviewed articles in English and Arabic and their reviewed covers. This supersedes their prior individual approval holds only. Preserve A17 /images/uploads/sudan-national-museum-2013.jpg (David Stanley, 12 February 2013, CC BY 2.0) and A18 /images/uploads/miseeda-church-lenarczyk.png (S. Lenarczyk, figure 2 of the 2026 Antiquity article, CC BY 4.0, capture date unspecified), with bilingual attribution, alt text and historical/access disclosures.

Order remains A16 Making a Living in Sudan, A17 Protecting Sudan’s Memory, A18 Miseeda. Each release must follow the previous actual successfully deployed and independently verified article by at least 48 hours. Keep draft:true until eligible and final evidence/link/parity/build/cover checks pass. No immediate publication or calendar guarantee is implied. A17 uses the completed evidence-reviewed pair from be6d4eedbe04cafd7eb13782047687d17de4ba7d and docs/A17-evidence-review-2026-10-28.md; preserve its distinction between KCL summary coverage and full-report review. A18 preserves uncertainty over carving identity/date and oral memory limits. No further approval needed within this reviewed scope; material text/thesis/cover changes still require owner direction. Other review-only ideas/drafts are unaffected.

وافق المالك على مقالي «حماية ذاكرة السودان» و«مسيدة» بنصيهما العربي والإنجليزي وغلافيهما المعروضين. يرفع ذلك تعليق الاعتماد الفردي لهذين المقالين فقط. يبقى الترتيب بعد مقال «كيف يكسب السودانيون عيشهم؟»، بفاصل لا يقل عن ٤٨ ساعة من النشر الفعلي المتحقق منه، وبعد الفحوص النهائية. لا يتضمن هذا الاعتماد نشراً فورياً أو تغييراً لوضع المسودات الأخرى.


## A17 evidence review completed — 28 October 2026 (America/Chicago)

Owner requested the final bilingual evidence review and a preview BEFORE approval. Both complete Protecting Sudan’s Memory drafts now have aligned, explicitly cited treatments of Sudan Virtual Museum, Sudan Memory and community knowledge, with source limits and Kandaka proposals distinguished. Seven matching source notes; historical 2013 David Stanley cover preserved. See docs/A17-evidence-review-2026-10-28.md and content/culture/protecting-sudans-memory.{en,ar}.md. Status remains USER REVIEW / NOT APPROVED, both draft:true; no release or scheduling authorization inferred. Owner review is next; any eventual release still requires individual approval and normal final checks/48-hour cadence.

اكتملت مراجعة الأدلة ومواءمة النصين العربي والإنجليزي لمقال «حماية ذاكرة السودان»، مع سبعة مراجع متطابقة وبيان حدود المصادر والفصل بينها وبين مقترحات كنداكة. حُفظ غلاف المتحف المؤرخ في 2013. يظل المقال مسودة بانتظار مراجعة المالك واعتماده الفردي؛ لم يُنشر ولم يُغيّر موعده.


## 27 October 2026 — A16 individually approved / اعتماد A16

User reviewed the full English draft and actual Omdurman market cover in chat and explicitly approved using this exact cover for BOTH English and Arabic and publishing Making a Living in Sudan as scheduled. This supersedes the A16 hold below ONLY; A17/A18 still need individual approval. Preserve /images/uploads/omdurman-livelihoods-2009.jpg, Petr Adam Dohnálek attribution, 14 August 2009 date, CC BY-SA 3.0 CZ/source links and localized historical-photo disclosure. Both complete draft editions currently reference that exact cover. Keep draft:true until the eligible release run and final source/bilingual/build/cover checks pass. Earliest release 29 October 2026 21:31:15 UTC / 16:31:15 CDT, at least48h after A15 actual publication. No additional approval needed within this scope; no early release.

وافق المستخدم بعد مراجعة المسودة والغلاف على نشر مقال «كيف يكسب السودانيون عيشهم؟» باللغتين مع صورة سوق أم درمان نفسها المؤرخة في 14 أغسطس 2009، مع حفظ اسم المصور والترخيص والإفصاح عن تاريخ الصورة. يرفع هذا اعتماد A16 وحده؛ ويظل A17 وA18 بانتظار اعتماد فردي. لا نشر قبل 29 أكتوبر 2026 الساعة 4:31:15 مساءً بتوقيت شيكاغو وبعد الفحوص النهائية.

Visibility check27October: A15 full English/Arabic pages, both homepages and both Development listings return200 and contain the article/link. No missing live listing reproduced; opened direct English article for user. No site-code change made.

## A15 VERIFIED LIVE — 27 October 2026 / نُشر مقال صغار المزارعين

Approved EN/AR pair published and independently verified, exact approved Gezira cover preserved. Release commit 0630ddb2e0456bfd452226a28af6d263e3d25fa8; matching successful Netlify deployment 6ae117e557288048fe632630; actual publication 2026-10-27T21:31:14.643Z / 16:31:14.643 CDT; verification 21:31:34 UTC. Complete live bodies match checked production, single cover per edition and matching SHA256. Source refresh required no substantive text changes. See docs/A15-release-2026-10-27.md. A13 forthcoming notes converted to corresponding related-reading links only after A15 verification.

Next A16 Making a Living in Sudan remains HOLD FOR INDIVIDUAL OWNER APPROVAL. Earliest possible release 29 October 2026 21:31:15 UTC / 16:31:15 CDT, only if approved and fully checked; this is not a promised publication date. A17/A18 retain individual approval holds and 48-hour actual-release spacing. Never republish A15 or infer permission for review-only drafts.

نُشر مقال صغار المزارعين وتحقّقنا من النصين والغلاف مباشرة. موعد النشر الفعلي ٢٧ أكتوبر ٢٠٢٦ الساعة ٤:٣١:١٤ مساءً بتوقيت شيكاغو. المقال التالي عن كسب العيش ينتظر اعتماداً فردياً، ولا يُنشر قبل ٢٩ أكتوبر الساعة ٤:٣١:١٥ مساءً وبعد الفحص. لا يغيّر ذلك حدود اعتماد المقالات الأخرى.

## 26 October 2026 — Current publication gate and approval reconciliation / ضبط بوابة النشر والاعتماد

Owner explicitly requested auditing the live categories, Funj relocation and actual publication automation, and preparing A15 without early publication. This current instruction supersedes older blanket A16–A18 publication permissions and stale calendar targets. A13 and A14 are already published; do not republish them. A14's successful Netlify deployment 6ade71f17840a0c0a0468158 was independently rechecked: actual publication 2026-10-25T21:18:41.968Z / 16:18:41.968 CDT. Therefore A15 must not publish before **27 October 2026 16:18:42 America/Chicago / 21:18:42 UTC**.

A15 retains its 25 October individual approval for the full English/Arabic text and exact `/images/uploads/gezira-farming-leonardo.jpg` cover, including localized alt text and AI disclosures. Keep both drafts protected until eligible and all final checks pass. After A15 is verified live, replace A13's forthcoming notes with the corresponding language related-reading links. The stored 22 October frontmatter date is an obsolete planning date, not a publication claim; set actual release metadata only during authorized release.

**A16 Making a Living in Sudan, A17 Protecting Sudan's Memory, and A18 Miseeda: HOLD FOR ARTICLE-SPECIFIC OWNER APPROVAL.** Each must also follow the previous actual successful, independently verified article release by at least 48 hours; no fixed release dates are promised. Earlier queue-wide authorization or “no additional approval needed” wording cannot bypass this current instruction. Do not skip a held article or publish other material in its place. Food/coffee, everyday archaeology and wildlife drafts remain USER REVIEW only; P01–P07 and C26-01–C26-03 retain their existing IDEA/RESEARCH/review boundaries.

Actual automation audit: existing `kandaka-six-article-publication-sequence` remains ACTIVE, with the same target chat and two-day cadence. No duplicate created. Its stale prompt was replaced with the current gate, exact cover, release verification requirements and A16–A18 individual approval holds. Scheduler database exposed that the former next run was 27 October 21:17:05 UTC, before the gate despite older prose describing a Chicago evening schedule. The same automation was adjusted to nominal 21:20 UTC every two days; current recorded next run is **27 October 2026 21:23:05 UTC / 16:23:05 CDT**, including jitter. This is a run time, not a guarantee of successful publication. Independently enforce absolute UTC and actual-release spacing across later jitter/DST changes. Separate progress, Library, artwork, photo and social automations are unchanged.

Fresh live verification: bilingual History/Culture sections and category indexes (`/category/`, `/ar/category/`) return 200. Funj is live under History with the approved titles: “The Funj Sultanate: Three Centuries of Power on the Blue Nile” and “سلطنة الفونج: ثلاثة قرون من القوة على النيل الأزرق”. Old Ideas URLs return 200 HTML meta-refresh/canonical redirects to matching History editions; do not claim HTTP 301. Arabic RTL and translation links verified in HTML. A13/A14 return 200; A15–A18 return 404 in both languages. This supersedes the old unimplemented/blocked category status only for these verified items, not unrelated pending website work.

Details and A15 preflight evidence: `docs/A15-preflight-2026-10-26.md`. Preparation and documentation do not authorize or constitute early publication.

طلب المستخدم تدقيق الموقع والأتمتة الفعلية وتجهيز مقال صغار المزارعين دون نشر مبكر. يبقى موعده الأدنى ٢٧ أكتوبر ٢٠٢٦ الساعة ٤:١٨:٤٢ مساءً بتوقيت شيكاغو، بالنصين والغلاف المعتمدين. الأتمتة الحالية مفعّلة دون تكرار، وموعد تشغيلها المسجل بعد التصحيح ٤:٢٣:٠٥ مساءً؛ وهو موعد تشغيل لا وعد بنشر ناجح. تتطلب المقالات A16–A18 اعتماداً فردياً لكل مقال وفاصلاً لا يقل عن ٤٨ ساعة من النشر الفعلي السابق. تبقى مسودات المراجعة والأفكار والبحوث خارج الإذن بالنشر.



## Verified publication / التحقق من النشر

Production build and cover audit passed. Both local rendered editions and independently downloaded live pages passed the bilingual Library validation: 557 cards, complete matching titles/authors/summaries/source links, one canonical May 2025 World Bank report. Release commit 4c08989c498689fcff04c90047dd9804f10368ff; Netlify deployment 6adfe3194827168a5dfbca2a; actual publication 26 October 2026 23:33:37.650 UTC / 18:33:37.650 CDT; independent verification 23:33:57 UTC / 18:33:57 CDT. Live URLs: https://kandaka.com/library/ and https://kandaka.com/ar/library/ . Local work was prepared in an isolated latest-main archive; original working checkout preserved.

نُشرت الإضافتان وتحققنا مباشرة من النسختين العربية والإنجليزية، بما يشمل العناوين والمؤلفين والملخصات وروابط المصادر وعدد المواد البالغ 557. النشر الفعلي في 26 أكتوبر 2026 الساعة 18:33:37 بتوقيت شيكاغو، والتحقق الساعة 18:33:57. لا تغيير في المقالات أو جداولها.


## 26 October 2026 — Two Library additions approved / اعتماد إضافتين للمكتبة

User requested uploading the two weekly recommendations as usual: Eastern Sudan sorghum product profiles and Sudan rice economywide scenarios. Add complete bilingual catalogue summaries, authors, titles and source links; no mirrored PDFs. Rice is explicitly abstract-only, with model assumptions unverified. Prepared count 557; deployment and live verification must be recorded separately. This approval does not change article publication dates or flags.

اعتمد المستخدم إضافة دراستَي مواصفات أصناف الذرة الرفيعة في شرق السودان وسيناريوهات الأرز إلى المكتبة، بعناوين وأسماء مؤلفين وملخصات عربية وإنجليزية وروابط المصادر. يُوضح أن ورقة الأرز قُرئت من ملخصها فقط. العدد المعدّ 557، ويُسجل التحقق من النشر على حدة، دون تغيير جدول المقالات.

## A14 VERIFIED LIVE — 25 October 2026 / نُشر A14

Dressed for Power is independently verified live in English and Arabic. Release commit 953ed4ed3ae492b70ea760290124f31502c9f981; Netlify deployment 6ade71f17840a0c0a0468158; actual publication 25 October 2026 21:18:41.968 UTC / 16:18:41.968 CDT; verification 21:18:55 UTC / 16:18:55 CDT. Both full article bodies match the checked build (36 text blocks each), with one approved Faras cover per page and matching image SHA256. Details: docs/A14-release-2026-10-25.md. A15 Small Farmers is next, no earlier than 27 October 2026 16:18:42 CDT / 21:18:42 UTC, and only after final release checks. Its full text and exact Gezira illustration were approved on 25 October for both editions. No further approval needed within that scope. Then A16, A17, A18, at least 48 hours after each actual release. Review-only cultural/nature drafts remain excluded.

نُشر «أزياء السلطة» وتحقّقنا من النص الكامل في النسختين العربية والإنجليزية ومن تطابق الغلاف المعتمد. موعد النشر الفعلي: ٢٥ أكتوبر ٢٠٢٦ الساعة ٤:١٨:٤١ مساءً بتوقيت شيكاغو. يلي ذلك مقال صغار المزارعين، بعد ٤٨ ساعة على الأقل من هذا الموعد وبعد الفحوص النهائية، بالغلاف نفسه الذي اعتمده المستخدم للغتين. لا يشمل هذا الإذن مسودات الثقافة والطبيعة قيد المراجعة.

## 25 October 2026 — A15 text and cover approved / اعتماد نص A15 وغلافه

The user reviewed the full Small Farmers draft and Gezira-inspired Leonardo cover in chat and explicitly approved using this exact cover for BOTH Arabic and English and publishing as scheduled. Preserve /images/uploads/gezira-farming-leonardo.jpg, localized alt text and AI illustration disclosures. No additional approval is required within this scope. Keep A15 after A14 Dressed for Power, at least 48 hours after A14's actual successful release; verify that release rather than assuming a calendar target was met. Complete final source, bilingual and production checks before release and independently verify both live editions. On A15 publication, convert A13's forthcoming note into the corresponding EN/AR related-reading links. This approval record is not a publication claim; draft flags and schedules remain unchanged.

راجع المستخدم مسودة مقال صغار المزارعين والغلاف المستلهم من الجزيرة، ووافق صراحة على استخدام الغلاف نفسه للنسختين العربية والإنجليزية والنشر حسب الجدول. تُحفظ النصوص البديلة والإفصاحات عن الرسم المولّد. لا يلزم اعتماد إضافي ضمن هذا النطاق. يأتي A15 بعد مقال الملابس والسلطة بفاصل لا يقل عن ٤٨ ساعة من النشر الفعلي الناجح، وبعد الفحوص النهائية والتحقق من النسختين مباشرة. عند نشره تُحوّل إحالة A13 المرتقبة إلى روابط القراءة المكملة باللغتين. هذا توثيق للاعتماد وليس إعلاناً عن النشر.

## 24 October 2026 — A14 final checks and scheduled release / فحص A14 والنشر المجدول

User reconfirmed publishing Dressed for Power in both languages after the 48-hour gate: no earlier than 24 October 21:14:24 CDT. Existing publication automation moved to 21:15 Chicago every two days; actual-release spacing still applies. Full bilingual/source/cover review and isolated production build passed; protected drafts refreshed only for research date and canonical museum URLs. Details: docs/A14-final-checks-2026-10-24.md. NOT YET PUBLISHED. A15 follows at least 48 hours after actual A14 deployment; other queues and review-only drafts unchanged.

اكتملت مراجعة النسختين والمصادر والغلاف واختبار البناء المعزول. جُدول تشغيل النشر الساعة ٩:١٥ مساءً بتوقيت شيكاغو، بعد اكتمال الفاصل المطلوب. لم يُنشر المقال بعد؛ تبقى النسختان محميتين حتى تنفيذ النشر والتحقق المستقل، ويليه A15 بعد ٤٨ ساعة على الأقل من النشر الفعلي.

## 24 October 2026 — Van Gogh correction / تصحيح لوحة فان غوخ

**Status: APPROVED FOR REMOVAL.** After reviewing the actual image, the user approved removing Vincent van Gogh's 1889 `Wheat Field with Cypresses` from Kandaka. Although a significant artwork, it has no substantive Sudanese, Nubian, Kushite, Nile Valley or African connection. Remove it from both English and Arabic collection data. This continues the requirement that every future gallery candidate be shown to the user and approved before deployment.

## 24 October 2026 — German book-cover correction / تصحيح غلاف الكتاب الألماني

**Status: APPROVED FOR REMOVAL.** After reviewing the object image, the user approved removing Johann Jakob Bruglocher II's mid-eighteenth-century German silver book cover from Kandaka because it has no substantive Sudanese, Nubian, Kushite, Nile Valley or African connection. Remove the record from both English and Arabic collection data. Future gallery candidates must be shown to the user and approved before deployment.

## 24 October 2026 — Homepage art relevance correction / تصحيح صلة الفن في الصفحة الرئيسية

User approved removing the unrelated 1893 French `Jane Avril` poster from Kandaka and restricting homepage artwork rotation to records explicitly classified as Sudanese, Nubian or Kushite (`sudan-nubia`). The broader gallery may retain other international works pending individual review, but they no longer qualify for homepage display. The approved replacement pool includes the rights-verified Kushite-period gold ram’s-head amulet, described conservatively as Egypt or Sudan, possibly Nubia, because the museum does not give a confirmed Sudanese findspot. This is a visual-curation correction, not approval of a new article.

وافق المستخدم على إزالة ملصق «جان أفريل» الفرنسي غير المرتبط بالسودان من كنداكة، وقصر تدوير أعمال الصفحة الرئيسية على المواد المصنفة صراحة ضمن السودان أو النوبة أو كوش (`sudan-nubia`). يمكن أن تبقى أعمال عالمية أخرى في المعرض الأوسع إلى حين مراجعتها منفردة، لكنها لا تتأهل للعرض في الصفحة الرئيسية. تشمل مجموعة البدائل المعتمدة تميمة ذهبية على هيئة رأس كبش من العصر الكوشي، مع وصف موقعها بحذر: مصر أو السودان، وربما النوبة، لأن سجل المتحف لا يحدد موقع اكتشاف مؤكداً داخل السودان. هذا تصحيح في الاختيار البصري وليس اعتماداً لمقال جديد.

## A13 VERIFIED LIVE — 22 October 2026 / نُشر A13

Beyond the Farm published in English and Arabic at21:14:23.455CDT, verified21:15CDT. Release commit a0b3f255e3e8660c61839980d0f91537786f7eb1; Netlify6adac2b77f3543aa28fa9acc. Full bilingual bodies and approved cover independently verified. Evidence: docs/A13-release-2026-10-22.md. NextA14 no earlier than24October21:14:24CDT; retain48-hour intervals. A15 forthcoming cross-reference retained. No cultural/nature review drafts approved by this release.

نُشر «ما وراء المزرعة» وتحقّقنا من النسختين والغلاف. المقال التالي عن الملابس والسلطة في النوبة المسيحية، بعد48ساعة على الأقل من النشر الفعلي.


## 22 October 2026 — A13 release preparation / تجهيز نشر A13

User explicitly requested publishing Beyond the Farm now in Arabic and English after final checks. The 48-hour H01 gate has passed. Both editions retain the forthcoming A15 reference and approved Omdurman illustration. Sources refreshed22October; no new empirical finding or thesis change. Release evidence: docs/A13-release-2026-10-22.md. A14 is next only after48hours from A13's successful deployment. A14–A18 remain draft-protected; the three cultural/nature review drafts are not authorized here.

طلب المستخدم نشر «ما وراء المزرعة» باللغتين بعد الفحص النهائي. أُعيد فحص المصادر، مع الحفاظ على الإحالة إلى مقال صغار المزارعين والغلاف المعتمد. يبقى المقال التالي بعد48ساعة من النشر الفعلي؛ ولا يشمل هذا الإذن مسودات الطعام والآثار والطبيعة قيد المراجعة.


## 21 October 2026 — A13/A15 companion reference

User accepted the article and requested a reference to the companion small-farmers article. Added matching English/Arabic forthcoming notes in A13 (Beyond the Farm), naming A15 (What Sudan’s Small Farmers Need to Rebuild). No link to an unpublished page; both draft flags and dates unchanged. When A15 is independently verified live, replace the forthcoming note in BOTH A13 editions with a related-reading link to the corresponding language URL: /development/sudan-small-farmers-rebuild/ and /ar/development/sudan-small-farmers-rebuild/. This is related reading, not independent evidence. Preserve current release order and 48-hour spacing.

أُضيفت إحالة باللغتين في مقال المشروعات الصغيرة إلى المقال المرتقب عن صغار المزارعين، دون رابط غير منشور. عند التحقق من نشر مقال المزارعين، تُستبدل الإحالة المرتقبة برابط القراءة المكملة باللغة المناسبة في النسختين، مع الحفاظ على ترتيب النشر والفاصل الزمني.


## 20 October 2026 — H01 additional historical images / صورتان تاريخيتان إضافيتان

User authorized two additional images within the published Khartoum in 1850 article, both languages. Selected the Nile route map (Vol. I) and author-on-camel vignette (Vol. II) from Melly's second edition (1852), public-domain scans via Project Gutenberg. Visually checked; no AI, cropping or alteration. Complete EN/AR captions, alt text and source links; existing cover and actual article date preserved. This is an illustration update, not a new article release or a reset of the publication interval. Deployment verification recorded separately in docs/H01-extra-images-2026-10-20.md.

أذن المستخدم بإضافة صورتين داخل المقال المنشور باللغتين: خريطة مسار النيل ورسم المؤلف على جمل من الطبعة الثانية لكتاب ميلي (1852). الصورتان من الملك العام، مع شروح ونصوص بديلة وروابط مصادر باللغتين، دون تغيير الغلاف أو تاريخ نشر المقال أو جدول المقالات التالية.


## Approved Library additions — 20 October 2026 / إضافات المكتبة المعتمدة

VERIFIED LIVE, 20 October 2026 at 17:00 CDT: three approved bilingual catalogue records added — academic resilience in Sudanese higher education; Meroitic Kedurma; prehistoric Bayuda. Live count: 545. Content commit 5b0b2c6; Netlify deployment 6ad7e3efcc6538f713953352. No full article, release schedule, stored PDF or automation changes. Publication evidence: docs/library-refresh-2026-10-20.md. / نُشرت الدراسات الثلاث المعتمدة بملخصات عربية وإنجليزية وروابط المصادر، وتحقّقنا من النسختين مباشرة في 20 أكتوبر 2026 الساعة 17:00 بتوقيت شيكاغو. أصبح عدد مواد المكتبة المنشورة 545؛ دون تغيير المقالات أو جداول النشر أو ملفات الدراسات أو الأتمتة.


Batch 5 verified LIVE, 19 October 00:12 CDT: Naqa Hathor chapel restored with corrected EN/AR identification; 35 public bilingual photo pairs, three unique holds remain. Content commit 0ce3634, deployment 6ad5a623fb10db3a5e5ea15f, published 00:10:47 CDT. Both live captions and original image verified independently. Details: docs/photo-restoration-batch-5-2026-10-19.md. / نُشرت صورة مقصورة حتحور وتحقّقنا منها باللغتين؛ المجموع ٣٥ صورة، وبقيت ثلاث صور معلّقة. This supersedes preparation-only wording below.

19 October: final four photo rechecks completed; Naqa Hathor chapel positively identified against excavation-museum photographs and prepared with corrected EN/AR captions. Three specific holds remain (children: context; steamer: location; Acropole: underlying-photo rights). Not yet a publication claim. Evidence: docs/photo-restoration-batch-5-2026-10-19.md. / رُوجعت الصور الأربع؛ جُهّزت صورة مقصورة حتحور في النقعة بعد تصحيح تعريفها باللغتين، وبقيت ثلاث صور تحتاج توثيقاً إضافياً. لم يُثبت النشر بعد.

Batch 4 verified LIVE, 18 October 23:42 CDT: six restored bilingual photo pairs; 34 public pairs total, four unique holds remain. Commit 83624e3, deployment 6ad59f7039a832665f2a132c. Details: docs/photo-restoration-batch-4-2026-10-18.md. / نُشرت الصور الست وتحقّقنا منها باللغتين؛ المجموع ٣٤ صورة، وبقيت أربع صور معلّقة. This supersedes preparation-only wording below.

18 October late follow-up: six further bilingual photos prepared after inspecting all ten user-open source tabs and recovering current museum URLs. Exact shield-and-spear record recovered; no alternative required. Four distinct holds remain. Preparation is not publication; release evidence: docs/photo-restoration-batch-4-2026-10-18.md. Article queue and automations unchanged.

متابعة متأخرة في ١٨ أكتوبر: جُهّزت ست صور إضافية باللغتين بعد فحص التبويبات العشرة واستعادة روابط المتاحف، ومنها الصورة الأصلية للرجل مع الترس والرمح. بقيت أربع صور معلّقة. التجهيز ليس إثباتاً للنشر؛ تُسجّل أدلة النشر في تقرير الدفعة الرابعة، دون تغيير المقالات أو الجداول.

Last updated: 2026-10-18 (new editorial ideas and photo-stream review; older status entries retained pending reconciliation)

## 18 October 2026 — Positive editorial strand / مسار تحريري إيجابي

User direction: broaden Kandaka beyond war and economic development through engaging, evidence-based stories about Sudanese creativity, knowledge, culture and everyday life. Positive does not mean propaganda, invented success or ignoring relevant difficulties. Represent regions and communities beyond Khartoum, including women, youth and minority traditions. Write full Arabic and English editions with equally careful sourcing.

توجيه المستخدم: توسيع موضوعات كنداكة إلى ما وراء الحرب والتنمية الاقتصادية، عبر قصص ممتعة وموثّقة عن الإبداع والمعرفة والثقافة والحياة اليومية في السودان. الإيجابية لا تعني الدعاية أو اختلاق النجاحات أو تجاهل الصعوبات ذات الصلة. تمثيل الأقاليم والمجتمعات خارج الخرطوم، بما فيها النساء والشباب والتقاليد الأقل حضوراً، وإعداد نسختين كاملتين بالعربية والإنجليزية.

All seven entries below: **IDEA / فكرة**. Approved for inclusion in the workplan only; **NOT APPROVED FOR PUBLICATION / غير معتمد للنشر**. Titles are working proposals, not established source claims. No release dates assigned and no existing approved queue displaced. Before drafting, narrow each brief with the user under the existing editorial workflow.

| ID | Working title / عنوان مقترح | Category / التصنيف | Research and thesis / البحث والفكرة | Images / الصور |
|---|---|---|---|---|
| P01 | The Sounds of Sudan: Musicians, Instruments and Living Traditions / أصوات السودان: موسيقيون وآلات وتقاليد حيّة | Culture / الثقافة | Introduce varied regional musical traditions through recordings, musicians' accounts and music scholarship; avoid claiming one sound represents everyone. / تقديم تنوّع الموسيقى الإقليمية عبر التسجيلات وشهادات الموسيقيين والدراسات، دون اختزال الجميع في لون واحد. | Credited musicians and instruments; verify recording/image permissions. / صور موثّقة للموسيقيين والآلات مع التحقق من حقوق الصور والتسجيلات. |
| P02 | At the Sudanese Table: Food, Coffee and Hospitality / على المائدة السودانية: الطعام والقهوة والضيافة | Culture / الثقافة | Regional dishes, coffee gatherings and family recipes; compare oral accounts with food-history sources and distinguish variations from universal customs. / الأطباق الإقليمية وجلسات القهوة ووصفات الأسر، مع مقارنة الروايات بمصادر تاريخ الطعام وبيان اختلاف العادات. | Real dishes and gatherings with permission; no generic regional stock. / أطعمة وجلسات حقيقية بإذن أصحابها، لا صور نمطية عامة. |
| P03 | Inside the Studio: Sudanese Artists and Their Worlds / داخل المرسم: فنانون سودانيون وعوالمهم | Culture / الثقافة | Artist-led profiles using interviews, artist statements and museum/gallery records; explain particular works without inventing intentions. / ملفات تنطلق من أصوات الفنانين ومقابلاتهم وسجلات أعمالهم، دون اختلاق مقاصدهم. | Actual artworks with title, artist, source and verified reuse terms; source-only if necessary. / أعمال حقيقية بعناوينها وأسماء أصحابها ومصادرها وحقوقها، أو روابط فقط عند الحاجة. |
| P04 | Sudan in Stories: Novels, Poetry and Tales for New Readers / السودان في الحكايات: روايات وشعر وقصص لقرّاء جدد | Culture / الثقافة | Accessible introductions to literature, oral storytelling and children's books, with original editions, publishers and literary scholarship; include languages beyond Arabic where sources allow. / مداخل ميسّرة للأدب والحكايات الشفوية وكتب الأطفال، بالرجوع إلى الطبعات والناشرين والدراسات، مع حضور اللغات الأخرى حيث تتوافر المصادر. | Verified book covers or permitted author portraits; respect quotation limits. / أغلفة موثّقة أو صور كتّاب مأذون بها، مع مراعاة حقوق الاقتباس. |
| P05 | Made by Hand: Sudanese Craft and Design / صُنع باليد: الحرف والتصميم في السودان | Culture / الثقافة | Pottery, weaving, jewellery and clothing through makers' voices and collection records; distinguish living practice from historical objects and avoid unsupported continuity claims. / الفخار والنسيج والحُلي والملابس بأصوات صانعيها وسجلات المجموعات، مع التمييز بين الممارسة الحيّة والقطع التاريخية. | Makers, tools and objects, accurately located and credited. / صانعون وأدوات وقطع مع تحديد المكان والنسبة بدقة. |
| P06 | Sudan's Natural Worlds: River, Desert and Red Sea / عوالم السودان الطبيعية: النهر والصحراء والبحر الأحمر | Ideas / أفكار; nature tag / وسم الطبيعة | Explain landscapes and wildlife using Sudan-specific ecological studies, museum records and conservation institutions. Not a travel advisory; no claim of safe current access. / شرح الطبيعة والأحياء بمصادر بيئية ومؤسسية متخصصة بالسودان؛ ليس دليلاً للسفر ولا ضماناً للأمان الراهن. | Verified species/location/date; distinguish historic photographs from current conditions. / التحقق من النوع والمكان والتاريخ، وعدم عرض الصور القديمة بوصفها الوضع الراهن. |
| P07 | Everyday Ingenuity: Sudanese Teachers, Makers and Sporting Communities / ابتكار الحياة اليومية: معلّمون وصنّاع ومجتمعات رياضية سودانية | Culture / الثقافة; Ideas / أفكار as appropriate / بحسب الموضوع | Document particular people and achievements with consent and independent corroboration; focus on skill, learning and enjoyment, not forced economic framing or invented inspirational anecdotes. / توثيق أشخاص وإنجازات محددة بموافقة أصحابها وتأييد مستقل، والتركيز على المهارة والتعلّم والمتعة دون قصص ملهمة مختلقة أو إطار اقتصادي مفروض. | Consented, contextual photographs; extra care with children and vulnerable people. / صور مأذون بها وفي سياقها، مع عناية إضافية بالأطفال والأشخاص الأكثر عرضة للضرر. |

### Photo updates / تحديثات الصور

Batch 3 publication verified 18 October 23:18 CDT: seven further bilingual photographs live, bringing the public stream to 28 pairs. Ten distinct sources remain unresolved; one duplicate variant and one book excluded. Commit 504857a; deployment 6ad5998582c79fb0cb98b3f4. Details: docs/photo-restoration-batch-3-2026-10-18.md. / تم التحقق من نشر سبع صور إضافية باللغتين، ليبلغ المجموع ٢٨ صورة؛ بقيت عشرة مصادر غير محسومة، واستُبعدت نسخة مكرّرة وكتاب.

18 October follow-up rechecked the 19 unresolved sources: seven additional photo pairs prepared; one enhanced duplicate variant and one book excluded; ten sources remain held. Specific evidence, source-label conflict, rights corrections and live release evidence are in docs/photo-restoration-batch-3-2026-10-18.md. No article or schedule changes.

متابعة ١٨ أكتوبر: أُعيد فحص المصادر الـ١٩ غير المحسومة؛ أُعدّت سبع صور إضافية باللغتين، واستُبعدت نسخة محسّنة مكرّرة وكتاب، وبقيت عشرة مصادر معلّقة. يبيّن تقرير الدفعة الثالثة الأدلة والتعارض في وصف إحدى الصور وتصحيحات الحقوق وأدلة النشر. لم تتغيّر المقالات أو الجداول.

18 October immediate audit supersedes the earlier 73-entry waiting status: all 73 records dispositioned now; 17 further photographs prepared in both languages, 26 exact duplicate records, 11 non-photo records, 19 distinct unresolved sources. No deletion, article-release or schedule changes. See docs/photo-restoration-batch-2-2026-10-18.md for per-record reasons and separate publication evidence. Preparation alone is not live publication.

مراجعة فورية في ١٨ أكتوبر تحلّ محل حالة انتظار السجلات الـ٧٣: رُوجعت جميعها، وأُعدّت ١٧ صورة إضافية باللغتين؛ وعُزل ٢٦ تكراراً و١١ مادة غير فوتوغرافية، وبقي ١٩ مصدراً مميزاً غير محسوم. لا حذف للملفات ولا تغيير لمواعيد المقالات. يبيّن تقرير الدفعة الثانية أسباب كل قرار وأدلة النشر بصورة مستقلة؛ فالتجهيز وحده ليس نشراً فعلياً.

18 October follow-up: user authorized continued review and restoration of accurate held photographs with Arabic/English captions. Batch 1 prepares Jebel Barkal (1984) and Kerma (2005), retaining existing URLs and named photographers. All 75 source references resolve to 49 distinct records; repetitions are not new photos. Remaining 73 entries stay held. Release evidence: docs/photo-restoration-batch-1-2026-10-18.md; preparation is not proof of live publication.

متابعة ١٨ أكتوبر: فوّض المستخدم مواصلة المراجعة وإعادة الصور الصحيحة بتعليقات عربية وإنجليزية. تُجهّز الدفعة الأولى صورتَي جبل البركل (١٩٨٤) وكرمة (٢٠٠٥)، مع حفظ الروابط وأسماء المصوّرين. تشير السجلات الـ٧٥ إلى ٤٩ مصدراً مميزاً؛ والتكرار لا يعني صوراً جديدة. تبقى ٧٣ مادة قيد المراجعة. تُسجَّل أدلة النشر الفعلي في تقرير الدفعة؛ وتجهيز الملفات ليس إثباتاً لنشرها.

18 October user authorization: finish the photo audit and resume updates. Review source identity, actual image, Republic-of-Sudan relevance, date, captions, creator, reuse rights, working image/source links and duplicates; bilingual public metadata required. Discovery results are not publication approval. Preserve rejected/quarantined items recoverably; do not republish them merely to refill the stream. Record the implementation and remaining review limitations separately.

تفويض المستخدم في 18 أكتوبر: إكمال مراجعة الصور واستئناف التحديثات. تشمل المراجعة المصدر والصورة الفعلية وصلتها بجمهورية السودان وتاريخها وتعليقها وصاحبها وحقوق استخدامها وسلامة الروابط والتكرار، مع بيانات عامة بالعربية والإنجليزية. نتائج البحث ليست موافقة على النشر، ولا تُعاد المواد المعزولة لمجرد ملء الصفحة. تُحفظ المواد بصورة قابلة للاسترجاع وتُسجَّل حدود المراجعة بوضوح.

This file is the persistent master workplan for Kandaka. It should be updated whenever a new article idea, research source, website change, image requirement, library summary, publication decision, or editorial priority is established.

Nothing in this file should be treated as approved for publication unless its status explicitly says APPROVED.

---

## 1. Editorial Workflow

Status options:

- IDEA
- RESEARCH
- DRAFTING
- DRAFT READY
- USER REVIEW
- APPROVED
- SCHEDULED
- PUBLISHED
- UPDATE NEEDED
- BLOCKED

Editorial rule:

1. Before drafting a new substantive article, ask the user 4–8 focused questions unless the thesis and priorities are already clearly established.
2. Do not publish any article until the user individually reviews and approves it.
3. If new papers, official reports, datasets, or primary sources materially change an article, update the draft before publication.
4. Prefer Sudan-specific evidence where available.
5. Clearly separate source-supported findings from inference or editorial argument.
6. Avoid turning Kandaka into economics-only content. Rotate Development, History, Culture, Ideas, current humanitarian/policy topics, and Library analysis.

---

# 2. Approved Main Site Categories

Target editorial structure:

- News
- Library
- Development
- Ideas
- History
- Culture
- About
- Search

Arabic equivalents:

- الأخبار
- المكتبة
- التنمية
- أفكار
- التاريخ
- الثقافة
- حول
- بحث

Status:
APPROVED BUT NOT YET FULLY IMPLEMENTED

Pending site work:

- Add History to English and Arabic navigation.
- Add Culture to English and Arabic navigation.
- Create `content/history/`
- Create `content/culture/`
- Create EN/AR section index files.
- Move/reclassify relevant existing content.
- Keep detailed topics as tags rather than creating excessive categories.

---

# 3. Website Changes Waiting for GitHub/Work Write Access

Status:
BLOCKED BY WRITE ACCESS / WORK CREDIT LIMITS

Pending changes:

- Add History and Culture categories.
- Move Funj Sultanate article from Ideas to History.
- Change Funj article title to:
  `The Funj Sultanate: Three Centuries of Power on the Blue Nile`
- Preserve old URLs or redirects if needed.
- Add social sharing buttons where missing.
- Improve homepage rotating/featured banner.
- Rotate featured content across Ideas, Development, History, and Culture.
- Fix Flickr/Wikipedia/image feeds so South Sudan images do not appear in Sudan feeds.
- Add stricter exclusions for:
  - South Sudan
  - Juba
  - South Sudanese categories
  - related metadata
- Verify Pinterest integration and feed structure.
- Verify category pages display correctly in EN and AR.

---

# 4. Core Editorial Principles

Kandaka should be:

- empirically grounded
- historically literate
- development-focused
- skeptical of orthodox prescriptions when historical evidence contradicts them
- equally skeptical of naive statism
- strongly focused on implementation
- focused on local ownership and capability-building
- focused on value addition rather than raw commodity export
- focused on accountability
- willing to reject attractive ideas if opportunity cost is too high
- willing to compare Sudan with successful countries without copying them blindly

Standing test for development proposals:

- What does it cost?
- How long does it take?
- What foreign exchange does it require?
- What foreign exchange can it save or earn?
- How many jobs does it create?
- What is the effect on women and youth?
- What is the effect on marginalized regions and communities?
- Can it be decentralized?
- Can Sudan maintain it locally?
- What capabilities does it build?
- What is the opportunity cost?
- What happens if maintenance is imperfect?
- What measurable targets should be published?
- Who is accountable if it fails?

---

# 5. Development Article Queue

## Article 1
### Sudan's Next Five-Year Plan: Development Without Waiting for Rescue

Status:
PUBLISHED — 2026-09-03, ENGLISH AND ARABIC; LATER REVIEW WELCOME

Core thesis:
Sudan should rank development interventions primarily by foreign-exchange savings, productive capacity, employment, and realistic feasibility rather than prestige.

Key themes:

- import substitution
- follow the import bill
- productive imports vs consumption imports
- decentralized State Production Compacts
- employment targets
- women
- youth
- elderly participation
- local manufacturing
- food production and processing
- livestock
- gum arabic
- cotton/textiles
- building materials
- medicines
- electricity
- rail and roads
- gold/resource governance
- solar
- Brazil energy lessons
- Pakistan solar expansion
- Asian, African, Middle Eastern comparison cases
- accountability
- state-level scorecards

Important user direction:

- rank by dollar import burden
- decentralized structure
- strong employment target
- women/youth participation
- include elderly where practical
- assume limited outside rescue
- ambitious but realistic
- gold/resource revenues must be transparent

---

## Article 2
### Sudan Planned Before: What Went Right, What Went Wrong, and What We Must Learn

Status:
DRAFT READY / USER REVIEW

Core thesis:
Sudan's recurring problem was not lack of plans but failure of continuity, execution, maintenance, accountability, peaceful political transition, fiscal discipline, and institutional protection.

Key themes:

- colonial infrastructure and inequality
- post-independence planning
- Ten-Year Plan
- Abboud period
- Addis Ababa Agreement
- development boom and debt
- railways
- Sudan Airways
- education
- brain drain
- democratic governments
- Mahdi
- Bashir/Turabi/Islamist period
- higher education expansion
- national service
- military/security-linked economic entities
- oil revenues
- corruption
- 2019 transition
- debt relief
- 2021 coup
- war
- accountability
- build / maintain / retain framework

Important user direction:

- include debt
- zero accountability
- war in the South as moral and financial drain
- lack of peaceful transitions
- Sudan Railways
- Sudan Airways
- education limitations
- brain drain
- evaluate Islamists fairly: education/national service achievements but major institutional and corruption problems

---

## Article 3
### From Ancient Nubia to the Nuba Mountains: Wrestling, Sport and Sudanese Identity

Status:
DRAFT READY / USER REVIEW

Category:
Culture

Tags:
History, Sport, Nuba, Wrestling, Nubia, National Identity

Core thesis:
Sudan has deep historical evidence of wrestling and a living Nuba wrestling tradition, but should not overclaim uninterrupted continuity. Sudan should preserve indigenous sport while building modern competitive pathways.

Key themes:

- ancient Nubian wrestling evidence
- Nuba wrestling
- Nuba Mountains
- ancient Sudanese sport
- schools
- national identity
- Olympic pathway
- Dagestan comparison
- Chechnya/Caucasus comparison
- girls' participation
- local coaching
- marginalization of Nuba communities
- traditional sport as cultural heritage
- sports industry
- sports medicine
- national sporting specialization

Important user direction:

- connect ancient history carefully
- support sport through schools
- support wrestling and sport generally
- national identity
- compare Dagestan and Chechnya
- do not erase Nuba ownership of the tradition

---

## Article 4
### From Herds to Industry: How Sudan Could Become a World Livestock Power

Status:
DRAFT READY / USER REVIEW

Category:
Development

Core thesis:
Sudan should stop thinking only in terms of live-animal exports and build locally owned value chains around livestock and fisheries.

Key sectors:

- cattle
- sheep
- goats
- camels
- live exports
- meat
- dairy
- leather
- wool
- veterinary medicine
- feed
- cold chain
- breeding
- genetics
- traceability
- slaughterhouses
- processing
- logistics
- fisheries
- aquaculture
- Red Sea
- Nile/inland fisheries

Ownership principles:

- pastoralists as owners, not only suppliers
- cooperatives
- profit sharing
- local processing
- regional hubs
- women ownership
- youth employment
- marginalized states
- marginalized ethnic and religious communities

Important user direction:

- keep live exports if profitable
- increase participation and profit sharing
- prioritize underdeveloped states
- include women and minorities
- include associated industries
- include fisheries
- include technology and veterinary systems

---

## Article 5
### How Should Sudan Rebuild Trust in the Pound?
#### Gold, Dollarization and the Search for Monetary Stability

Status:
DRAFTING / NEEDS CLEAN CONSOLIDATED VERSION

Category:
Development

Cover concept:
Sudan gold / Sudanese monetary imagery.
User selected the first gold-related image previously shown.
Verify rights before publication.

Core question:
How can Sudan rebuild trust in its currency after inflation, depreciation, dollarization, and repeated monetary instability?

Options to compare:

- classical gold standard
- gold-backed pound
- reserve-backed pound
- currency board
- dollarization
- euroization
- RMB use
- Gulf currencies
- diversified reserve basket
- currency competition
- inflation targeting
- central bank independence
- temporary hard reserve rule
- redenomination
- Brazil-style transition accounting unit

Country cases:

- Brazil
- Israel
- Bulgaria
- Estonia
- Peru
- Georgia
- Ecuador
- Zimbabwe
- Botswana
- Morocco

Emerging recommendation:
Do not return to a rigid classical gold standard.
Do not permanently dollarize unless national monetary credibility proves impossible.
Investigate a strongly reserve-backed Sudanese pound supported by gold plus diversified reserves, strict limits on routine deficit monetization, independent CBOS, transparent audits, realistic exchange rates, and eventual inflation targeting.

Important user direction:

- main goal: inflation control + public confidence
- gold backing is acceptable without direct citizen convertibility
- compare alternatives fairly
- monetary sovereignty is not automatically valuable if repeatedly abused
- consider geopolitical dependence on any single foreign currency
- use plain language instead of jargon like "geopolitical diversification"
- allow narrow emergency exceptions to anti-deficit-financing rules

---

## Article 6
### Beyond the Car: How Sudan Should Rebuild Its Cities Around Public Transport
#### BRT, Trambuses, Light Rail, Elevated Rail, Climate-Resilient Streets and a Sudanese Transit Industry

Status:
RESEARCH / THESIS ESTABLISHED / FULL DRAFT NEEDED

Category:
Development

Core thesis:
Sudan should not rebuild cities around private-car dependence. Each city should use the locally maintainable, climate-resilient, universally accessible transport technology that moves the most people per dollar.

Transport hierarchy to evaluate:

- walking
- protected cycling/e-bikes
- electric feeder buses
- electric minibuses
- BRT
- trolleybuses/trambuses
- surface light rail
- elevated light metro
- underground metro only where demand justifies cost
- regional rail

Key design principle:
Public transport should not be trapped in the same traffic as private cars.

Street allocation concept:

`Shaded pedestrian zone | protected bicycle/e-bike lane | dedicated mass-transit corridor | limited general traffic`

Possible dedicated corridor technologies:

- BRT
- trambus/trolleybus
- light rail

Major Sudan-specific design constraints:

- extreme heat
- sandstorms
- dust
- seasonal flooding
- unreliable electricity
- maintenance limitations
- elderly users
- disabled users
- parents with children
- people who cannot walk long distances

Accessibility requirements:

- low-floor boarding
- level boarding
- ramps/lifts
- tactile paving
- audible and visual announcements
- wheelchair space
- frequent shaded seating
- safe crossings
- accessible toilets at major stations
- feeder/paratransit
- short station access distances

User principle:
Design around the person who has the hardest journey.

5–10 minute neighborhood model:

Whenever practical, ordinary residents should be within approximately a 5–10 minute safe, shaded, accessible journey of everyday essentials such as:

- primary school
- clinic/basic healthcare
- groceries/market
- local public services
- places of worship
- parks/community spaces
- public transport

Major hospitals, universities, specialized services and large employment centers should be connected by higher-capacity transit.

Important:
Do not copy European 15-minute-city concepts mechanically.
Use climate-adjusted accessibility.

Local manufacturing / accompanying industries:

Phase 1:
- bus bodies
- seats
- windows
- doors
- handrails
- shelters
- steelwork
- concrete
- cables
- electrical cabinets
- signs
- ticketing hardware
- uniforms
- basic maintenance consumables

Phase 2:
- electric bus assembly
- battery packs
- chargers
- HVAC adapted for Sudan
- vehicle electronics
- wheels/axles
- selected rail components

Phase 3:
- traction equipment
- bogies
- control systems
- local vehicle design if scale justifies it

Accompanying industries:

- steel
- aluminum
- glass
- rubber/tires
- electrical equipment
- batteries
- solar charging
- air conditioning
- software
- payment systems
- signaling
- telecommunications
- civil engineering
- maintenance workshops

Relevant international cases:

- Egypt electric BRT/bus manufacturing
- Turkey / Bozankaya
- Morocco rail localization
- Addis Ababa light rail as warning case
- Dubai elevated metro
- Bangkok elevated rail
- Cairo elevated/metro systems

Sudanese research to cite:

- 2008 Sudan University traffic/transport thesis
- Sudan University work recommending segregated high-capacity corridors/trams
- Sudanese BRT research
- University of Khartoum transport work
- 2025 transit-oriented-development study in Khartoum
- Khartoum Urban Development Plan 2040
- Sudanese urban-planning work on streets for people rather than cars

Important user direction:

- cite all Sudanese academic papers
- 5–10 minutes, not 15 minutes, for essentials
- climate adaptation
- elderly and disabled access
- local production and management
- dedicated lanes
- rethink major arterials
- rethink urban planning as well as transport
- avoid car dependence

Image requirement:
Create an original cover image showing a Sudanese climate-adapted urban boulevard with:

- deep shade
- accessible sidewalks
- protected bike/e-bike path
- dedicated electric mass transit
- climate-adapted architecture
- flood-conscious design
- elderly/disabled users included naturally
- Sudanese visual context, not generic Europe

---

## Article 7
### Should Sudan Restore Its Independence Flag?

Status:
IDEA / THESIS ESTABLISHED

Category:
Ideas

Core thesis:
The blue-yellow-green 1956 independence flag deserves serious consideration as a post-war national symbol because it is historically Sudanese, visually distinctive, and predates the current Pan-Arab-style flag.

Preferred direction:
Restore 1956 design essentially unchanged.

Reasons:

- original independence flag
- visually distinctive
- less easily confused with other Arab flags
- not associated with a later military regime
- inexpensive symbolic reset
- historically grounded
- avoids creating an entirely new flag

Counterarguments:

- current flag has represented Sudan for more than half a century
- generations identify with it
- flag change is symbolic, not developmental
- should not substitute for institutional reform

Important user position:
User strongly favors restoring the independence flag.

---

## Article 8
### Does Sudan Need a New Name?

Status:
IDEA / RESEARCH NEEDED

Category:
Ideas

Important constraint:
Do NOT default to "Kush."

Core question:
After South Sudan's independence, is "Sudan" still sufficiently distinctive and inclusive, or should a future constitutional process consider a new name?

Criteria for any candidate:

- inclusive
- not tied exclusively to one ethnicity
- not tied exclusively to one religion
- not tied exclusively to one region
- works in Arabic and English
- historically/geographically defensible
- distinguishable from South Sudan
- practical internationally
- acceptable across Darfur, Kordofan, East, North, Blue Nile, Nile Valley and other regions

Priority:
LOW-TO-MEDIUM compared with development and institutional reform.

Important rule:
A new name should not be treated as development policy.

---

## Article 9
### How Can You Actually Help Sudan? Following Aid From Donation to Delivery

Status:
IDEA / RESEARCH NEEDED

Category:
Ideas / humanitarian/current affairs

Core question:
Which organizations actually deliver trustworthy assistance to Sudan, and how can donors evaluate them?

Evaluate:

- financial transparency
- percentage reaching programs
- actual operations inside Sudan
- geographic reach
- local partnerships
- independent reporting
- ability to deliver funds safely
- grassroots/local organizations vs major international NGOs
- Emergency Response Rooms
- donor accountability

Sectors:

- food
- medical care
- shelter
- displaced people
- children/orphans
- women
- survivors of sexual violence
- education
- water/sanitation
- direct/community support

Important:
Must be refreshed with current information before publication.

---

## Article 10
### Women, Children and Security: Does Sudan Need a Specialized Protection Police Service?

Status:
IDEA / RESEARCH NEEDED

Category:
Ideas / institutions

Core thesis:
Given the rise in rape, child abuse and conflict-related sexual violence, Sudan should investigate specialized women-and-child protection units rather than simply "adding more policewomen."

Topics:

- female police officers
- specialized investigators
- confidential reporting
- child protection
- sexual violence units
- forensic capacity
- medical services
- shelters
- social workers
- trained prosecutors
- survivor protection
- trauma-informed interviewing
- community trust
- women in leadership

Important user direction:
Policewomen are especially important because of sexual violence and child abuse.

---

## Article 11
### What Megaprojects Could Actually Transform Sudan?

Status:
IDEA / RESEARCH NEEDED

Category:
Development

Core thesis:
Megaprojects should be judged by development return and opportunity cost, not prestige.

Projects to evaluate:

- dams
- irrigation
- national grid
- solar corridors
- ports
- rail electrification
- national rail expansion
- desalination
- water storage
- industrial cities
- major transport
- nuclear power
- uranium development
- possibly afforestation / climate adaptation

Mandatory scorecard:

- cost
- build time
- foreign-exchange requirement
- employment
- women/youth participation
- local capability-building
- imports reduced
- exports increased
- number of beneficiaries
- maintenance burden
- environmental cost
- social cost
- security requirements
- economic return
- opportunity cost

Key principle:
A project can be technically feasible and still be the wrong investment if scarce money, expertise and government attention generate greater returns elsewhere.

Nuclear / uranium rule:
Separate the questions:

1. Does Sudan possess commercially viable uranium resources?
2. Should Sudan develop/export uranium?
3. Should Sudan build nuclear power?

Do not assume one implies the other.

---

# 6. Uranium Research Track

Primary source currently available:

`Uranium in Sudan`
Republic of the Sudan
Ministry of Minerals
Geological Research Authority of the Sudan
Authors:
- Musb Osman Ebrahim
- Hesham Aldeen Alkhar

Important findings from the source:

- identifies uranium occurrences in multiple Sudanese locations
- includes:
  - Red Sea hot brines
  - Ariab
  - Abu Samar
  - Tagoteb
  - Kutum
  - northeastern Nuba Mountains
  - Hofrat en Nahas
- includes Eastern Nuba Mountains phosphate data
- underlying 2010 study:
  - Kurun phosphate average uranium: 56.6 mg/kg
  - Uro phosphate average uranium: 310 mg/kg
- Uro considered a possible secondary uranium source
- Uro considered more suitable for uranium recovery than Kurun
- document does NOT establish:
  - proven commercial reserves
  - total recoverable tonnes
  - mine feasibility
  - extraction cost
  - commercial project economics
- presentation itself indicates need for proper UNFC resource classification

Research questions:

- Are there later GRAS studies?
- Any IAEA references?
- Any reserve/resource estimates?
- Any drilling campaigns?
- Any feasibility studies?
- Any company concessions?
- Any environmental baseline work?
- Any phosphate byproduct uranium recovery studies?
- Compare with Namibia, Niger and other African uranium producers.
- Compare uranium opportunity cost with:
  - solar
  - grid
  - rail
  - livestock
  - irrigation
  - gold formalization
  - industrial development

Important equity principle:
If economically valuable uranium is proven in marginalized regions such as the Nuba Mountains, local communities should participate in revenue, ownership, environmental oversight and development benefits.

---

# 7. Library Summary Queue

Methodology for each paper/report:

1. What the work argues
2. Methodology/data
3. Strongest findings
4. Recommendations
5. What it gets right
6. Weaknesses/assumptions
7. What happened afterward
8. What remains valid today
9. What Sudan should do now
10. Connections to other Kandaka Library works

Current priority queue:

## Library Summary 1
### Uranium in Sudan

Status:
SOURCE AVAILABLE / SUMMARY TO BE WRITTEN

Source:
Sudan Ministry of Minerals / Geological Research Authority

Use actual document, not title-based inference.

---

## Library Summary 2
### Sudan's Infrastructure: A Continental Perspective

Authors:
Rupa Ranganathan
Cecilia Briceño-Garmendia

Status:
SOURCE IN KANDAKA CATALOG / FULL ANALYTICAL SUMMARY NEEDED

Research themes:

- transport
- electricity
- water
- infrastructure spending
- infrastructure inefficiency
- growth impact
- maintenance
- regional comparison
- what deteriorated afterward
- implications after current war

---

## Library Summary 3
### Sudanese Universities as Sites of Social Transformation

Author:
Linda S. Bishai

Status:
SOURCE IN KANDAKA CATALOG / FULL ANALYTICAL SUMMARY NEEDED

Themes:

- higher education expansion
- universities and political life
- social transformation
- quality
- staff/resources
- Arabization
- regional inclusion
- brain drain
- research
- skills
- links to industry
- women
- marginalized communities

---

# 8. Government and Official Reports Acquisition Stream

Goal:
Systematically expand the Kandaka Library with high-value Sudanese primary sources.

Do not download everything merely because it is official.

Priority materials:

- original data
- development plans
- feasibility studies
- surveys
- sector strategies
- audits
- evaluations
- historical plans
- annual reports
- statistical publications
- implementation reviews
- resource assessments
- transport studies
- energy studies
- industrial studies

Sudanese institutions to monitor:

- Ministry of Finance / Economic Planning
- Ministry of Agriculture
- Ministry of Industry / Trade
- Ministry of Energy
- Ministry of Minerals
- Geological Research Authority of Sudan (GRAS)
- Ministry of Transport
- Ministry of Irrigation / Water
- Ministry of Health
- Ministry of Education
- Ministry of Higher Education
- Central Bureau of Statistics
- Central Bank of Sudan
- Agricultural Research Corporation
- Sudan Railways
- state governments
- public universities
- public research institutes
- professional associations
- national councils / planning bodies

Known or promising report streams:

- Sudan National Agriculture Investment Plan
- Ministry of Finance sustainable development reports
- Ministry of Minerals strategic plans
- CBOS annual reports
- energy assessments
- industrial surveys
- fertilizer studies
- state development plans
- public infrastructure studies

---

# 9. Wider Research Source Streams

Also monitor:

- University of Khartoum repositories
- Sudan University of Science and Technology
- University of Gezira
- Omdurman Islamic University
- Sudan Academy of Sciences
- other Sudanese university repositories
- World Bank Documents & Reports
- IMF archives
- African Development Bank
- UN Economic Commission for Africa
- FAO
- ILO
- UNIDO
- UN-Habitat
- UNEP
- UNESCO
- IAEA
- Arab Fund for Economic and Social Development
- Islamic Development Bank
- OPEC Fund
- African Union
- Nile Basin Initiative
- British colonial archives
- historical Sudan government reports
- railway archives
- agricultural experiment-station reports
- older feasibility studies
- ex-post project evaluations

Research priority:
Find both the original plan AND later evaluation where possible.

Example:
A 1970s industrial feasibility study becomes much more valuable if paired with a later report showing whether the project succeeded, failed, stalled, or was abandoned.

---

# 10. Research Update Policy

Standing rule:
If new information appears that materially changes an article, update the article before publication.

**After publication:** Track material new evidence for all published articles through the active Kandaka research brief. Confirm source, date and scope, identify the specific claim affected, and prepare matching Arabic/English changes or a dated addendum. Record the source and approval in the workplan, preserve original publication dates, add a localized update note when the revision goes live, and verify both pages. B07 watch topics include education access and finance, language and programme availability, apprenticeships, and evidence of local industrial capacity. Individual article approval and the normal research-watch publication controls apply.

A Kandaka Research Watch has been created to check periodically for:

- new academic papers
- official data
- government reports
- policy documents
- primary sources
- major evidence contradicting or strengthening drafts

Priority topics:

- Five-Year Plan
- monetary reform
- livestock
- wrestling/sport
- transport
- urban planning
- aid
- public safety
- megaprojects
- minerals
- uranium
- nuclear
- history
- culture
- energy

---

# 11. Image Policy

Prefer:

- authentic Sudan-related imagery
- original Kandaka graphics
- public domain
- Creative Commons where appropriate
- properly attributed historical images
- original generated conceptual illustrations for future-policy articles

Avoid:

- generic Western stock imagery
- irrelevant South Sudan imagery
- visually misleading images
- images without verified rights
- excessive text inside article cover images

Pinterest:
Create separate vertical graphics where appropriate rather than forcing text-heavy graphics into article covers.

---

# 12. Publication Cadence

Preferred cadence:
Approximately one substantive article every 3 days.

Do NOT publish if user review is incomplete.

Draft target sequence originally discussed:

1. Five-Year Plan
2. Sudan Planned Before
3. Wrestling
4. Livestock

Future sequencing should rotate subject areas so Kandaka does not become economics-only.

Possible rotation:

Development → History/Culture → Ideas → Development → Humanitarian/Institutional → Library analysis

---

# 13. Approval Rule

Nothing is automatically approved.

Each substantive article must receive individual user approval.

Approval of one article does not imply approval of another.

Before publishing:

- final fact-check
- source verification
- image rights verification
- final English text
- Arabic translation/version
- category
- tags
- metadata
- publication date
- homepage treatment
- Pinterest/social treatment where appropriate

---

# 14. Standing User Preferences for Kandaka

- Be willing to challenge weak or low-priority ideas.
- Do not agree simply to be agreeable.
- Rank opportunities by impact and opportunity cost.
- Prefer practical, decentralized development.
- Strong employment focus.
- Strong women/youth participation.
- Include elderly people where relevant.
- Include disabled people explicitly in infrastructure and urban planning.
- Include marginalized regions and communities.
- Avoid Khartoum-only planning.
- Prefer locally maintainable systems.
- Build accompanying industries and skills.
- Use Sudanese academic and official sources wherever available.
- Cite the underlying papers.
- Update articles when better evidence appears.
- Avoid overstating uncertain historical or geological claims.
- Separate symbolic reforms from development priorities.
- Do not publish without review.

---

# 15. Next Concrete Work

Immediate research/drafting queue:

1. Write full analytical summary of `Uranium in Sudan`.
2. Write full analytical summary of `Sudan's Infrastructure: A Continental Perspective`.
3. Write full analytical summary of `Sudanese Universities as Sites of Social Transformation`.
4. Produce clean consolidated monetary article draft.
5. Draft full urban transport/urban planning article.
6. Continue official Sudan ministry/report acquisition audit.
7. Identify additional high-value Kandaka Library papers lacking analytical summaries.
8. Once GitHub write access is restored:
   - add History
   - add Culture
   - move Funj article
   - update title
   - fix image filtering
   - batch other approved site changes
9. Do not publish any unapproved article.

---

# 16. Workplan Maintenance Rule

Whenever a new Kandaka idea is discussed:

- add it here
- give it a status
- assign category
- capture the user's thesis/preferences
- list research needed
- record source requirements
- record image requirement
- record approval status

This file should function as the single persistent record of Kandaka editorial and research work.


# 17. Kandaka Research Source Registry / سجل مصادر البحث في كنداكة

**Synchronized: 25 October 2026. Status: research infrastructure and planning only; no article publication, translation, scheduling or approval changes.**

Recovered from the conversation **Update Kandaka Source Registry** (conversation ID `6a8dae62-7ad8-83ea-afbd-d464d8bfe5e2`), then reconciled with the existing government/acquisition and wider-source streams in sections 8–10. The registry preserves the named institutions and the umbrella discovery streams in that conversation. The separately labelled NGO/think-tank candidate group supplies starting points where the earlier discussion named a source type rather than particular organizations; it is not an endorsement or a claim that these names appeared in the original list. Earlier source lists remain intact.

**Priority:** P1 = Sudanese primary research/data and standing UN sources; consult first when relevant. P2 = complementary comparative, historical or specialist sources. Priority is not a credibility score, publication approval or a new monitoring schedule. Sudan-focused need and evidence quality take precedence over prestige.

**Fields:** stable ID; institution/discovery stream; type; country/region; topics and why Kandaka checks it; institutional website/locator; publication/repository locator; priority; last link check; notes. A blank endpoint is deliberately recorded as pending rather than filled with a guessed domain. Ministry portfolios and institutional hosting can change. For Sudanese ministries without an endpoint, start with the [government portal and affiliates directory](https://sudan.gov.sd/affiliates/); for universities, follow their official library/research links and confirm the current repository before citing it.

**Verification boundary:** link checks on 25 October 2026 tested HTTPS responses and sampled page titles with certificate validation enabled. An HTTP 200 response establishes a reachable locator only; it does not verify a publication, current institutional mandate, statistical claim, scientific finding, source neutrality, repository completeness or reuse permission. A 403, timeout, DNS failure, certificate problem or challenge page remains unresolved in this environment, not proof that the institution has disappeared. Keep the source and repair the access path; do not bypass certificate validation. Exact results, final URLs, sampled titles and primary locator evidence are in [the link audit](docs/research-source-registry-link-audit-2026-10-25.json).

## 17.1 Registry inventory

### Sudanese government and official data

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-001 | Sudan Government Portal | Government / official data | Sudan | Locate ministries, official plans and original government records | [Institutional locator](https://sudan.gov.sd/) | [Publications / repository](https://sudan.gov.sd/affiliates/) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-002 | Ministry of Finance and Economic Planning | Government / official data | Sudan | Budgets, debt, public investment, development plans and fiscal implementation | [Institutional locator](https://mof.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-003 | Ministry of Agriculture / Agriculture and Forestry | Government / official data | Sudan | Agricultural strategies, crop statistics, extension and technology adoption | [Institutional locator](https://www.moaf.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-004 | Ministry of Livestock and Fisheries | Government / official data | Sudan | Livestock, veterinary services, fisheries, export certification and value chains | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-005 | Ministry of Industry / Trade | Government / official data | Sudan | Industrial surveys, manufacturing policy, value chains and trade performance | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-006 | Ministry of Energy / Petroleum | Government / official data | Sudan | Energy balances, electrification, generation costs, petroleum and renewable-energy plans | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-007 | Ministry of Minerals | Government / official data | Sudan | Mineral strategies, concessions and original resource assessments | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-008 | Ministry of Transport / Infrastructure | Government / official data | Sudan | Rail, roads, ports, logistics, transport studies and implementation records | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-009 | Ministry of Irrigation / Water | Government / official data | Sudan | Water accounts, irrigation efficiency, groundwater, dams and maintenance | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-010 | Ministry of Health | Government / official data | Sudan | Health systems, prevention, facilities, workforce and public-health data | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-011 | Ministry of Education | Government / official data | Sudan | School access, learning, teachers, textbooks and technical education | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-012 | Ministry of Higher Education and Scientific Research | Government / official data | Sudan | University capacity, research funding, skills and institutional strategies | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-013 | Ministry of Digital Transformation and Telecommunications | Government / official data | Sudan | Digital public infrastructure, low-bandwidth services, affordability and innovation policy | [Institutional locator](https://mtdt.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-014 | Taxation Chamber | Government / official data | Sudan | Revenue structure, compliance, business taxation and fiscal capacity | [Institutional locator](https://tax.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-015 | Zakat Chamber | Government / official data | Sudan | Social protection, distribution, coverage and audited expenditure | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-016 | Sudan Customs | Government / official data | Sudan | Trade statistics, tariffs, export procedures and customs administration | [Institutional locator](https://web.customs.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-017 | Central Bureau of Statistics | Government / official data | Sudan | Census, household surveys, prices, employment and demographic geography | [Institutional locator](https://cbs.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-018 | Central Bank of Sudan | Government / official data | Sudan | Annual reports, money, banking, foreign exchange and payment systems | [Institutional locator](https://cbos.gov.sd/en) | [Publications / repository](https://cbos.gov.sd/en/content/important-sites) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-019 | State governments and state finance/planning ministries | Government / official data | Sudan | State-level budgets, service delivery, local plans and regional comparisons | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-020 | National councils and planning bodies | Government / official data | Sudan | Original national visions, sector coordination and implementation evaluations | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### Sudanese science and applied research

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-021 | Geological Research Authority of Sudan (GRAS) | Research institution | Sudan | Original geological evidence; distinguish occurrences from resources, reserves and feasible mines | [Institutional locator](https://gras.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-022 | Agricultural Research Corporation (ARC) | Research institution | Sudan | Sudan-developed low-cost crop, soil, pest-control, irrigation and agricultural-economic research | [Institutional locator](https://arc.gov.sd/) | [Publications / repository](https://arc.gov.sd/overview/) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-023 | ARC Central Library | Research institution | Sudan | Research reports, historical experiments and practical agricultural technologies | [Institutional locator](https://arc-library.gov.sd/) | [Publications / repository](https://arc-library.gov.sd/about-arc/) | P1 | 2026-10-25: 0/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-024 | Sudan Academy of Sciences | Research institution | Sudan | Scientific scholarship, research networks and Sudanese technical capacity | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-025 | National Centre for Research | Research institution | Sudan | Applied research and locally relevant scientific solutions | [Institutional locator](https://ncr.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-026 | Meteorological research institutions | Research institution | Sudan | Rainfall, heat, flood, drought and climate-adaptation evidence | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-027 | Water research institutions | Research institution | Sudan | Hydrology, water quality, sustainable abstraction and irrigation technology | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-028 | Health research institutions | Research institution | Sudan | Disease surveillance, affordable diagnostics, prevention and health-system research | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-029 | Energy research institutions | Research institution | Sudan | Locally maintainable power, efficient equipment, solar and storage research | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### Sudanese universities and their repositories

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-030 | University of Khartoum | University / theses / repository | Sudan | Theses, journals, historical collections and Sudanese proposals that may not have been implemented | [Institutional locator](https://uofk.edu/) | [Publications / repository](https://khartoumspace.uofk.edu/) | P1 | 2026-10-25: 1/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. Historical KhartoumSpace locator timed out; confirm surviving holdings/access. |
| RSR-031 | Sudan University of Science and Technology | University / theses / repository | Sudan | Applied engineering, transport, industry, agriculture and postgraduate research | [Institutional locator](https://www.sustech.edu/) | [Publications / repository](https://repository.sustech.edu/) | P1 | 2026-10-25: 1/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. Indexed repository policy restricts reprinting; open access is not rehosting permission. |
| RSR-032 | University of Gezira | University / theses / repository | Sudan | Agriculture, irrigation, rural development, health and postgraduate research | [Institutional locator](https://portal.uofg.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-033 | Omdurman Islamic University | University / theses / repository | Sudan | Postgraduate research, social sciences, education and Islamic intellectual traditions | [Institutional locator](https://www.oiu.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-034 | University of Bahri | University / theses / repository | Sudan | Engineering, agriculture, education, health and regional scholarship | [Institutional locator](https://bahri.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-035 | Red Sea University | University / theses / repository | Sudan | Ports, marine resources, coastal environments and eastern Sudan | [Institutional locator](https://www.rsu.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-036 | University of Kassala | University / theses / repository | Sudan | Eastern Sudan, agriculture, health and regional-development research | [Institutional locator](https://kassalauni.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-037 | University of Gedaref | University / theses / repository | Sudan | Rainfed agriculture, rural services, livelihoods and regional-development research | [Institutional locator](https://www.gaduniv.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-038 | University of Kordofan | University / theses / repository | Sudan | Drylands, pastoralism, agriculture, water and western Sudan | [Institutional locator](https://kordofan.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-039 | University of El Fasher | University / theses / repository | Sudan | Darfur, regional livelihoods, health, education and local scholarship | [Institutional locator](https://fashir.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-040 | University of Nyala | University / theses / repository | Sudan | Darfur, regional development, agriculture, veterinary and social research | [Institutional locator](https://www.nyalau.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-041 | University of Dongola | University / theses / repository | Sudan | Northern Sudan, archaeology, agriculture and local water/energy research | [Institutional locator](https://www.uofd.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-042 | Nile Valley University | University / theses / repository | Sudan | Transport, engineering, education and Nile Valley research | [Institutional locator](https://nilevalley.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-043 | University of Sennar | University / theses / repository | Sudan | Blue Nile agriculture, health, local history and regional research | [Institutional locator](https://uofs.edu.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-044 | Other Sudanese universities and institutional repositories | University / theses / repository | Sudan | Discover additional university libraries, master's theses, PhD dissertations and local-language journals | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### Sudanese digital infrastructure and public corporations

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-045 | Baladna government-services platform | Public institution / infrastructure archive | Sudan | Evaluate actual service access, interoperability, offline/USSD options and ordinary-user costs | [Institutional locator](https://www.baldna.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-046 | National Information Center | Public institution / infrastructure archive | Sudan | Government computing, shared infrastructure, data exchange and implementation capacity | [Institutional locator](https://www.nic.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-047 | Telecommunications and postal regulator | Public institution / infrastructure archive | Sudan | Coverage, affordability, service quality, spectrum and regulatory evidence | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-048 | CBOS payment-system material | Public institution / infrastructure archive | Sudan | Payments, inclusion, settlement, low-cost devices and digital-finance implementation | [Institutional locator](https://cbos.gov.sd/en) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-049 | University computing and engineering departments | Public institution / infrastructure archive | Sudan | Local software, open-source systems, equipment design and maintainable engineering | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-050 | Sudan Railways | Public institution / infrastructure archive | Sudan | Railway archives, traffic, asset maintenance, costs and transport investment | [Institutional locator](https://www.sudanrailways.gov.sd/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-051 | Sudan Airways archives | Public institution / infrastructure archive | Sudan | Historical networks, accounts, institutional performance and aviation capability | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-052 | Gezira Scheme | Public institution / infrastructure archive | Sudan | Original plans, irrigation, agricultural administration, maintenance and later evaluations | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-053 | Electricity authorities | Public institution / infrastructure archive | Sudan | Generation, transmission, reliability, demand and operational costs | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-054 | Port authorities | Public institution / infrastructure archive | Sudan | Port throughput, logistics, investment, maintenance and public-corporation performance | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-055 | Irrigation authorities | Public institution / infrastructure archive | Sudan | Operating records, water allocation, drainage and infrastructure maintenance | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-056 | Industrial corporations, agricultural boards and old development corporations | Public institution / infrastructure archive | Sudan | Feasibility studies, annual reports, implementation outcomes and abandoned projects | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### Sudanese non-government and community evidence

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-057 | Professional associations: engineers, doctors, lawyers and agricultural organizations | Civil society / professional / scholarly discovery stream | Sudan | Practice-based evidence, skills shortages, standards and service constraints | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-058 | Trade unions | Civil society / professional / scholarly discovery stream | Sudan | Employment conditions, wages, workplace institutions and worker evidence | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-059 | Producer cooperatives | Civil society / professional / scholarly discovery stream | Sudan | Ownership, production, finance, collective services and local enterprise | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-060 | Farmer and pastoralist associations | Civil society / professional / scholarly discovery stream | Sudan | Land use, seasonal mobility, water, markets and lived implementation constraints | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-061 | Women's organizations | Civil society / professional / scholarly discovery stream | Sudan | Employment, business ownership, land/finance access, safety and participation | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-062 | Sudanese Researchers Foundation and credible scholarly networks | Civil society / professional / scholarly discovery stream | Sudan | Discover Sudanese research; verify each network, researcher and underlying publication | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-063 | Sudanese diaspora scholarship | Civil society / professional / scholarly discovery stream | Sudan | Technical skills, research partnerships, mentoring and credible diaspora investment mechanisms | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-064 | Independent Sudanese economic/research centres | Civil society / professional / scholarly discovery stream | Sudan | Alternative analysis; examine methods, funding, data provenance and conflicts | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-065 | Emergency Response Rooms | Civil society / professional / scholarly discovery stream | Sudan | Community-led humanitarian delivery and local evidence; protect identities and operational safety | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-066 | Humanitarian community organizations | Civil society / professional / scholarly discovery stream | Sudan | Local coverage, assistance delivery, accountability and independently corroborated needs | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-067 | Sudanese journals and historical newspapers | Civil society / professional / scholarly discovery stream | Sudan | Contemporary records, debates, cultural history and primary-source context | Pending official endpoint | Discover reports / theses through institution | P1 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### UN and international institutions

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-068 | UNESCO | Multilateral research / data | Global / Sudan-focused use | Education, science, universities, technology, heritage, culture, media and climate education | [Institutional locator](https://www.unesco.org/) | [Publications / repository](https://www.unesco.org/en/fieldoffice/khartoum) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-069 | FAO | Multilateral research / data | Global / Sudan-focused use | Agriculture, livestock, fisheries, food security, land, water, remote sensing and affordable technology | [Institutional locator](https://www.fao.org/) | [Publications / repository](https://www.fao.org/faolex/) | P1 | 2026-10-25: 1/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-070 | UNIDO | Multilateral research / data | Global / Sudan-focused use | Manufacturing, industrial policy, SMEs, value chains and industrial technology | [Institutional locator](https://www.unido.org/) | Discover reports / theses through institution | P1 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-071 | ILO | Multilateral research / data | Global / Sudan-focused use | Employment, youth, women, vocational skills, cooperatives and informal work | [Institutional locator](https://www.ilo.org/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-072 | UN Economic Commission for Africa (UNECA) | Multilateral research / data | Global / Sudan-focused use | African development, industrialization, trade, digitalization and infrastructure | [Institutional locator](https://www.uneca.org/) | [Publications / repository](https://repository.uneca.org/) | P1 | 2026-10-25: 1/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-073 | UN-Habitat | Multilateral research / data | Global / Sudan-focused use | Cities, housing, urban transport, planning and land | [Institutional locator](https://unhabitat.org/) | Discover reports / theses through institution | P1 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-074 | UNEP | Multilateral research / data | Global / Sudan-focused use | Environment, climate, water, natural resources and post-conflict assessments | [Institutional locator](https://www.unep.org/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-075 | IAEA | Multilateral research / data | Global / Sudan-focused use | Uranium, nuclear/radiation evidence, medicine, agriculture and isotope technology | [Institutional locator](https://www.iaea.org/) | [Publications / repository](https://www.iaea.org/publications) | P1 | 2026-10-25: 0/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-076 | UNDP | Multilateral research / data | Global / Sudan-focused use | Governance, markets, livelihoods, development and digital government | [Institutional locator](https://www.undp.org/) | [Publications / repository](https://www.undp.org/sudan) | P1 | 2026-10-25: 0/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-077 | UNICEF | Multilateral research / data | Global / Sudan-focused use | Children, education, nutrition, water and social protection | [Institutional locator](https://www.unicef.org/) | [Publications / repository](https://www.unicef.org/sudan/) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-078 | WHO | Multilateral research / data | Global / Sudan-focused use | Health systems, disease prevention and public-health evidence | [Institutional locator](https://www.who.int/) | [Publications / repository](https://www.emro.who.int/countries/sdn/) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-079 | WFP | Multilateral research / data | Global / Sudan-focused use | Food security, markets, logistics and assistance operations | [Institutional locator](https://www.wfp.org/) | [Publications / repository](https://www.wfp.org/countries/sudan) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-080 | ITU | Multilateral research / data | Global / Sudan-focused use | Telecommunications, connectivity, access and affordability | [Institutional locator](https://www.itu.int/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-081 | WIPO | Multilateral research / data | Global / Sudan-focused use | Innovation, intellectual property, patents and technology diffusion | [Institutional locator](https://www.wipo.int/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-082 | UNCTAD | Multilateral research / data | Global / Sudan-focused use | Trade, investment, commodities and development | [Institutional locator](https://unctad.org/) | Discover reports / theses through institution | P1 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-083 | UN Sudan publications | Multilateral research / data | Global / Sudan-focused use | Cross-agency Sudan reports and access to original institutional publications | [Institutional locator](https://sudan.un.org/) | [Publications / repository](https://sudan.un.org/en/resources/publications) | P1 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |

### Development banks and economic institutions

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-084 | World Bank | Development finance / economic research | Global / Africa / Arab region | Documents and Reports, project appraisals, datasets, evaluations and infrastructure research | [Institutional locator](https://www.worldbank.org/) | [Publications / repository](https://documents.worldbank.org/) | P2 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-085 | International Monetary Fund (IMF) | Development finance / economic research | Global / Africa / Arab region | Macroeconomic data, country reports, monetary analysis and historical programmes | [Institutional locator](https://www.imf.org/) | [Publications / repository](https://www.imf.org/en/Countries/SDN) | P2 | 2026-10-25: 0/2 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-086 | African Development Bank (AfDB) | Development finance / economic research | Global / Africa / Arab region | African infrastructure, industrialization, finance and project evaluation | [Institutional locator](https://www.afdb.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-087 | Islamic Development Bank (IsDB) | Development finance / economic research | Global / Africa / Arab region | Development financing, sector projects and implementation evidence | [Institutional locator](https://www.isdb.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-088 | Arab Fund for Economic and Social Development | Development finance / economic research | Global / Africa / Arab region | Infrastructure, financing, project appraisals and evaluation | [Institutional locator](https://www.arabfund.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-089 | Arab Monetary Fund | Development finance / economic research | Global / Africa / Arab region | Arab monetary, fiscal, financial-inclusion and economic data | [Institutional locator](https://www.amf.org.ae/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-090 | OPEC Fund | Development finance / economic research | Global / Africa / Arab region | Development projects, financing and completion evidence | [Institutional locator](https://opecfund.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-091 | International Fund for Agricultural Development (IFAD) | Development finance / economic research | Global / Africa / Arab region | Smallholders, rural finance, agricultural development and evaluations | [Institutional locator](https://www.ifad.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-092 | African Export-Import Bank (Afreximbank) | Development finance / economic research | Global / Africa / Arab region | Trade finance, industrial exports and African value chains | [Institutional locator](https://www.afreximbank.com/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-093 | Other African development institutions and regional development banks | Development finance / economic research | Global / Africa / Arab region | Identify relevant regional lenders and original appraisals; do not assume a specific institution from this umbrella | Pending official endpoint | Discover reports / theses through institution | P2 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### African and Arab institutions

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-094 | African Union | Regional intergovernmental / research | Africa / Arab region | Regional development, institutions, integration and policy commitments | [Institutional locator](https://au.int/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-095 | African Continental Free Trade Area institutions | Regional intergovernmental / research | Africa / Arab region | Trade rules, implementation, market access and regional value chains | [Institutional locator](https://au-afcfta.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-096 | Nile Basin Initiative | Regional intergovernmental / research | Africa / Arab region | Water, hydrology, basin planning and competing demands | [Institutional locator](https://nilebasin.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-097 | IGAD | Regional intergovernmental / research | Africa / Arab region | Regional livelihoods, climate, pastoralism and integration | [Institutional locator](https://igad.int/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-098 | COMESA | Regional intergovernmental / research | Africa / Arab region | Trade, regional markets, transport and industrial cooperation | [Institutional locator](https://www.comesa.int/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-099 | Arab League institutions | Regional intergovernmental / research | Africa / Arab region | Locate relevant Arab sector institutions and original policy documents | [Institutional locator](https://www.lasportal.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-100 | Arab Organization for Agricultural Development (AOAD) | Regional intergovernmental / research | Africa / Arab region | Arab agricultural research, food systems and Sudan-relevant agricultural data | [Institutional locator](https://www.aoad.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-101 | Arab Authority for Agricultural Investment and Development (AAAID) | Regional intergovernmental / research | Africa / Arab region | Agricultural investment, value chains and project performance | [Institutional locator](https://www.aaaid.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-102 | Arab development funds and regional research organizations | Regional intergovernmental / research | Africa / Arab region | Discover additional relevant funds and research bodies; verify institutional identity and mandate | Pending official endpoint | Discover reports / theses through institution | P2 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### Technology and future scanning — United States

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-103 | Office of Science and Technology Policy (OSTP) | Science / technology strategy | United States | Emerging-technology strategies and research-to-policy priorities | [Institutional locator](https://www.whitehouse.gov/ostp/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-104 | National Science and Technology Council (NSTC) | Science / technology strategy | United States | Cross-government science/technology strategies; retrieve exact council documents | [Institutional locator](https://www.whitehouse.gov/ostp/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-105 | National Science Foundation (NSF) | Science / technology strategy | United States | Research programmes, engineering, workforce and emerging technology | [Institutional locator](https://www.nsf.gov/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-106 | Department of Energy and national laboratories | Science / technology strategy | United States | Energy, materials, storage, manufacturing and applied laboratory research | [Institutional locator](https://www.energy.gov/) | [Publications / repository](https://www.energy.gov/national-laboratories) | P2 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-107 | DARPA | Science / technology strategy | United States | Technology trajectories; distinguish military research and prototypes from affordable civilian adoption | [Institutional locator](https://www.darpa.mil/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-108 | ARPA-E | Science / technology strategy | United States | Emerging energy technology and evidence on cost/performance | [Institutional locator](https://arpa-e.energy.gov/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-109 | National Institutes of Health (NIH) | Science / technology strategy | United States | Health research, diagnostics, biotechnology and low-cost intervention evidence | [Institutional locator](https://www.nih.gov/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-110 | National Institute of Standards and Technology (NIST) | Science / technology strategy | United States | Standards, testing, metrology, manufacturing and interoperability | [Institutional locator](https://www.nist.gov/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-111 | NASA | Science / technology strategy | United States | Earth observation, satellite data, climate and practical remote sensing | [Institutional locator](https://www.nasa.gov/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |

### Technology and future scanning — China

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-112 | Ministry of Industry and Information Technology (MIIT) | Science / industrial strategy | China | Future-industry plans, manufacturing, digital infrastructure and application pilots | [Institutional locator](https://www.miit.gov.cn/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-113 | Ministry of Science and Technology (MOST) | Science / industrial strategy | China | Research priorities, innovation policy and technology programmes | [Institutional locator](https://www.most.gov.cn/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-114 | Chinese Academy of Sciences (CAS) | Science / industrial strategy | China | Applied science, energy, materials and research-to-product pathways | [Institutional locator](https://english.cas.cn/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-115 | National future-industry plans | Science / industrial strategy | China | Retrieve original plans for future manufacturing, information, materials, energy, space and health | [Institutional locator](https://english.www.gov.cn/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |

### Technology and future scanning — India

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-116 | Digital India | Science / digital public infrastructure | India | Public digital services, interoperability, inclusion and implementation costs | [Institutional locator](https://www.digitalindia.gov.in/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-117 | NPCI / Unified Payments Interface (UPI) | Science / digital public infrastructure | India | Payments, low-cost access, interoperability and adoption evidence | [Institutional locator](https://www.npci.org.in/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-118 | Indian Space Research Organisation (ISRO) | Science / digital public infrastructure | India | Earth observation, agricultural mapping and accessible satellite applications | [Institutional locator](https://www.isro.gov.in/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-119 | Indian agricultural technology programmes | Science / digital public infrastructure | India | Agricultural innovations and extension; ICAR is a discovery entry point | [Institutional locator](https://icar.org.in/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-120 | Aadhaar / digital public infrastructure research | Science / digital public infrastructure | India | Identity systems, access, exclusion, privacy, security and institutional prerequisites | [Institutional locator](https://uidai.gov.in/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |

### Technology and future scanning — EU, Japan, Korea and Brazil

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-121 | Horizon Europe | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Research results and technologies relevant to low-resource adoption | [Institutional locator](https://research-and-innovation.ec.europa.eu/funding/funding-opportunities/funding-programmes-and-open-calls/horizon-europe_en) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-122 | European Commission Joint Research Centre (JRC) | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Applied science, foresight, energy, agriculture and policy evaluation | [Institutional locator](https://joint-research-centre.ec.europa.eu/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-123 | European Innovation Council (EIC) | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Technology commercialization and cost/maturity signals | [Institutional locator](https://eic.ec.europa.eu/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-124 | Japan Ministry of Economy, Trade and Industry (METI) | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Industrial strategy, manufacturing, energy and commercialization | [Institutional locator](https://www.meti.go.jp/english/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-125 | Japan Science and Technology Agency (JST) | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Applied research, innovation and research-to-product programmes | [Institutional locator](https://www.jst.go.jp/EN/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-126 | New Energy and Industrial Technology Development Organization (NEDO) | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Energy, storage, industrial efficiency and technology demonstration | [Institutional locator](https://www.nedo.go.jp/english/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-127 | South Korean science/industry ministries and research institutes | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Locate original strategies and institute results; evaluate transferability rather than copying national priorities | [Institutional locator](https://english.msit.go.kr/eng/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-128 | EMBRAPA | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Tropical/dryland agriculture, research-extension systems and practical agricultural technology | [Institutional locator](https://www.embrapa.br/en/international) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-129 | Brazilian energy, biofuels and digital-payment research | Science / innovation / applied technology | EU / Japan / South Korea / Brazil | Discover original technical/economic evaluations and payment-system evidence | Pending official endpoint | Discover reports / theses through institution | P2 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### Libraries, archives and historical collections

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-130 | Kandaka Library | Library / archive / collection | Sudan / international | Start with the existing catalogue; identify exact works, provenance and duplicates | [Institutional locator](https://kandaka.com/library/) | `data/library.json` | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-131 | Owner's Calibre catalogue | Library / archive / collection | Sudan / international | Search existing holdings and exact editions before acquisition; local access only | Pending official endpoint | `D:/New Caliber Library` | P2 | Endpoint pending; inventory recorded 2026-10-25 | Local catalogue, not a public repository or blanket licence. |
| RSR-132 | Sudanese university libraries and University of Khartoum collections | Library / archive / collection | Sudan / international | Historical reports, dissertations, journals and regional scholarship | Pending official endpoint | Discover reports / theses through institution | P2 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-133 | Sudan National Records Office / national archives | Library / archive / collection | Sudan / international | Original historical state records; verify access and reproduction conditions | Pending official endpoint | Discover reports / theses through institution | P2 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-134 | Sudan Archaeological Research Society (SARS) | Library / archive / collection | Sudan / international | Archaeology, fieldwork publications and Sudanese heritage research | [Institutional locator](https://www.sudarchrs.org.uk/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-135 | British Library | Library / archive / collection | Sudan / international | Books, newspapers, historical maps, photographs and archival discovery | [Institutional locator](https://www.bl.uk/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-136 | UK National Archives | Library / archive / collection | Sudan / international | Colonial records, plans, administrative reports and historical project evidence | [Institutional locator](https://www.nationalarchives.gov.uk/) | [Publications / repository](https://discovery.nationalarchives.gov.uk/) | P2 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-137 | Durham Sudan Archive | Library / archive / collection | Sudan / international | Sudan archival collections, photographs and historical records; locator may redirect | [Institutional locator](https://www.dur.ac.uk/) | [Publications / repository](https://www.dur.ac.uk/library/asc/sudan/) | P2 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-138 | SOAS collections | Library / archive / collection | Sudan / international | Sudan/Africa scholarship, special collections and archival material | [Institutional locator](https://www.soas.ac.uk/) | [Publications / repository](https://www.soas.ac.uk/research/library) | P2 | 2026-10-25: 2/2 locators reachable | Locator only; verify each document and rights. |
| RSR-139 | Library of Congress | Library / archive / collection | Sudan / international | Historical books, maps, photographs and digitized collections | [Institutional locator](https://www.loc.gov/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-140 | Internet Archive | Library / archive / collection | Sudan / international | Historical scans; verify edition, page completeness, rights and source identity | [Institutional locator](https://archive.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-141 | HathiTrust | Library / archive / collection | Sudan / international | Historical editions and library digitization; access restrictions vary | [Institutional locator](https://www.hathitrust.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-142 | JSTOR | Library / archive / collection | Sudan / international | Academic articles and historical scholarship; paywall/access is not reuse permission | [Institutional locator](https://www.jstor.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-143 | Google Books | Library / archive / collection | Sudan / international | Edition discovery and limited previews; snippets are not full-document evidence | [Institutional locator](https://books.google.com/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. Snippets/previews cannot substitute for reading the work. |
| RSR-144 | Gallica / Bibliothèque nationale de France (BnF) | Library / archive / collection | Sudan / international | Historical books, maps, periodicals and photographic collections | [Institutional locator](https://gallica.bnf.fr/) | Discover reports / theses through institution | P2 | 2026-10-25: 0/1 locators reachable | Unresolved access retained; see link-audit details. Verify documents and rights. |
| RSR-145 | Historical maps and photographic collections | Library / archive / collection | Sudan / international | Locate named holding institutions, creators, dates, provenance and exact reuse terms | Pending official endpoint | Discover reports / theses through institution | P2 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |
| RSR-146 | UNESCO digital collections | Library / archive / collection | Sudan / international | Original education, science, culture and heritage publications | [Institutional locator](https://unesdoc.unesco.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Locator only; verify each document and rights. |
| RSR-147 | Railway archives, agricultural experiment-station reports and historical Sudan government reports | Library / archive / collection | Sudan / international | Recover original plans, feasibility studies and ex-post evaluations; pair proposals with outcomes | Pending official endpoint | Discover reports / theses through institution | P2 | Endpoint pending; inventory recorded 2026-10-25 | Discovery stream; identify the exact body/document and current official URL. |

### NGO and think-tank discovery candidates (explicitly supplemental)

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last link check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-148 | Sudanese Red Crescent Society | NGO / independent policy research candidate | Sudan / international | Locally grounded humanitarian operations; verify coverage, accounts and current organizational identity | [Institutional locator](https://srcs.sd/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |
| RSR-149 | International Committee of the Red Cross (ICRC) | NGO / independent policy research candidate | Sudan / international | Conflict-related humanitarian evidence and operational reporting; no automatic donation endorsement | [Institutional locator](https://www.icrc.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |
| RSR-150 | Médecins Sans Frontières (MSF) | NGO / independent policy research candidate | Sudan / international | Medical operations, access constraints and health-service evidence | [Institutional locator](https://www.msf.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |
| RSR-151 | Norwegian Refugee Council (NRC) | NGO / independent policy research candidate | Sudan / international | Displacement, shelter, education and humanitarian-access research | [Institutional locator](https://www.nrc.no/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |
| RSR-152 | Economic Research Forum (ERF) | NGO / independent policy research candidate | Sudan / international | Regional economic research, labour markets and underlying empirical papers | [Institutional locator](https://erf.org.eg/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |
| RSR-153 | ODI Global | NGO / independent policy research candidate | Sudan / international | Development policy and humanitarian research; examine funders and assumptions | [Institutional locator](https://odi.org/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |
| RSR-154 | Chr. Michelsen Institute (CMI) | NGO / independent policy research candidate | Sudan / international | Sudan-related governance, political economy and research methods | [Institutional locator](https://www.cmi.no/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |
| RSR-155 | Rift Valley Institute | NGO / independent policy research candidate | Sudan / international | Locally grounded regional history, political economy and Sudan research | [Institutional locator](https://riftvalley.net/) | Discover reports / theses through institution | P2 | 2026-10-25: 1/1 locators reachable | Supplemental discovery candidate; assess methods, funding and operational evidence independently. Locator only; verify each document and rights. |


## 17.2 Standing source-use and acquisition requirements

1. **Sudanese evidence first.** Search the relevant ministry, GRAS, ARC, university repository, local journal, professional/community body and historical collection before presenting an imported idea as new. Include regional scholarship beyond Khartoum. Record a search that finds nothing as a search result, not proof that no Sudanese work exists.
2. **Read the actual work.** For every acquired or cited item record exact title, author/institution, publication date and edition, original publication/repository URL, access date, local or catalogue location, rights/reuse terms, duplication status, relevant pages, method/data limits and the RSR IDs used. Distinguish an announcement, strategy, pilot, feasibility study, measured result and independent evaluation. Search for both the original plan and what happened afterward; historical plans, railway records, experiment-station reports and ex-post evaluations are permanent acquisition streams.
3. **Evaluate sources critically.** Government releases, UN reports, development-bank policy recommendations, NGOs, think tanks, companies, academic papers and oral histories all require assessment appropriate to their claims. Examine methods, year, geographic coverage, funding, conflicts, institutional incentives and corroboration. Use bank data and evaluations without automatically adopting their policy prescriptions. Verify NGO financial transparency, actual delivery, local partnerships and coverage; registry inclusion is not donation advice or an endorsement.
4. **Protect rights and provenance.** Lawful access does not automatically permit republication, translation or rehosting. Retain exact edition/page completeness and asset identity. Follow the existing Library source-repair workflow before indiscriminate expansion; do not replace a missing source with a different work or treat a title match as identity verification. Record sensitive community testimony safely and avoid exposing Emergency Response Room identities or operational details.
5. **Keep storage boundaries explicit.** Kandaka's new authorized research uploads belong in the `kandaka-library` Cloudflare R2 bucket. The separate Nile Book Store bucket contains some legacy catalogue URLs but is not the default destination for new Kandaka research. Check each catalogue record, exact key, rights and duplicate status. Do not globally rewrite legacy URLs, change permissions, upload or delete assets as part of this registry synchronization.
6. **Maintain the registry during research.** Add newly discovered credible sources with stable IDs and all fields above; record why they are useful and whether they are primary sources or discovery leads. Update broken endpoints and last-check evidence without silently deleting the institution or claiming that a locator check verifies its findings. Merge duplicate institutional records, preserve aliases/provenance, and link exact publications from the relevant article/Library research record. This maintenance rule creates no new automation or publication permission.

## 17.3 Low-cost and novel-technology research requirement / شرط بحث التقنيات الميسّرة والجديدة

Every relevant development, technology or infrastructure investigation must explicitly look for inexpensive, practical or newly affordable alternatives, including Sudan-developed research that may already exist. Consult ARC, Sudanese universities and applied-research institutions alongside UNESCO, FAO, UNIDO and the technology-strategy streams above. Novelty alone is not a reason to recommend a technology.

Use the **Sudan Technology Opportunity Filter** for every promising candidate: does it solve a defined Sudanese problem; is it useful now or soon and becoming affordable; can Sudan operate, repair and supply it; can it work outside Khartoum; can ordinary people, women, young people, older people and disabled people access it; can it create local skills/jobs, raise productivity, reduce import dependence or save foreign exchange; and is there a cheaper, simpler alternative? Account for institutions, governance, standards, procurement, recurrent costs and maintenance, not only the equipment price.

Record technology maturity (research, prototype, pilot or demonstrated deployment), independent performance evidence, full lifetime cost, imported inputs/foreign-exchange needs, energy/connectivity needs, spare parts, technician training, security/privacy where relevant, environmental/social effects and failure conditions. Distinguish locally feasible adoption, assembly/manufacture and ambitious frontier research. Evaluate implementation capacity, not only a foreign country's headline strategy.

Permanent discovery areas include low-cost satellite crop monitoring; agriculture/mapping drones; solar plus storage; solar cold chains; Arabic/local-language educational tools; telemedicine and affordable diagnostics; USSD and digital payments; open-source government software; irrigation/water sensors; selected repair parts and distributed manufacturing/3D printing; seed/genetic-resource and agricultural innovations; satellite broadband; affordable devices and offline/low-bandwidth access. These are **research leads, not adopted policies or approved articles**.

Review US, Chinese, Indian, EU, Japanese, Korean and Brazilian programmes as comparative evidence. China's future manufacturing, information, materials, energy, space and health domains are scanning categories, not a shopping list for Sudan. Examine pilots, standards, finance, universities, skills, industrial clusters and conversion of research into usable products. Seek the actual documents behind claims about Sudanese digital strategy, USSD services, Baladna, the proposed 2026–2076 vision and AI degree programmes; earlier conversation claims require fresh primary-source verification before article use. Do not turn announced services or training programmes into proven outcomes.

يُلزم هذا المسار بالبحث عن الحلول منخفضة التكلفة والتقنيات التي أصبحت ميسّرة، وعن أبحاث السودانيين والحلول المحلية قبل اقتراح حلول مستوردة. تُقيّم الجدوى والتكلفة طوال العمر والصيانة والمهارات والطاقة والاتصال وإتاحة الاستخدام خارج الخرطوم، مع التمييز بين الإعلان والتجربة والنتيجة المثبتة. إدراج تقنية أو مصدر هنا لا يعني اعتماده سياسياً أو الموافقة على نشر مقال عنه.

## 17.4 Completeness and follow-up

All source families in the recovered registry are represented: Sudanese government/data, science/research, the fourteen named universities plus an open discovery row, digital/public infrastructure, professional/community sources, UN agencies, development banks, African/Arab institutions, US/China/India/EU/Japan/Korea/Brazil technology scanning, libraries/archives, NGOs and think tanks. AfDB, UNECA, CBOS, ARC Library and university collections are cross-cutting sources; reuse their stable records rather than duplicating them for every article.

Institution-specific publication endpoints still need discovery where explicitly marked pending. Link-audit transport results must be refreshed when the source is used. The recovered conversation's detailed institutional counts, current officeholders and service announcements are not imported as verified facts. The original source lists, research requirements, article ideas, thesis decisions, approvals and publication rules remain in force.

# 18. Culture placement audit and new owner ideas — 25 October 2026

The owner approved the category update, then noted that Culture contains only one article. Read-only audit: the section currently contains the published bilingual wrestling article; `protecting-sudans-memory` remains draft-protected. The already-published `film-tv-theatre-industry-sudan` and `mobile-cinema-development-sudan` are stored under Ideas despite Culture metadata (Arabic `ثقافة`), while the Culture section lists its own child pages. This explains the one-article section without implying that unpublished work should be released. Reclassification of those two existing essays is a candidate for a later decision; no article path, title, body, category, draft flag, date or alias changes in this registry batch. The owner's reply proposed new Culture coverage rather than selecting the offered reclassification.

**New owner-requested Culture directions — IDEA / RESEARCH NEEDED; NOT APPROVED FOR PUBLICATION.** No release date, draft/translation commission or displacement of the existing queue is inferred.

| ID | Working brief | Category | Research and approach | Images / rights | Approval |
|---|---|---|---|---|---|
| C26-01 | A history of Sudanese cinema | Culture; historical context | Trace production, exhibition, filmmakers and audiences across periods and regions using film archives, contemporary records, scholarship and clearly attributed oral histories. Narrow the chronology and thesis with the owner before drafting; distinguish surviving evidence from gaps. | Actual identified films, cinemas, posters or archival photographs with verified permissions; no presumed rights to film stills. | USER REVIEW: broader EN/AR drafts ready 11 November 2026; drafting expressly commissioned; no publication approval |
| C26-02 | Sudanese film reviews and the challenges facing cinema | Culture | Develop original reviews of films actually watched through lawful access, alongside evidence on preservation, funding, training, distribution, venues, censorship and conflict where relevant. Separate aesthetic judgment from claims about the industry; identify each film/edition and consult filmmaker/industry accounts critically. | Verify still, poster and screening rights separately; source links where reproduction is not authorized. | IDEA only; no publication approval |
| C26-03 | Reviews of books still under copyright | Culture / books | Review books read through lawful access, including contemporary Sudanese/Sudan-related works where suitable. Record exact edition, author, publisher and date; offer original critical analysis, distinguish opinion from evidence and verify factual claims. The owner need not restrict reviews to public-domain books. Select titles and the review brief before drafting. | Check cover/excerpt permissions separately; no full-text reproduction, translation or rehosting inferred. | IDEA only; no publication approval |

أضاف المستخدم أفكاراً لتاريخ السينما السودانية ومراجعات الأفلام وتحديات الصناعة، ومراجعات كتب لا تزال محمية بحقوق النشر. تُسجّل هذه المسارات كأفكار تحتاج بحثاً وتحديداً مع المستخدم، وليست مقالات معتمدة للنشر. تبقى المقالات المنشورة في مواقعها الحالية وتظل المسودات محمية، ولا يتغيّر جدول النشر.


# 19. C26-01 Sudanese cinema history research — 26 October 2026

**Status: RESEARCH IN PROGRESS / FOCUS DEVELOPMENT. No article drafting, translation, scheduling or publication is authorized by this step.**

Owner explicitly requested research on the history of Sudanese cinema, including achievements and challenges, and agreement on the focus before drafting. The owner selected **all three** focus strands offered: chronological history; filmmakers and landmark films; and why artistic/international recognition has been difficult to sustain as an industry. The owner selected using history to develop practical rebuilding proposals and then requested **all three** practical strands: preservation/access/training/production, financing/distribution, and cinemas/community screenings. A question about particular films, filmmakers, cinemas or personal memories remains open. Do not invent an answer.

**Provisional editorial focus for owner review:** follow a chronological narrative through selected people, films and audiences, then use the historical evidence to develop connected proposals for preservation, skills, finance, distribution and exhibition. Working title: *Sudanese Cinema: Its History, Achievements and the Work of Rebuilding*. Central question: how have Sudanese filmmakers and audiences created a cinema culture, what has disrupted it, and what would help its achievements endure? The thesis/title/length are not yet final. Include women as creators throughout, regional perspectives beyond Khartoum, documentary/experimental work alongside fiction, and accurate historical geography before/after 2011. Treat festival awards as one form of achievement rather than a substitute for artistic analysis, audience access or evidence of profitability.

Initial sourced research and a proposed architecture are saved in [the research and focus note](docs/C26-01-cinema-history-research-2026-10-26.md). It records verified primary festival/archive metadata, Sudanese academic leads, uncertain claims and access limits. No full films were viewed in this pass; no original film review or invented scene analysis. C26-02 reviews remain separate. Preserve the existing published cinema-industry and mobile-cinema essays; use them as companions, not independent evidence or text to recycle.

**Research still needed:** full reading of the 2018 SUST paper by Adel Daifallah and Othman Jamal al-Din; Tuttle and Duot's 2023 archival/oral-history chapter; access to Sudan Memory items including the Wisal Musa Hasan lead; reconciliation of Film Unit foundation and Tajouj release dates; exact credits/first-feature scope for Hopes and Dreams; dated exhibition/production/finance data; actual legal film viewing; current locally led institutions and realistic costs/maintenance for proposals. Avoid unsupported cinema counts, all-time firsts, claims of total disappearance and using pre-war data as a current inventory.

**Approval boundary:** owner has authorized research and scope discussion only. No article body or title metadata, path, draft flag, date, cover, related-reading text, release queue, automation or deployment change. Record further owner focus decisions here before drafting. Images will require exact identification, creator/holder and verified reuse permissions; no film still or poster is assumed public domain.

أذن المستخدم ببحث تاريخ السينما السودانية وإنجازاتها وتحدياتها، والجمع بين التسلسل التاريخي وصنّاع الأفلام والأعمال البارزة وتحليل استدامة الصناعة، وصولاً إلى مقترحات عملية للحفظ والتدريب والتمويل والتوزيع والعرض. لا يزال التركيز والعنوان قيد النقاش قبل كتابة المقال؛ ولا يوجد إذن بالنشر أو تغيير جدول المقالات.

## 19.1 Research Source Registry additions

Continue the registry in section 17 using stable IDs. Existing SUST (RSR-031), UNESCO (RSR-068), Kandaka Library (RSR-130) and Durham Sudan Archive (RSR-137) records remain applicable and are not duplicated. The earlier JSON link audit remains a dated 25 October baseline; these new access observations are from 26 October research, not a retroactive change to that baseline. Search-index excerpts are marked as leads where direct retrieval failed.

| ID | Institution / stream | Type | Country / region | Topics and why Kandaka checks it | Website / institutional locator | Publications / repository | Priority | Last check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-156 | Arsenal Filminstitut | Archive / restoration participant | Germany / Sudan | Sudanese film holdings, restoration, film metadata and filmmaker testimony | [Institutional locator](https://www.arsenal-berlin.de/) | [Research locator](https://www.arsenal-berlin.de/en/archive-distribution/archive-projects/the-film-holdings-of-gadalla-gubara-2013-2016/) | P1 for relevant Sudan cinema research | 2026-10-26 | Project and catalogue pages read; historical accounts, not a current holdings census |
| RSR-157 | Sudan Memory | Digital heritage archive | Sudan / international | Film Unit footage, women camera professionals, Gubara and cinema history | [Institutional locator](https://www.sudanmemory.org/) | [Research locator](https://www.sudanmemory.org/image/FCF-0000030/1/LOG_0000/) | P1 for relevant Sudan cinema research | 2026-10-26 | Indexed records found; direct archive/item access returned 403; inspect actual items before use |
| RSR-158 | Sudan and South Sudan Literature and History Museum (SSLH) | Sudanese historical / cultural research | Sudan / South Sudan | Named Sudanese scholarship on film institutions and regional production | [Institutional locator](https://www.sslh.info/) | [Research locator](https://www.sslh.info/en/posts/cinema-and-communication) | P1 for relevant Sudan cinema research | 2026-10-26 | Rashid Mustafa Bakhit essay dated 25 June 2025 read; conflicting dates/counts require corroboration |
| RSR-159 | Georgetown University in Qatar CIRS Sudan research | University research programme | Qatar / Sudan | Sudan-led/specialist cinema scholarship, archives and research networks | [Institutional locator](https://cirs.qatar.georgetown.edu/) | [Research locator](https://cirs.qatar.georgetown.edu/research/research-initiatives/sudan-in-the-picture-research-on-sudanese-cinema/) | P1 for relevant Sudan cinema research | 2026-10-26 | Programme description read; not itself a completed research finding |
| RSR-160 | Berlin International Film Festival (Berlinale) | Festival primary records | Germany / international | Exact film selection/award categories and production credits | [Institutional locator](https://www.berlinale.de/) | [Research locator](https://www.berlinale.de/media/download/preise-jurys/69_berlinale_awards.pdf) | P1 for relevant Sudan cinema research | 2026-10-26 | Official 2019 award text retrieved; no viewing or current access right inferred |
| RSR-161 | La Biennale di Venezia cinema | Festival primary records | Italy / international | Precise awards, archival film selections and production/development programmes | [Institutional locator](https://www.labiennale.org/) | [Research locator](https://www.labiennale.org/it/news/premi-ufficiali-della-76-mostra) | P1 for relevant Sudan cinema research | 2026-10-26 | Official 2019 award page read; distinguish debut prize from Golden Lion |
| RSR-162 | Festival de Cannes | Festival primary records | France / international | Precise Official Selection milestones and filmmaker records | [Institutional locator](https://www.festival-cannes.com/) | [Research locator](https://www.festival-cannes.com/en/2023/goodbye-julia-mohamed-kordofani-s-gesture-of-reconciliation/) | P1 for relevant Sudan cinema research | 2026-10-26 | 20 May 2023 article read; its first-film claim applies to Official Selection |
| RSR-163 | International Documentary Film Festival Amsterdam (IDFA) | Festival / documentary archive | Netherlands / international | Sudanese documentary credits, dates, funding and women filmmakers | [Institutional locator](https://www.idfa.nl/) | [Research locator](https://www.idfa.nl/en/film/44569379-82a6-416c-bcbb-c34f9318cfcd/heroic-bodies/) | P1 for relevant Sudan cinema research | 2026-10-26 | Catalogue records retrieved; synopsis is not independent verification of depicted history |
| RSR-164 | Sudan Film Factory | Sudanese filmmaker / production / training institution | Sudan / diaspora | Training, production, screening networks and Sudan Independent Film Festival | [Institutional locator](https://sudanfilmfactory.com/) | [Research locator](https://sudan.britishcouncil.org/en/events/sudan-independent-film-festival) | P1 for relevant Sudan cinema research | 2026-10-26 | Own site shows construction notice; partner event/film records provide dated evidence; current capacity needs checking |
| RSR-165 | British Council Sudan | Cultural programme / organiser records | Sudan / UK | Dated screening programmes, audience access and cultural partnerships | [Institutional locator](https://sudan.britishcouncil.org/) | [Research locator](https://sudan.britishcouncil.org/en/events/sudan-independent-film-festival) | P1 for relevant Sudan cinema research | 2026-10-26 | January 2018 event page read; screening venues are not a commercial-cinema census |
| RSR-166 | Goethe-Institut Sudan | Cultural programme / training partner | Sudan / Germany / diaspora | Training project history, film publications and Sudanese cultural collaboration | [Institutional locator](https://www.goethe.de/ins/su/) | [Research locator](https://www.goethe.de/ins/su/de/m/ueb.html) | P1 for relevant Sudan cinema research | 2026-10-26 | Official programme text retrieved; some historic deep links inaccessible; refresh operations before use |
| RSR-167 | Venice International Critics Week | Independent festival-section primary records | Italy / international | Edition-specific film entries, women filmmakers and co-production credits | [Institutional locator](https://sicvenezia.it/en/) | [Research locator](https://sicvenezia.it/en/edition/edition-2025/) | P1 for relevant Sudan cinema research | 2026-10-26 | 2025 edition and Cotton Queen record read; do not use changing site banner as film event date |
| RSR-168 | Arab Film and Media Institute (AFMI) | Film programming / historical synthesis | US / Arab cinema | Discovery of early Sudanese films, filmmaker biographies and legal access leads | [Institutional locator](https://arabfilminstitute.org/) | [Research locator](https://arabfilminstitute.org/history-of-sudanese-cinema/) | P1 for relevant Sudan cinema research | 2026-10-26 | 2022 synthesis read; conflicting chronology requires archival cross-check; not final authority for firsts |
| RSR-169 | Sundance Institute | Festival primary records | US / international | Contemporary Sudanese films, collaborative production and work in exile | [Institutional locator](https://www.sundance.org/) | [Research locator](https://festivalplayer.sundance.org/sundance-film-festival-2025/play/675ddd79ce4c62a58837ab3d/6753190ac1bfe18ea6d0649f) | P1 for relevant Sudan cinema research | 2026-10-26 | Khartoum 2025 catalogue retrieved; its expired festival window is not current streaming availability |
| RSR-170 | ALFILM Arab Film Festival Berlin | Festival programme records | Germany / Arab cinema | Dated Sudanese fiction screenings and regional/women-focused curation | [Institutional locator](https://alfilm.berlin/) | [Research locator](https://alfilm.berlin/en/program/cotton-queen/) | P1 for relevant Sudan cinema research | 2026-10-26 | Cotton Queen 2026 programme page read; festival interpretation is not original film review |
| RSR-171 | Open scholarly collections for Sudan social and film history | University / publisher / research-library discovery | International / Sudan | Locate Tuttle and Duot chapter on southern Sudan cinema, 1943–1965, and exact archival references | [Institutional locator](https://horizon.documentation.ird.fr/) | [Research locator](https://uplopen.com/en/chapters/5379/files/10b3b33a-2b4b-4ec0-be0a-ddd0708d8022.pdf) | P1 for relevant Sudan cinema research | 2026-10-26 | Indexed chapter/book passages located; direct chapter retrieval failed; full reading pending |
| RSR-172 | DOK Leipzig | Festival primary programme records | Germany / international | Recent regional Sudanese documentary work and exhibition/community themes | [Institutional locator](https://www.dok-leipzig.de/) | [Research locator](https://www.dok-leipzig.de/en/programme/films?f%5B0%5D=thema_film_finder_%3A5933&page=2) | P1 for relevant Sudan cinema research | 2026-10-26 | 2026 programme indexed; direct filtered page retrieval failed; verify exact film page before final use |
## 8 November 2026 — Inline bookstore rotation approved for deployment

Owner reviewed the finished bilingual preview and explicitly requested deployment. Inline offers now select from the existing pool using the article hash and UTC day in the browser, refresh at midnight UTC and on tab/page return, and preserve a focused link until focus leaves. Existing bilingual copy, placement, exclusions and no-JavaScript fallback retained. UTC rollover and homepage regression tests and full Hugo 0.160.0 build passed; desktop/mobile preview verified. Deploy only this reviewed implementation; production verification pending. Review receipt: docs/inline-ad-rotation-review-2026-11-07.md.
## 8 November 2026 — Deployment verified

Owner authorized deployment. Commit 959e0044e8462bcc158882b78b65f1f852d1e38e deployed successfully as Netlify production 6af1019f3bd87b9897f4e486 at 2026-11-08T23:12:35.763Z (17:12 Chicago). Live English/Arabic Khartoum article requests returned 200, each with one fallback, ten inert offers and matching article seed 203051704; directions LTR/RTL retained. Live runtime bytes exactly match reviewed code, and both aid-page exclusions pass. Midnight/browser lifecycle behavior passed deterministic tests before release. Post-deployment browser visual check timed out; the previously reviewed desktop/mobile preview remains the visual evidence.
## 9 November 2026 — Art & Visual Heritage timing and refresh repair

Owner explicitly authorized fixing the live Art & Visual Heritage section and showing when its next update is due. This is a technical/display repair of the existing reviewed collection, not approval of new artworks or articles. The 24 October Sudan/Nubia/Kush-only homepage rule remains authoritative; removed international works stay excluded.

The homepage now rotates already reviewed bilingual image-backed cards at Saturday 10:30 America/Chicago in the browser, matching the existing Hugo selector without waiting for another Netlify build. The static selection remains the no-JavaScript fallback. Both homepage/gallery editions show the latest reviewed illustrated-addition date, the next weekly review (Saturday 10:00 Chicago), and next homepage rotation (Saturday 10:30 Chicago), with daylight-saving-aware dates. Existing source-only recommendations are linked separately on the homepage. Reviews do not guarantee new additions, and all existing source/rights/bilingual and individual approval gates remain in force. Existing automation schedules and the photo/article streams are unchanged. Detailed validation and publication status: docs/artwork-refresh-repair-2026-11-09.md.

## 9 November 2026 — Sudan in Images refresh and update timing

Owner requested applying the verified Art & Visual Heritage refresh/display approach to Sudan in Images. The existing Saturday 10:30 America/Chicago photo-review schedule remains unchanged. The homepage rotates only already-public verified bilingual photos at that weekly boundary without requiring a new site build; its featured photo follows the first selected card. The full gallery retains its normal listing. English/Arabic homepage and gallery notices show the latest recorded reviewed-update date and dated next review/rotation, distinguish review dates from historical capture dates, and do not promise new additions before source/rights/bilingual checks. No new photo or article approval, restoration of discovery drafts or other schedule change is authorized by this display repair. Validation and publication status: docs/photo-refresh-repair-2026-11-09.md.
## 9 November 2026 — From the Library refresh and dated schedule

Owner requested the same automatic refresh and next-update display as the artwork/photo sections. Replace per-build random homepage books with synchronized English/Arabic weekly selections from the existing catalogue, rotating Mondays at 10:00 America/Chicago, aligned with the existing research-review cadence. Homepage and full Library show the current selection week and dated next research review/homepage rotation. The selection-week date is not a catalogue-publication claim. The existing Monday review recommends material; it does not automatically add catalogue entries. Existing ingestion authorizations/source/rights checks remain unchanged. Preserve current source/download availability labels, full catalogue/search/filter behavior and all unrelated schedules/content. Next review/rotation: 16 November 2026 at 10:00 CST. Validation/publication record: docs/library-refresh-repair-2026-11-09.md.
## Research registry additions for economic reform evidence — 9 November 2026

These supplement existing RSR-002 (Finance), RSR-018 (CBOS), RSR-084 (World Bank), RSR-085 (IMF), RSR-086 (AfDB) and RSR-152 (ERF). Exact publications, access and rights are in the linked source record. Research inclusion is not endorsement or publication approval. Existing historical locator-check results remain preserved.

| ID | Institution / stream | Type | Country / region | Topics and why checked | Institutional locator | Publication / repository | Priority | Last check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-173 | Refaad Global Journal of Economics and Business | Scholarly publisher | International / Sudan | Sudan-specific macroeconomic studies and methods | https://www.refaad.com/ | https://www.refaad.com/Files/GJEB/GJEB-11-3-11.pdf | P1 for this topic | 2026-11-09 publisher PDF retrieved | Eltahir 2021 read; small author-scored synthesis, causal limitations; CC BY 4.0 stated |
| RSR-174 | HSE working-paper repository | University research | International | Original working versions and IMF-growth meta-analysis methods | https://wp.hse.ru/ | https://wp.hse.ru/data/2021/01/12/1346499911/241EC2020.pdf | P2 | 2026-11-09 PDF retrieved | 2020 working paper distinct from 2021 final article; selected sections reviewed, redistribution rights not established |
| RSR-175 | arXiv economics preprints | Research repository | International | New robustness checks and replication leads | https://arxiv.org/ | https://arxiv.org/abs/2607.04468 | P2 | 2026-11-09 HTML retrieved | 2026 reanalysis, peer-reviewed status not established; replication not rerun; no universal policy conclusion |
| RSR-176 | Cambridge African Studies Review | Scholarly publisher / regional research | Africa / Sudan | Sudanese political economy, institutions and reform critiques | https://www.cambridge.org/core/journals/african-studies-review | https://www.cambridge.org/core/journals/african-studies-review/article/conditionality-breeds-contempt-donor-and-multilateral-myopia-in-sudan/4B4617CA4344272104F80E5C50D44362 | P1 for this topic | 2026-11-09 article retrieved | Ali, Alneel and Hassanain 2025 selected argument reviewed, not causal evaluation; CC BY 4.0 |
| RSR-177 | University of Bremen Sudan Economy Research Group | University historical research | Sudan / Germany | Historical Sudan adjustment debates and implementation | https://media.suub.uni-bremen.de/ | https://media.suub.uni-bremen.de/entities/publication/a599b0b6-6164-47d4-bf6b-ae3471351a3c | P1 historical context | 2026-11-09 metadata indexed; PDF timeout | Wohlmuth/Hansohm 1986 already cataloged; full text not read; all rights reserved |
| RSR-178 | Public Health Reviews | Scholarly review journal | International | Distributional and health risks in adjustment evidence | https://doi.org/10.1186/s40985-017-0059-2 | https://doi.org/10.1186/s40985-017-0059-2 | P2 | 2026-11-09 text retrieved | Thomson et al. 2017 systematic-narrative review; observational evidence, not pooled Sudan effect |

## 9 November 2026 — Three featured Library source links repaired

Owner requested fixing the three current unavailable-file cards. Prepared replacement links to the historical New Sudan Penal Code 2003 archival PDF at ecoi.net, the original Stuart Tyson Smith Smarthistory Naga article, and the original French Kerma et Méroé PDF at kerma.ch. Two PDFs verified by response bytes/page counts and visual title/colophon checks; Smarthistory accessible in a normal browser after automatic security verification. Corrected Kerma's erroneous author and recorded the PDF's January 2006 colophon / legal-deposit 2005 distinction. No full-book reading, current-law assessment, R2 upload or rights expansion claimed. Exactly three catalogue/inventory records and verified PDF format/status entries change; existing homepage identities are retained so the repaired books stay visible this week. Research/rotation schedules and unrelated records are unchanged. Release verification: docs/featured-library-link-repair-2026-11-09.md.
## Research registry addition for first-year reform drafts — 9 November 2026

| ID | Institution / stream | Type | Country / region | Topics and why checked | Institutional locator | Publication / repository | Priority | Last check | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RSR-179 | Development and Change / Wiley | Scholarly publisher | International / Sudan | Sudanese social-policy formation, cash transfers and distribution | https://onlinelibrary.wiley.com/journal/14677660 | https://doi.org/10.1111/dech.12784 | P1 for this topic | 2026-11-09 publisher text retrieved | Ali and Mann 2023; selected argument reviewed; first-online 7 August, July issue label retained; political-economy study, not causal comparison of all alternatives; link only |


## 9 November 2026 — research acquisition and bilingual editorial integration

Owner's standing instruction executed as a substantive acquisition pass: checked the 567-record catalogue, source register, archive inventory, 151-row repository Calibre export, prior watches and article/backlog contents before selecting sources. Live Windows Calibre and external central catalogue remain unavailable. Eight nonduplicate bilingual source-linked records added (575 total); older/undated comparator status explicit. Existing Action for Hope arts record improved with verified CC BY-NC-ND rights and chronology caveat, without duplication.

Actual editable bilingual evidence is in [the dated addendum](docs/editorial-evidence-addendum-2026-11-09-en-ar.md), covering municipal capacity/finance, hazard scale, measured cooling, cultural jobs and Sudanese heritage authority. It advances three research candidates: URBAN-MUNICIPAL-2026-11, ART-WORKSPACES-2026-11, ARCH-DATA-2026-11, connected to earlier drainage/crafts/museum candidates. These are research briefs without release dates. Approved/protected article bodies, covers and cadence preserved.

Five original PDFs downloaded/verified for research; no Kandaka upload. Authenticated `kandaka-library` bucket read succeeded, but the open-licensed multi-hazard original's remote acquisition for storage returned HTTP 403; other files have rights/destination restrictions or are existing sources. [Acquisition log](docs/research-acquisition-2026-11-09.md) records exact review levels, licences, third-party rights, blockers, duplicate decisions and next actions; [file manifest](docs/research-acquisition-2026-11-09-files.json) records page counts/bytes/hashes. No false archive or complete-reading claim. Source register updated.

Validation: JSON/UTF-8 and catalogue invariants checked before commit; no Hugo executable, so no full rendered build. Work committed on `research/2026-11-09-acquisition`; containing Git commit is the receipt, verified after creation. Main/live deployment not changed. Next priorities: source-to-R2 binary transport, Khor Rafit rights/full text, isotope export/terms, live Calibre check, Sudanese-led Kush/Funj and independent housing/local-material evidence. No new article published, copyrighted media rehosted or outreach sent.

أُضيفت ثمانية سجلات بحثية ثنائية اللغة بعد فحص التكرار، وأُنجز ملحق تحريري قابل للتعديل ومسارات بحث جديدة. تحققت ملفات خمسة مصادر وأُثبتت حدود القراءة والحقوق؛ لم يُرفع أي ملف إلى مخزن كنداكة ولم يُنشر مقال جديد. بقيت النصوص المعتمدة والأغلفة وإيقاع النشر محفوظة، والعمل في فرع بحث مستقل دون ادعاء نشر حي.


## 10 November 2026 — owner-authorized research integration and PDF archive

Owner said Go ahead after the remaining upload/integration work was explained. Reconciled PR #21 with fresh main 0bd9e0c, preserving newer articles, drafts, rotations and repaired Library links. Catalogue 575; one CC BY original PDF now archived in Kandaka bucket, verified publicly byte-for-byte (27 pages, 8,680,814 bytes). Temporary single-object uploader removed and deletion verified. Four existing article pairs now contain explicit dated bilingual research addenda; original bytes, covers, dates and flags preserved. No new article released or cadence changed. Acquisition/provenance and publication preparation: docs/research-acquisition-2026-11-10.md. Hugo production build, 575-card bilingual Library checks, all eight rendered updates, original-prefix checks and 4,049-file cover audit passed. Browser visual attempt blocked by Chromium socket permission; no visual inspection claimed. Actual production deployment receipt will follow verification. Remaining: rights-unclear PDFs, live Calibre, Khor Rafit/isotope access and further Sudanese-led Kush/Funj evidence.


## 10 November 2026 — production research update verified

Production commit `928ec40f789452d0a3c09f718a701e6ec2d9bee0` (PR #21 merged) deployed successfully as Netlify `6af316925412dfa7387e2a54` at 13:06:26.815 UTC / 07:06:26 CST. All eight English/Arabic article pages returned HTTP 200 with dated research additions and retained covers; Arabic RTL retained. Both live Library editions returned 200 with 575 cards, the archived original PDF and verified download labels. Repeated public PDF download returned HTTP 200 with application/pdf, 27 pages and byte-identical SHA256; one PDF archived, other rights-unclear sources linked. No new article released. Browser visual verification remains blocked by Chromium socket permissions; no visual inspection claimed. Full receipt: `docs/research-publication-2026-11-10.json`. Existing approved text, release dates/cadence and newer unrelated work preserved.


## 10 November 2026 — household archaeology continuation

Owner requested continuation. Checked current catalogue, source register, inventory, repository Calibre export, research logs and article/backlog corpus. Two nonduplicate bilingual records added: Nasreldein et al. 2025 (Old Dongola food storage, DOI 10.1007/s10437-025-09622-y) and Babiker’s Hamadab urbanism (2025 print issue / 2026 portal date). Catalogue now 577. Original 32-page CC BY 4.0 food-storage PDF archived in Kandaka and public hash verified; nine-page Hamadab original downloaded but publisher-linked only because rights unclear. Isotope Terms of Use resolved and catalogue corrected; Khor Rafit original routes still 403. No duplicate Napata/faience entry.

Actual dated bilingual addenda appended to food-history and urban-planning articles, preserving original bytes, covers, metadata and cadence. Bilingual candidate ARCH-HOUSEHOLDS-2026-11 advanced in docs/household-history-candidate-2026-11-10-en-ar.md; no new article published. Full acquisition/review/rights/blocker log: docs/research-acquisition-2026-11-10-archaeology.md. Current live Calibre/central catalogue remain unavailable. Production verification will be recorded separately after deploy; containing Git commit is the work receipt.

أُضيف مرجعان دون تكرار، وأُرشف أصل مرخّص من ٣٢ صفحة، بينما بقي مرجع الحماداب مرتبطاً بالناشر لعدم وضوح الحقوق. حُدّثت شروط بوابة النظائر، وأُدرجت إضافات مؤرخة في نسختي مقالين مع حفظ النصوص والأغلفة السابقة. مسار تاريخ البيوت قيد البحث فقط ولا يمثل مقالاً جديداً منشوراً.


## 10 November 2026 — archaeology continuation deployed and verified

Commit `484eb9f91d7615ad1b5d40617296f8008eb39864` deployed as Netlify `6af3402c14fabc3b10a361e8` at 16:04:16.530 UTC / 10:04:16 CST. All four updated English/Arabic article pages and both Library editions returned HTTP 200 with the expected evidence; both libraries contain 577 cards and both new source links. Original 32-page food-storage PDF archived in Kandaka and public bytes/hash verified; Hamadab linked only because rights unclear. Isotope commercial-use restriction recorded; no data export. Local Hugo build, 4,050-file cover audit, original-prefix preservation and exact 15-file remote-byte checks passed. No new article published; household-history candidate remains research-only. Full receipt: `docs/archaeology-publication-2026-11-10.json`. Remaining blockers are live Calibre/central catalogue access, Khor Rafit access/rights and additional independent household/construction evaluations.
## Cinema source-registry check update — 11 November 2026

For the existing C26-01 cinema sources (RSR-156–172 and relevant earlier institutional rows), the [dated source-specific review](docs/C26-01-cinema-history-draft-review-2026-11-11.md) records access depth, metadata, rights and outstanding conflicts. It supersedes October abstract-only access notes for the selected SUST and Tuttle/Duot passages only; it does not claim complete reading, universal institutional reliability or new Library acquisition. SFG catalogue dates Jamal to 1981, correcting the earlier research note's 1984 for subsequent use. New BFI viewing-page check supports a premise only; playback/territory not verified. Directors' Fortnight's 1977 Wedding of Zein record adds festival/credit evidence without settling production year. No source rights, media licence or publication permission inferred.


## 11 November 2026 - Economic reform cover approved

Owner approved the fresh Leonardo infrastructure illustration after reviewing it, superseding the rejected people-focused drafts. Apply exactly this image to both language editions of Sudan's First Year: Which Economic Reforms Must Come First?, with localized alt text and an AI-generated conceptual-illustration disclosure. Article prose and original publication date remain unchanged. Homepage latest-article and featured-carousel images inherit the same cover metadata. Scope excludes other articles and automation. Release evidence: docs/economic-reform-cover-2026-11-11.json.


## 14 November 2026 — Weekly artwork additions verified live

Hymns of Peace by Amel Bashier (2023) and In the Present by Ibrahim El-Salahi (1987) are published as complete bilingual source-only entries with links in both homepage editions. Catalogue now 17, nine illustrated and eight source-only. Release bcb49bdd2e71502abf23178a3b7cf0867df72708, Netlify 6af887c9392d9b942ebba5d2, actual publication 16:10:50.140 UTC, independent verification 16:11:04.199905 UTC. Evidence docs/artwork-weekly-2026-11-14.md. No article/photo/Library/schedule changes.

نُشرت «ترانيم السلام» لأمل بشير و«في الحاضر» لإبراهيم الصلحي كنصوص عربية وإنجليزية وروابط للمصدر، وتحقّق ظهورهما في المعرض والصفحة الرئيسية.


## 14 November 2026 — Weekly bilingual photos verified live

Two reviewed pairs published, Kerma Museum city model photographed by Matthias Gehricke on 27 December 2018, and Grand Hotel Khartoum pool courtyard credited to Grandhotelsudan with unknown capture date and confirmed 26 March 2023 upload. Original images, complete bilingual captions, alt, attribution and CC BY-SA 4.0 links verified. Release d231c97809ef86aa82673e177176e03bb35c8f78, matching ready Netlify 6af88ef96cd19ca6ed9ae835, actual 16:41:29.134 UTC, verified 16:41:40.872335 UTC. Evidence docs/photo-weekly-2026-11-14.md. Four candidates reviewed; Kordofan location still unresolved, Second Line Scene explicitly New Orleans and excluded. Article, artwork, Library and automation state unchanged.

نُشرت صورتا مجسّم كرمة وفناء الفندق باللغتين، مع بيان عدم تأكد تاريخ التقاط صورة الفندق. بقيت باخرة كردفان قيد التحقق، ومشهد الموكب من نيو أورلينز خارج نطاق صور السودان.


## 16 November 2026 — New reusable artwork images prepared; automation reconciled; public notices simplified

Owner requested new permitted Sudanese artwork images with full Arabic/English descriptions and asked whether this was automated. Two pictured candidates are prepared for individual approval, NOT PUBLISHED: Met Jar with painted vines (26.4.68 / 552295), Faras, 270 BCE–320 CE; and Shabti of Taharqo (18.2.10 / 544883), 690–664 BCE, probably Nuri with uncertainty retained. Both primary museum object records and API isPublicDomain=true checked; CC0 Open Access applies. Complete uncropped museum images downloaded and visually inspected; unknown makers explicit, proper museum/gift/fund/object credits and complete bilingual metadata saved. Arabic titles are editorial translations. No duplicates in current artwork catalogue. Proposed count 19 including 11 illustrated; all 17 existing records retained. No homepage_since assigned before approval/publication. Exact images, bilingual review, proposed data, hashes and source/access evidence: local deliverables/artwork-review-2026-11-16/review.html, README.md and REVIEW-QA.json in the Kandaka project workspace. Ola Alsheikh’s CC BY-SA 4.0 Aswat Al Madina photo and public-domain Saint Anne from Faras were investigated but image retrieval was blocked, so neither is claimed pixel-inspected or ready. Contemporary mural/painting photography is not cleared solely by its photographer’s licence. The 24 October individual visual-approval requirement remains in force; owner approval of each new candidate is the remaining publication gate.

Existing ACTIVE heartbeat kandaka-weekly-artwork-update audited and updated through Codex automation_update: prioritize reusable image-backed additions, use the current master record, preserve Sudan/Nubia/Kush homepage relevance, separately check artwork/photo rights, show bilingual pictured candidates for individual approval, and report access/rights/approval blockers. ID, kind, name, Saturday10:00 America/Chicago rule, ACTIVE status and target chat unchanged; no duplicate automation. Existing Saturday10:30 homepage rotation unchanged. Prompt no longer relies only on the superseded 10 October international-art authorization. Evidence automation-before.toml and automation-after.toml in the same review folder.

Owner then requested less visitor-facing scheduling information. Removed the duplicate weekly notice and artwork operational date/process notice from the artwork template only; concise introduction, credited images/source links, source-only recommendations, scoped alignment, RTL and automatic rotation retained. LIVE copy-cleanup commit0339fabc180efa8a81aa49aee26e8123337184d2; matching ready production Netlify6afbb67109c0023f0b3e1736, publication2026-11-17T02:06:35.744Z / 16November20:06:35 CST. This display fix does not publish or approve the new candidate artworks. Independent final live checks saved separately in the review folder. No article, photo, Library, Nile store, pricing or other automation changes.

العربية: أُعدّت صورتان متاحتان بترخيص CC0 من متحف المتروبوليتان، لجرة مزخرفة من فرس وتمثال أوشابتي لتهارقا، مع أوصاف واعتمادات كاملة باللغتين. الصورتان بانتظار موافقة المستخدم البصرية ولم تُنشرا. صُحّحت تعليمات الأتمتة القائمة مع إبقاء موعدها، وأُزيلت التفاصيل التشغيلية الزائدة من واجهة قسم الفنون فقط.


## 16 November 2026 — Two pictured artworks APPROVED for bilingual publication

Owner explicitly instructed publication of both reviewed artworks with the exact Arabic/English descriptions and credits, followed by live checks. Approval covers Met Jar with painted vines (26.4.68 / 552295), Faras, 270 BCE–320 CE, and Shabti of Taharqo (18.2.10 / 544883), 690–664 BCE, probably Nuri with uncertainty preserved. Both museum images remain byte-identical to the visually reviewed copies, with verified public-domain/CC0 Open Access status, full museum/gift/fund/object credits and explicit unknown makers. No words in the approved bilingual records changed. Prior 17 catalogue records/translations preserved; resulting catalogue19, illustrated11. Actual completed approval/release-review timestamp 2026-11-17T03:29:54.463878+00:00; no backdating to force homepage display. Existing Saturday10:30 Chicago eligibility rule, concise introduction, scoped card alignment and RTL remain unchanged. Galleries display both new works after deployment; homepage rotation admits them at the next normal boundary.

Local evidence deliverables/artwork-review-2026-11-16/release/PREPARED-RELEASE.json and exact reviewed review.html/candidates.json. Commit/deployment and independent live verification are recorded separately after publication. Approval applies only to these two exact works; other candidate/rights/individual approval gates and all article/photo/Library/Nile/schedules remain unchanged.

العربية: اعتمد المستخدم نشر العملين المعروضين مع الوصفين والاعتمادات باللغتين: جرة مزخرفة من فرس وتمثال أوشابتي لتهارقا. حُفظ النص المعتمد والتحفظ بشأن نوري، وصور المتحف مطابقة للصور التي روجعت. لا يشمل الاعتماد أعمالاً أخرى.


Approved image copies are hosted on Kandaka at /images/artworks/faras-painted-vines.jpg and /images/artworks/taharqo-shabti.jpg. Their exact review bytes are retained. The museum's dynamic jar endpoint changed file bytes while decoded pixels remained identical; hosting the approved copies removes that external dependency. Local actual-Hugo Arabic/English gallery renders passed all eleven artwork cards' complete text, alt, image, source, credit and licence checks; Arabic RTL and the concise public introduction remain. Production and live verification pending at commit time.


## VERIFIED LIVE — 16 November 2026

Both owner-approved works are published in the English and Arabic galleries. Initial release17d63b65f18eb2940934e7d2624e7a1e3393c74f published2026-11-17T03:32:26.086Z / 16November21:32:26CST. Repository line-ending follow-upf3095c392e86f70ff3655fc5b34ba7bc38f7bd79 matches ready production deployment6afbcad1ab9fd3b89cd08a91, published2026-11-17T03:33:45.078Z / 16November21:33:45CST; no deployment error. Independent final live HTML/image verification completed2026-11-17T03:33:56.702609Z. All eleven illustrated artwork cards' complete language-specific titles, maker/date/genre/descriptions, localized alt, image/source/licence URLs and museum credits pass on both galleries and both homepage pre-rendered pools. Both new works are visible in the galleries; exactly three existing homepage cards remain visible until the normal Saturday eligibility boundary. Arabic RTL and absence of the removed operational notices pass. Both Kandaka-hosted images return exact approved bytes and hashes. Gallery URLs https://kandaka.com/images/#artwork-heading and https://kandaka.com/ar/images/#artwork-heading .

Actual-Hugo isolated English/Arabic gallery builds passed; hosted production builds passed. Windows Computer Use was available for observation, but Chrome input actions were declined because user input was detected, including after a fresh state observation. No browser screenshot/layout pass is claimed and no further input was forced. The image/text/markup checks above are independently verified, not browser layout certification. No prices, articles, photo stream, Library, Nile store, other artwork records, rotation policy or automation schedules changed. Approved images alone are hosted locally without crop/retouch. The previous awaiting-approval/preparation-only checkpoints are superseded for these two exact artworks. Final documentation commit additionally removes one surplus blank line at each JSON EOF; no rendered or semantic change and no extra deploy requested.

العربية: نُشر العملان المعتمدان مع الوصفين والاعتمادات كاملين باللغتين، وتحقّق تطابق صورتي الموقع مع الملفين المعتمدين واتجاه العربية وروابط المصادر والتراخيص. يبقى إدخالهما في تدوير الصفحة الرئيسية وفق الموعد الأسبوعي القائم؛ لم يتغير الجدول. لا ندّعي إتمام فحص بصري للمتصفح لأن Chrome رصد نشاط المستخدم ورفض إجراءات التحكم.


## 16 November 2026 — Both approved new artworks featured on the homepage immediately

Owner explicitly requested showing BOTH the approved Faras painted-vines jar552295 and Taharqo shabti544883 on the homepage now, with full reviewed Arabic/English descriptions/credits and aligned text/images. This supersedes the earlier wait-until-Saturday restriction for these two homepage features. Real publication timestamps remain unchanged. Dated feature metadata selects jar first, shabti second, and one item from the existing weekly rotation third. The override expires at the next normal Saturday boundary, 21November2026 10:30CST /16:30UTC, when ordinary selection resumes. No scheduler/automation or photo/Library selector changes. Both Hugo fallback and browser refresh read the same feature expiry/order; no-JavaScript visitors see the same approved works. Regional-only filter, source/licence metadata, uncropped image files, complete approved bilingual wording, concise introduction, scoped alignment and RTL retained. Existing17records and two approvedworks differ only by two feature metadata fields on the latter.

Local actual-Hugo EN/AR homepage builds pass, existing rotation tests3/3 pass, and two focused tests cover immediate display, unique third card, explicit expiry, unchanged photo selection, static/browser parity and duplicate initialization in both languages. Work/evidence deliverables/artwork-homepage-now-2026-11-16. Browser visual/layout check and matching production/live results are recorded after release. Owner-approved image/content publication itself remains unchanged. No article/Nile/pricing/Worker changes.

العربية: طلب المستخدم إظهار العملين المعتمدين فوراً في الصفحة الرئيسية مع الوصفين والاعتمادات كاملين. تتصدر الجرة وتمثال تهارقا البطاقات، وتبقى البطاقة الثالثة ضمن التدوير الأسبوعي. لم تتغير النصوص أو الصور أو تواريخ نشرها الحقيقية أو مواعيد الأتمتة.


## VERIFIED LIVE — 16 November 2026, immediate homepage feature and alignment

Release e881cd2151345fb45cb051ecc46b7106006f1db6 matches ready Netlify production6afbcef128f8be8e0d8d9d53, published2026-11-17T03:51:13.222Z /16November21:51:13CST; no error. Independent actual-browser verification completed 2026-11-17T03:52:36.847301+00:00. BOTH English and Arabic homepages show Jar with painted vines first and Shabti of Taharqo second (right-to-left order on Arabic), plus one current weekly artwork. Full approved title/maker/date/genre/description/alt/collection/rights text and licence/source links retained. The same code selects them in Hugo no-JavaScript fallback and browser refresh, with unchanged real publication dates.

Used an isolated headless installed Google Chrome, without controlling the user's active Chrome window or profile. Actual live pages passed at1280x900 desktop and390x844 mobile in BOTH languages: three visible cards; the two approved local images loaded and object-fit contain; six desktop text rows (category/title/maker-date/description/source/credits) aligned within1CSSpixel across all three cards; image frames equal height/top; no clipped text or card overflow; complete approved bilingual descriptions and credits verified against review data; ArabicRTL correct; no browser page errors. Waited for all three visible card images to finish before final screenshots. Screenshots personally inspected: both desktops and Arabic mobile. Evidence deliverables/artwork-homepage-now-2026-11-16/LIVE-BROWSER-QA.json and en/ar-desktop/mobile.png. This successful actual-browser pass supersedes the earlier active-Chrome-input limitation for this task only; earlier historical limitations are retained as history. Existing three regression tests and two focused feature/parity tests pass; actual-Hugo EN/AR builds and hosted production build pass; release git diff --check passes.

Override expires21November2026 at10:30CST, the next ordinary rotation boundary; the artworks remain published in the full galleries. Neither true publication/review timestamps nor automation schedules, shared photo selector, other artwork wording, concise visitor introduction, article/Library/Nile/pricing/Worker state changed. Owner request complete.

العربية: يظهر العملان الآن في الصفحة الرئيسية باللغتين مع الوصفين والاعتمادات كاملين. أُجري فحص فعلي في متصفح مستقل بعرض الحاسوب والهاتف: الصور كاملة دون قصّ، وصفوف النصوص والاعتمادات متحاذية، واتجاه العربية صحيح، ولا تجاوز في البطاقات أو نصوص مقصوصة. تنتهي أولوية العرض المؤقتة عند موعد التدوير الأسبوعي المعتاد، مع بقاء العملين في المعرض الكامل.


## 16 November 2026 — Automatic immediate homepage display for every approved publication

Owner requested that future approved artworks appear on the homepage automatically when published, with full Arabic/English descriptions, credits and the same aligned layout. Permanent rule: every published, individually approved, image-backed Sudan/Nubia/Kush artwork in the catalogue receives 168 elapsed hours (seven days) of immediate homepage priority based on its real homepage_since release-review timestamp. Show ALL works in a new batch, including four or more; do not truncate new publications to the former three-card preview limit. When there are fewer than three recent works, fill up to three with unchanged weekly older-work selections. At seven days, works stay in the full gallery and normal weekly rotation. Future timestamps are excluded. Newest timestamp first, source-ID tie break, same selection in English/Arabic and Hugo/browser refresh. Existing bilingual template validation and individual visual/rights approval remain prerequisites; this is not blanket approval to publish new works. Source-only recommendations remain separate.

This supersedes the temporary per-work feature-rank/expiry override and earlier wait-until-Saturday policy. Removed only the two temporary metadata fields; real timestamps, all19artwork records, reviewed words, credits, licence/source URLs, approved image bytes, scoped aligned card CSS, RTL and clean public introduction unchanged. Updated the existing ACTIVE kandaka-weekly-artwork-update prompt, preserving id/kind/name/status/Saturday10:00AmericaChicago recurrence/target chat and older-work weekly rotation; no duplicate automation. Pipeline sets authentic current UTC approved-release timestamps, never backdates, and verifies full live English/Arabic home/gallery content and desktop/mobile alignment after deployment.

Validation: actual-Hugo English/Arabic homepage builds pass; seven Node tests pass, including14actual-Hugo selector fixtures in BOTH languages (28parity results), immediate midweek and four-work batch admission, source-ID ties, future exclusion, deduplication, regional filter, 168-hour expiry across DST, browser refresh and shared-photo isolation. Actual homepage caller also renders all four simulated new works visibly in EN/AR; simulation-only timestamp changes were restored and never enter production. A stale midweek-stability test was updated for the expressly requested publication exception. Work/evidence deliverables/artwork-auto-homepage-2026-11-16. Production/browser verification recorded separately after release. No photo/Library/article/Nile/price/Worker changes.

العربية: تظهر الأعمال المصوّرة المعتمدة فور نشرها في الصفحة الرئيسية لمدة سبعة أيام، مع الوصف والاعتمادات كاملين باللغتين. تظهر جميع أعمال الدفعة الجديدة ولو تجاوزت ثلاث بطاقات، وتُستكمل البطاقات من التدوير السابق عند الحاجة. يبقى الاعتماد البصري والتحقق من الحقوق والترجمة شرطاً للنشر؛ لم يتغير موعد المراجعة الأسبوعية.


## VERIFIED LIVE — permanent approved-publication homepage rule

Release c86a0a6481e840a50e0055c060a6b1cdbc4e7e7e matches ready Netlify production6afbd1e8bff012ab8fdb19aa, published2026-11-17T04:03:48.527Z /16November22:03:48CST, no error. Independent isolated installed-Chrome browser check completed 2026-11-17T04:04:22.543536+00:00. Both live homepages retain both approved works and full localized titles/maker/date/genre/descriptions/alt/credits/rights; loaded images are uncropped. EN/AR at1280x900desktop and390x844mobile all4PASS: six desktop text row starts aligned within1CSSpixel, equal image frames, no clipped text/card overflow, ArabicRTL and source/licence links retained, no page errors. English desktop and Arabic mobile screenshots personally inspected. Existing card CSS compares unchanged. Browser evidence deliverables/artwork-auto-homepage-2026-11-16/LIVE-BROWSER-QA.json and four en/ar-desktop/mobile.png files. No user Chrome window/profile controlled.

Seven Node tests PASS including14actual-Hugo date/batch fixtures in both languages, plus two existing actual-Hugo Python regression suites (artwork regional priority/browser parity and shared weekly/photo selector) PASS. Actual caller four-new-work EN/AR simulation PASS; all simulated timestamps were restored and never published. Isolated actual-Hugo bilingual homepage and hosted production builds PASS; release diff --check PASS. Current works' source IDs now resolve ties consistently in both languages; source-ID ordering is not an editorial wording change. All approved text, source/credits/licences, image bytes and genuine timestamps retained. Existing artwork automation prompt updated and ID/kind/name/status/schedule/target compared unchanged; no other automation changed.

This supersedes earlier Saturday-only eligibility and the temporary21November feature expiry for publication display. Future approved image-backed regional additions appear immediately from their authentic homepage_since value, automatically for168hours, all members of a batch visible; then normal catalogue/weekly rotation. No further per-work pin or separate homepage request needed. Individual visual/rights/bilingual approval is still mandatory before publication. Owner request COMPLETE. No article/photo/Library/Nile/price/audio/Worker changes.

العربية: أصبحت القاعدة الدائمة فعّالة: تظهر الأعمال المصوّرة المعتمدة فور نشرها لمدة سبعة أيام، مع جميع أوصافها واعتماداتها باللغتين والتخطيط المتحاذي نفسه. اجتاز الموقع فحص المتصفح الفعلي للحاسوب والهاتف باللغتين؛ بقيت شروط الاعتماد والتحقق من الحقوق والترجمة وموعد المراجعة الأسبوعية كما هي.


## 16 November 2026 — Shorter Library homepage heading and less visitor-facing detail

Owner identified the Library scheduling block as excessive and explicitly requested a less wordy heading. Homepage title shortened from From the Library / من المكتبة to Library / المكتبة. Removed the homepage operational current-week/next-review/next-rotation/explanatory block, retaining only an invisible data-library-updates initialization hook and the existing module script so weekly browser selection still runs. All books / كل الكتب link, current cards, localization, pool, catalogue, full Library page and Monday10AMChicago schedule unchanged. No book/card wording, source/download, artwork/article/Nile or automation change. Scope is the homepage section only. Native public-gallery notices elsewhere are not silently changed. Actual browser checks and production verification recorded after release. Work deliverables/library-heading-short-2026-11-16.

العربية: اختُصر عنوان قسم الصفحة الرئيسية إلى «المكتبة» وحُذفت تفاصيل المراجعة والتدوير التشغيلية من هذا القسم، مع الإبقاء على رابط كل الكتب والبطاقات والتدوير التلقائي كما هي.


## 16 November 2026 — Keep the Library schedule, condensed to one line

Owner clarified: keep scheduling information, but do not take three lines. This supersedes the prior removal interpretation/0aa98bc9 for the homepage. Retain concise Library / المكتبة heading and show one compact line: Next review & rotation: Nov23,10:00AMCST, localized in Arabic. Review and rotation share the same next Monday10AMChicago timestamp, so no duplicate lines; omit verbose current-week/process paragraph. Visible data-library-updates hook and existing module remain; only this homepage line uses compact date formatting, while the full catalogue's separate notice retains its existing format. Complete ISO datetime retained, real timezone/DST/date advancement preserved. All books link, pool, card text/links, weekly selection and schedule unchanged. Three existing Node library tests pass. Actual browser one-line desktop/mobile and weekly-refresh checks recorded after deployment. No catalogue, artwork, article/Nile or automation edits.

العربية: أوضح المستخدم أنه يريد الإبقاء على المواعيد، ولكن في سطر موجز واحد يجمع موعد المراجعة والتبديل المقبلين، بدلاً من ثلاثة أسطر وشرح طويل. بقي العنوان المختصر والكتب والرابط والتدوير الآلي كما هي.


## VERIFIED LIVE — compact Library schedule retained

Owner clarification is implemented, superseding removal: heading Library / المكتبة with one visible concise next review-and-rotation line. Releasef4f20e78e355d927d5f6d90b96ddc8f8ad3f9131 matches ready Netlify6afbd933d6176e627af981b0, published2026-11-17T04:34:51.515Z /16November22:34:51CST, no error. Independent actual browser check completed 2026-11-17T04:36:20.807488+00:00. English displays Next review & rotation: Nov23,10:00AMCST; Arabic localized equivalent retained. Both languages passed1280x900desktop,390x844mobile and320x800narrow (6cases): schedule is exactly one line with no overflow, concise heading fits, All books link and three current cards retained, ArabicRTL correct, no page errors. Exercised real browser refreshLibrary with a simulated next week: schedule datetime and card selection advanced correctly, then restored the real current date/selection; no server data or schedule changed. Three existing Node library tests pass; hosted build and diffcheck pass. Screenshots ENmobile/ARnarrow personally inspected. Full catalogue's original separate schedule formatting and all books/pool/descriptions/downloads unchanged.

Evidence deliverables/library-schedule-compact-2026-11-16/LIVE-QA.json,check_live.py and6en/ar-desktop/mobile/narrow.png screenshots. Earlier QA first hit the previous deploy; another local test stopped printing Arabic under Windows console encoding, fixed only in the test harness. Final six actual-browser results above pass against matching release. No catalogue/artwork/article/Nile/price/audio/Worker or automation changes. Scheduling kept, only visitor wording/layout shortened. Owner request COMPLETE.

العربية: بقيت المواعيد ظاهرة، وجُمعت المراجعة والتبديل في سطر واحد موجز. اجتازت العربية والإنجليزية فحص المتصفح للحاسوب والهاتف والشاشة الضيقة، مع استمرار التحديث الأسبوعي للموعد والكتب دون تغيير الجدول.


## 17 November 2026 — Compact schedules for Sudan in Images and other applicable sections

Owner requested the same retained, concise scheduling treatment used for Library across Sudan in Images and other applicable sections. Shared photo notice (homepage and Images & Art photo stream) now shows one Next review & rotation line with localized compact date/time; photo review and rotation remain Saturday10:30AmericaChicago. Keep a separate short Historical photos show past conditions reminder; all detailed capture dates, captions, source/photographer/licence credits unchanged. Remove only the redundant Weekly reviewed photographs homepage badge and long procedural/duplicate date blocks. Full Library catalogue notice now uses the same one-line Monday10AMChicago review/rotation date as the already-compact homepage. Full ISO datetime and daylight-saving-aware runtime updates remain. No cadence/automation/publication timestamp/content changes. Already-concise Art headings/introduction, other meaningful headings and Nile promotional disclosure remain intact.

Implementation preserves data-photo-updates/data-library-updates hooks and module scripts, as well as hidden-photo CSS. Photo formatter uses a compact month/day option only for the tagged compact notices; review/rotation selection and focus protection unchanged. No catalogue, photograph, article, artwork, price, book/audio or Worker edits. Actual-Hugo shared-partial EN/AR fixture passes; six existing Node photo/library date, DST, selection, focused-link and featured-image tests pass. No redundant new unit tests for wording. Work/evidence deliverables/section-schedules-compact-2026-11-17. Live layout verification and matching production details recorded after deployment.

العربية: طُبّق سطر موجز واحد للمراجعة والتبديل المقبلين على قسم صور السودان وصفحة الصور، وعلى تنبيه المكتبة في الفهرس الكامل. بقي التنبيه المختصر إلى أن الصور التاريخية توثّق الماضي، وجميع التعليقات والحقوق والمصادر والمواعيد والتدوير الآلي كما هي.


## Narrow-screen Arabic schedule label correction

Actual Chrome320px check found the Arabic long dual label wrapping on narrow screens while English stayed one line. Shortened only the repeated Arabic label from المراجعة والتبديل المقبلان to المراجعة والتبديل across photo notices, full Library notice and the existing Library homepage line; full upcoming localized date/time/timezone retained. No font shrinking or nowrap/overflow hiding. Also removed the empty whitespace-only line left by deleting the redundant photo badge. Other text/cards and all cadence/date logic unchanged. Final live recheck follows.


## VERIFIED LIVE — compact schedules across applicable sections

Final release7c3b96070153d3efa223d92b692939ee646a54d3 matches ready Netlify6afcbc7febe29516c9de2979, published2026-11-17T20:44:44.909Z /17November14:44:44CST, no error. Earlier release5bcb6c6dcb928353ebeb3c4f84cb058fc89213b0 condensed the notices; follow-up shortened the repeated Arabic label and removed one empty whitespace-only badge line. Actual CUA Chrome checks completed 2026-11-17T20:46:25.405Z. Both language homepages, Images & Art pages and full Library pages passed at1280pxdesktop and320pxnarrow (12route/viewport cases): every schedule remains one line with no overflow; photo date21November10:30CST and Library23November10:00CST retain full ISO timestamps/runtime Chicago timezone. ArabicRTL retained. Both homepages still show3photos/3Librarybooks; both full Librarypages retain577cards. Historical-photo reminder retained on photo views, dated captions/photographer/licence links unchanged, duplicate Weekly reviewed photographs badge absent. Already-concise Art headings, Nile promotional brand disclosure and other content untouched. No automation or schedule changes.

Six existing Node photo/library update/DST/focus/selection tests and actual-Hugo shared-partial EN/AR fixture pass. Final release diffcheck passes. Initial Arabic320px wrapped; shortening only the redundant Arabic label fixed this without reducing font size or hiding overflow. Browser viewport overrides reset after verification. CUA screenshot proof saved as deliverables/section-schedules-compact-2026-11-17/photo-schedule-proof.jpg; LIVE-CUA-QA.json contains all12checks. An initial cropped capture selected the wrong document region and a subsequent cropped capture timed out; final documented viewport screenshot succeeds and shows the correct photo section. No wrong screenshot is presented. User-owned tabs not changed; agent test tab is ephemeral. Owner request COMPLETE.

العربية: أصبح موعد المراجعة والتبديل في سطر واحد في صفحات الصور والمكتبة المعنية بالعربية والإنجليزية، حتى على شاشة بعرض320بكسل. بقيت المواعيد والمحتوى والصور والتعليقات والاعتمادات والتدوير الآلي كما هي، مع التنبيه المختصر إلى أن الصور التاريخية توثّق الماضي.


## 17 November 2026 — Explicit weekday and time, checked against live schedule configuration

Owner asked to ensure the actual day/time when sections are supposed to change. Read the existing ACTIVE photo-review automation (Saturday10:30AmericaChicago) and Library research automation (Monday10:00AmericaChicago), and confirmed both match the IANA-Chicago Hugo/browser rotation boundaries. No automation/schedule edits. Compact notices now explicitly show abbreviated weekday, date, clock time and time zone; labels shortened to Review/rotation / مراجعة/تبديل to keep one-line layout. No-JavaScript fallback includes weekday too (Arabic weekday names localized). Actual next boundaries: photos Saturday21November2026 10:30CST /16:30UTC; Library Monday23November2026 10:00CST /16:00UTC. Daylight saving remains automatic. These are scheduled review/rotation times, not guarantees that a review yields a new publication. Existing active-tab/focused-link behavior unchanged. Future approved artwork display remains immediate under the separate168hour priority rule.

Three templates and two compact formatter options only; full capture dates/captions/credits/rights, Library records/cards/source/download links, weekly selection and full ISO time attributes preserved. Six existing Node update/DST/focus/selection tests and actual-Hugo EN/AR partial fixture pass. Production/browser checks recorded after deployment. Work/evidence deliverables/section-schedule-weekdays-2026-11-17.

العربية: جرى التحقق من المواعيد الفعلية: صور السودان يوم السبت الساعة10:30صباحاً، والمكتبة يوم الاثنين الساعة10:00صباحاً، بتوقيت شيكاغو مع التوقيت الصيفي تلقائياً. تُظهر التنبيهات الموجزة الآن اسم اليوم والتاريخ والوقت والمنطقة الزمنية بوضوح، دون تغيير الجداول أو محتوى الأقسام.


## VERIFIED LIVE — day/time made explicit

Release55295ce85c35c797589f3cc9f84d7ae5c5827194 matches ready Netlify6afcbe605667676e2a7e0f1d, published2026-11-17T20:52:44.247Z /17November14:52:44CST, no error. Independent actual CUA Chrome checks completed 2026-11-17T20:53:52.119Z. All six EN/AR routes (home/photos/fullLibrary) at1280and320px pass12cases: explicit Sat/السبت forphotos21Nov10:30CST, Mon/الاثنين forLibrary23Nov10:00CST; full ISO datetimes2026-11-21T16:30Z and2026-11-23T16:00Z; one-line/nooverflow notices andRTL retained. Viewportreset aftertesting;correctpublicviewport screenshot savedweekday-proof.jpg. Six existing Node date/DST/update/focus tests and actual-Hugo EN/AR fallbacks pass; explicit static weekday/date/time checks pass after reading the Arabic fixture as UTF8. Matching hosted build and diffcheckpass. SourceACTIVERULES inspected and appautomationcards viewed read-only: photoSA10:30, LibraryMO10:00, bothChicago. No scheduleorautomationchanges. New review material is not promised merely by the scheduled time, and focus protection remains unchanged.

Evidence deliverables/section-schedule-weekdays-2026-11-17/LIVE-CUA-QA.json,weekday-proof.jpg,build_fixture.py and modified-template/formatter snapshots. Labels shortened to Review/rotation / مراجعة/تبديل only to accommodate weekday without losing date/time. All data/cards/captions/credits/images/rights/content/Nile/price/audio/Worker state unchanged. OwnerrequestCOMPLETE.

العربية: تحققت المواعيد وظهرت بوضوح: صور السودان السبت10:30صباحاً، والمكتبة الاثنين10:00صباحاً بتوقيت شيكاغو، مع مراعاة التوقيت الصيفي تلقائياً. بقي التنبيه سطراً واحداً باللغتين على الحاسوب والشاشة الضيقة، دون تغيير الجدول الفعلي.

## 17 November 2026 — Brief section introductions and compact artwork schedule

Owner requested concise artwork scheduling and a more inviting photo introduction, then a brief Library description too. Library homepage introduction: Explore books on Sudan’s history, culture and ideas / اكتشف كتباً عن تاريخ السودان وثقافته وأفكاره. Photo notice: Explore Sudan through the years / اكتشف السودان عبر الزمن. Artwork notice restored in compact Review/rotation format, retaining the distinct Saturday10AM review and10:30AM rotation times. Full ISO timestamps and localized accessible labels retained; differing review/rotation dates expand rather than imply the same day. Existing immediate seven-day display of newly approved art, selection logic, full bilingual artwork descriptions/credits and all photo dates/captions remain unchanged. Actual active artwork automation read and preserved. Production/browser verification to follow.

## VERIFIED LIVE — Brief Library/photo introductions and compact Art schedule

Final release560ab93253fab8d820ff955c9fed0b0fb5c6e953 matches ready Netlify6afcea28ee3da55397dfae77, published2026-11-17T23:59:35.896Z (17Nov17:59CST), no error. CUA Chrome verification completed2026-11-18T00:00:11.343Z (17Nov18:00CST). Eight route/viewport checks (EN/AR home and Images pages at1280/320px) pass: Library purpose sentence and inviting photo sentence correctly localized; every schedule one line/no overflow; ArabicRTL preserved. Art review remains21Nov10AM CST and rotation21Nov10:30AM CST; accessible labels give each full localized date/time, separate ISO timestamps preserved. Initial Arabic narrow wrap fixed by numeric month in Art compact date only, without shrinking type or hiding overflow. Library23Nov10AM and photos21Nov10:30AM unchanged. Existing new-art immediate display, image/content/credits and all catalogue data unchanged.

Actual Hugo EN/AR shared templates build passes. Six existing Node artwork selection/update/DST tests pass; one optional pre-existing fixture parity test skipped. Focused compact-format check passes both languages and the Saturday10:15 boundary where next review and rotation fall on different dates. Diffcheck clean. Screenshotlibrary-proof.jpg and full LIVE-CUA-QA.json saved under deliverables/section-introductions-2026-11-17. Viewport reset. Records completed; no automation/Nile/book/Worker changes.

العربية: أضيف وصف موجز للمكتبة: «اكتشف كتباً عن تاريخ السودان وثقافته وأفكاره»، واستُبدل تنبيه الصور بعبارة «اكتشف السودان عبر الزمن». بقي موعد مراجعة الفنون السبت10ص والتبديل10:30ص في سطر موجز، مع التحقق من العربية والإنجليزية على الحاسوب والشاشة الضيقة.

## 17 November 2026 — Consistent section description and schedule typography

Owner requested matching short description/schedule sizes and spacing across Library, Sudan in Images and Art & Visual Heritage in Arabic and English. Shared CSS classes now set12px normal-weight text,1.5lineheight,8px description-to-schedule gap and12px after schedule. Photo introduction moved above schedule to match Library and Art. Removed competing inline metadata styles; shared stylesheet applies to homepage and corresponding full-page notices. Original bilingual wording, headings, full art descriptions/credits/cards and actual times/selection logic preserved. Live computed-style and responsive verification follows.

## VERIFIED LIVE — Consistent bilingual section text

Release d2dc62f1a56eeaf3c31002eb38cb260e0391380b matches ready Netlify6afcec7d89ec6e5f72a77b82, published2026-11-18T00:09:36.894Z (17Nov18:09CST), no error. CUA Chrome completed2026-11-18T00:10:36.309Z (17Nov18:10CST). Twelve route/viewport cases: EN/AR home, Images and full Library at1280/320px. Every description/schedule computed12px font,400weight,18px line height,0padding/0top margin; descriptions8px bottom gap, schedules12px. Each description immediately precedes its schedule; all schedules stay one line without overflow, ArabicRTL correct. Longer art introduction wraps naturally on narrow screens; original wording retained. Actual review/rotation dates unchanged. Shared CSS replaces conflicting inline metadata definitions. Full book/art card content, images, credits and existing runtime/selection/automation logic unchanged.

Actual Hugo EN/AR shared templates build and release diffcheck pass. No new unit tests for this reversible typography change. QA JSON and personally inspected correct artwork-section screenshot consistent-text-proof.jpg saved under deliverables/section-meta-consistency-2026-11-17. Initial screenshot caught top of page before hash navigation settled; final saved screenshot correctly shows Art title, introduction, schedule and cards. Viewport reset. Shared/master records updated; request complete.

العربية: توحّد حجم أوصاف الأقسام ومواعيدها وتباعدها في المكتبة وصور السودان والفنون والتراث البصري، بالعربية والإنجليزية، مع التحقق من الحاسوب والشاشة الضيقة وبقاء المواعيد والنصوص والحقوق كما هي.

## Withdrawal verified — 17 November 2026

Withdrawal commit 024068fc5311bde7a0a0d769098fdf903bb9864b; matching ready Netlify 6afcf33c8d8b3ca41f729f2e, successful publication 2026-11-18T00:38:59.573Z / 17 November 18:38:59.573 CST. Independent live checks: both article URLs HTTP404; English/Arabic homepages, Culture and Articles listings HTTP200 with no article link. Manuscripts preserved draft:true, both photos withdrawn. Previous release approval revoked; no republication without owner review of expanded bilingual article and photos.

Owner also recommends the Sudanese food site and the Jewish community in Sudan recipe blog. Likely identities verified as The Sudanese Kitchen (https://www.sudanese.kitchen/featured-recipes) and Tales of Jewish Sudan (https://www.talesofjewishsudan.com/recipes). Already cited narrowly in original; next revision should examine a broader selection, distinguish meat-free recipes from vegetarian adaptations, preserve community attribution, and independently check history/representativeness. Do not copy their photos without checking reuse terms. No new article or photo selection approved.

تأكد سحب المقال من الصفحات والقوائم باللغتين. يبقى مسودة تحتاج إلى توسيع ومراجعة وصور جديدة يختارها صاحب الموقع قبل إعادة النشر.


## 17 November 2026 — Expanded vegetarian feature and creator review, LOCAL ONLY

Owner requested continuation after withdrawal: broader dishes and appetizing creator-based visuals, full EN/AR review before republication. Completed new local packet deliverables/vegetarian-table-expanded-review-2026-11-17/review.html, article.en.md, article.ar.md, SHORTLIST.md, RESEARCH.md and CHECKS.json. Six aligned sections and matching source-link sequence. Expanded adas, cooked lentils, beetroot, sliced/mashed aubergine, gurasa, mish, taheena, shatta dakwa, kishri and documented optional-meat bamia alongside ful/tamiya/dakwa and kisra/asida context. Germany claim no longer central. Regional coverage explicitly incomplete.

Original Habi Makes Instagram cooked-lentil post /p/DWBqHjajKL0/ caption and finished-dish preview verified through browser; commercial Morouj co-authorship recorded. Three additional original recipe photographs visually inspected; four visual directions total. Rajaa and Taste of Sudan remain unverified-post leads; TikTok web access blocked. No outreach, image acquisition or publication. Both rejected original photos excluded. No site content/draft flags/date, commits, deployment or automation changed. Local review proposals only; withdrawn article stays draft:true. Fresh owner approval of expanded bilingual text AND images required before republishing.

أُنجزت مسودة عربية وإنجليزية أوسع محلياً مع قائمة صور ومصادر وصناع محتوى للمراجعة. عُوين منشور العدس الأصلي لدى هابي ميكس وصور ثلاث وصفات أخرى، دون اعتمادها للنشر. يبقى المقال مسحوباً حتى مراجعة النصين والصور والموافقة الجديدة.


## 17 November 2026 — Separate eggplant salads, local bilingual review
Updated expanded vegetarian-table review packet with separate peanut/dakwa and yoghurt aubergine sections and two matching source-hosted photo candidates. Peanut photo credited explicitly to Noela Mogga / Taste of South Sudan (related South Sudanese version); yoghurt photo from The Sudanese Kitchen. Asedo’s Kitchen first recipe independently documents peanut preparation. Complete source/photo parity checked. Owner review and photo reuse clearance pending; withdrawal remains in force. No commit, deployment or publication. Review: deliverables/vegetarian-table-expanded-review-2026-11-17/review.html.
فُصلت سلطة الأسود بالدكوة عن سلطة الباذنجان بالزبادي في المسودتين مع صورتين مقترحتين ونسبهما الصحيح. للمراجعة فقط؛ المقال ما زال مسحوباً ولم يُنشر مجدداً.


## Vegetarian feature — broader-source bilingual review
Owner requested substantive source diversity and inviting photographs before publication. Completed LOCAL deliverables/vegetarian-table-broader-sources-review/review.html and full EN/AR manuscripts, RESEARCH.md, CHECKS.json. Added Simsimaya carrot/peanut recipes, Monzir Hamdin shared-ful testimony and photo, Sara Abdalla variation, Bakhita Emiliano broad-bean tamayya. Four image candidates: Monzir ful, Simsimaya carrot, retained Noela peanut, retained Sudanese Kitchen yoghurt. Complete bilingual source/image parity; reuse permission pending. Not published/committed/deployed; withdrawn site article remains protected. Owner must review revised text and imagery.
أُنجزت مراجعة محلية باللغتين بمصادر طهاة أوسع وأربع صور مقترحة. تبقى المسودة للمراجعة ولا تُنشر دون اعتماد النصوص والصور والتحقق من إعادة استخدامها.


## Vegetarian feature — latest owner publication approval, photo clearance pending
Owner explicitly approved the broader-source bilingual article and asked to finish checks, sort photo permissions and publish. Supersedes earlier text/image review holds. Four proposed images are approved editorially but reproduction permission remains unverified. SBS explicitly requires image licensing enquiry; source-supplied ful may be third-party owned. No blanket reuse terms found for Simsimaya, Taste of South Sudan or The Sudanese Kitchen. Prepared approved EN/AR site drafts locally with draft:true and no release date; fixed Arabic ful caption ambiguity (not peanuts). Complete link/image parity checked. Permission requests prepared locally, not sent. No commit, deployment or republication. Do not substitute rejected photos or infer source credit grants permission. See deliverables/vegetarian-table-broader-sources-review/PHOTO-PERMISSIONS.md and FINAL-CHECKS.json.
وافق المستخدم على النصين والصور المقترحة وطلب النشر بعد الفحص وتسوية أذونات الصور. تبقى المسودتان محميتين حتى تأكيد إذن إعادة استخدام الصور الأربع؛ لا يلزم تكرار طلب اعتماد المقال. لم تُرسل طلبات الإذن ولم يحدث نشر.

## 17 November 2026 — Authorized photo-owner outreach sent
User explicitly authorized contacting owners on their behalf and publication of both editions once permissions are confirmed. Sent from bannaga@gmail.com and verified SENT messages:
- SBS rights@sbs.com.au: 2026-11-18T04:14:27Z; Gmail thread/message 1a1ecdcfb2d79905.
- Taste of South Sudan support@tasteofsouthsudan.com: 2026-11-18T04:14:30Z; 1a1ecdd0580f72a7.
- The Sudanese Kitchen salam@sudanese.kitchen: 2026-11-18T04:14:33Z; 1a1ecdd119809849.
Requests cover exact images, bilingual article and on-site previews, worldwide archive display, required credits and resizing only; no social reuse or automatic fee acceptance. Sent does not mean permission granted. No replies/permissions present on immediate thread check.
Simsimaya: request NOT SENT. About page links to Facebook group 367324315943; no verified email found on home/about; Facebook returned temporarily blocked. Do not contact unrelated commenters or guess an address. Arabic request remains prepared in PHOTO-PERMISSIONS.md. Owner can supply direct contact to complete fourth enquiry.
Article remains draft:true, no commit/deployment/publication. Latest approval to publish after all clearances is recorded; do not ask article approval again. Check these exact Gmail threads for replies on next continuation; no new automation was created and no background monitoring is claimed.
أُرسلت ثلاثة طلبات إذن باسم المستخدم إلى SBS ومذاق جنوب السودان والمطبخ السوداني. طلب سمسماية لم يُرسل لعدم توفر وسيلة اتصال مؤكدة وتعذر الوصول إلى مجموعة فيسبوك. لم تصل موافقات ولم يُنشر المقال. اعتماد النشر باللغتين بعد استكمال الأذونات مسجل.

## 17 November 2026 — Revised vegetarian feature immediate release authorized
Latest owner instruction explicitly authorizes publishing Arabic and English now without uncleared recipe photos, then asks for one free-to-use photograph. Release uses the approved broader-source text and one existing unmodified Sudanese kisra photograph inline (Evon2023, 11 June 2023, CC BY-SA 4.0; Commons record rechecked). Localized alt/credit/source/licence; exact locality unspecified. Four uncleared photos and captions excluded, along with prose describing the omitted ful photo. No AI replacement and no rejected photos. Photo-owner enquiries remain pending; later additions authorized only once rights confirmed. This supersedes the earlier publication hold pending all four images. Normal build and live verification pending; no publication claim yet.
أذن المستخدم بالنشر الفوري للنصين مع صورة واحدة متاحة لإعادة الاستخدام. أُضيفت صورة إعداد الكسرة المرخصة مع نسبها وترخيصها باللغتين، وحُذفت الصور غير المأذونة وتعليقاتها. تُضاف الصور الأخرى لاحقاً بعد تأكيد الأذونات.

## 17 November 2026 — Accurate brief Library introduction

Owner explicitly approved changing homepage Library introduction to Research, reports and books on Sudan / أبحاث وتقارير وكتب عن السودان. Text-only replacement; existing shared size/spacing classes and all schedule/card logic unchanged. Current main04fd5013 read and preserved; live bilingual verification follows.

## Revised vegetarian feature — PUBLISHED AND VERIFIED
Release commit 04fd50136abae7074c7b91fe307df9a1f1d83aec. Matching successful Netlify deployment 6afd2849ea838d861d971c0d; actual publication 2026-11-18T04:24:42.829Z / 17 November 22:24:42.829 CST. Independently verified after deployment: both full normalized article bodies match checked build, eight matching sections, Arabic RTL, one licensed kisra article photo each, localized credit/source/licence, live image SHA256 ba14104444cef51025646ea561d22b0f8e5899f7452c7c6b6212174f1e57876e matches repository. Existing Nile promotions excluded from article-photo count and left unchanged. Both public URLs HTTP200:
https://kandaka.com/culture/sudans-vegetarian-table/
https://kandaka.com/ar/culture/sudans-vegetarian-table/
Four uncleared recipe photographs remain excluded; three owner-authorized enquiries sent and Simsimaya contact unresolved. User authorized adding photographs after permissions confirmed. No other publication or automation change. Evidence: deliverables/vegetarian-table-broader-sources-review/LIVE-CHECKS.json. Preparation, commit and actual deployment are distinct above.
نُشر المقال المنقح باللغتين مع صورة إعداد الكسرة المرخصة، وتحقق تطابق النصين والصورة والاعتمادات على الموقع. تبقى صور الوصفات الأخرى خارج المقال حتى تأكيد أذونات استخدامها.

## 17 November 2026 — Short Art & Visual Heritage introduction

Owner requested shorter Arabic/English section descriptions with existing size/spacing. Shared Art partial intro changed to Art and visual heritage from Sudan and beyond / فنون وتراث بصري من السودان والعالم. Same k-section-description class; CSS, schedules, artwork descriptions and credits untouched. Applies to homepage and Images pages. Current main fdd87812 reconciled; production text verification follows.

## 17 November 2026 — Vegetarian feature text-only correction
Owner explicitly rejected the reused kisra photo and requested removal in both editions, also flagging the unrelated queen image on homepage. Root cause: Culture carousel and Latest Articles template insert queen fallback when no cover exists. Removed only this article's inline kisra image and credit in EN/AR; preserved prose, original release date, and kisra image asset used by the separate bread article. Added per-page text_only_images:true and guarded homepage fallback rendering for this article; latest-article card uses full-width text at desktop/mobile widths. Other articles and their images unchanged. Owner authorizes later food-photo additions only after permissions. Preparation local; build/deploy/live verification pending.
طلب المستخدم إزالة صورة الكسرة من نسختي المقال وإزالة صورة الملكة غير المرتبطة به من الصفحة الرئيسية. أُزيلت الصورة واعتماداتها من المقال فقط، وأُوقفت الصورة البديلة لهذه البطاقة وعرض الشرائح باللغتين. تبقى صور الطعام الأخرى معلقة حتى تأكيد الأذونات.

## Text-only correction verified live
Release af9cf00630247ab0864307dca65797f1e2a94561, matching ready Netlify6afd32540df057a8639e03b8, actual publication2026-11-18T05:07:32.946Z /17November23:07:32.946CST. Independent live checks passed both EN/AR complete article bodies, eight sections, zero editorial photos; both homepages have zero images in this article's Latest Articles card AND Culture carousel slide. Queen fallback suppressed for this article; other cards unchanged. Kisra image asset and its separate food-history article preserved. Food-photo rights requests remain pending. Evidence deliverables/vegetarian-table-broader-sources-review/TEXT-ONLY-LIVE.json. No other schedule/publication changes.
تم التحقق من إزالة صورة الكسرة وصورة الملكة البديلة من المقال ومعايناته على الصفحتين الرئيسيتين بالعربية والإنجليزية. بقي النص كاملاً دون تغيير، وتظل صور الطعام معلقة حتى تأكيد أذوناتها.


## 18 November 2026 — Approved ful photograph for both vegetarian editions
Owner approved the displayed ful image for EN/AR with proper caption/credit. Added the unchanged extracted Kym Perkins photograph from Healthy New Communities Cookbook (State of Queensland/Metro South Hospital and Health Service, 2025), printed p44, CC BY4.0. Captions preserve the source's South Sudanese-version attribution and explicitly distinguish this illustration from Monzir Hamdin's recipe. Matching localized alt text; cover replaces text-only flag so the same approved photo appears in homepage previews. No other pending images added. Original article date and prose retained. Build, deployment and live verification pending.
وافق المستخدم على صورة الفول المعروضة للنصين. أُضيفت مع نسبها إلى كيم بيركنز والناشر ورابط الترخيص، وبيان أنها نسخة من جنوب السودان وليست صورة وصفة منذر حمدين. لم تُضف الصور الأخرى المعلقة.


## Approved ful photograph — VERIFIED LIVE (18 November 2026)
Release commit 59e512b2cc2bc99f9df48a996b9d00fc7f813523; matching successful Netlify deployment 6afe51584c41eac54d738b49. Actual publication 2026-11-19T01:32:14.995Z / 18 November 19:32:14.995 CST. Independently verified at 2026-11-19T01:33:27.766386+00:00: full EN/AR bodies match checked build, one approved cover each, credit/source/CC BY4.0 links, corresponding approved images in both homepage Latest Articles cards and Culture carousel. Live image SHA256 19b482d2d16934778a4de8be7620c567e7a21d67d14dfd2ca5917c8a71b7c020 matches approved file.
https://kandaka.com/culture/sudans-vegetarian-table/
https://kandaka.com/ar/culture/sudans-vegetarian-table/
Normal cover audit passed 4529 Markdown files. Initial C: build failed due disk space; incomplete output preserved by moving to D:/Kandaka-builds/vegetarian-ful-20261118-incomplete-preserved after automated review rejected deletion. Successful full production build at D:/Kandaka-builds/vegetarian-ful-20261118 (666.591 sec). No source files deleted. Permission requests for other food photographs remain pending; no other photos added. Evidence: deliverables/vegetarian-table-broader-sources-review/FUL-LIVE.json.
نُشرت صورة الفول المعتمدة وتحقق ظهورها في النصين ومعايناتهما على الصفحة الرئيسية. أُثبت نسب الصورة إلى كيم بيركنز والناشر ورابط الترخيص، مع بيان أنها نسخة من جنوب السودان. الصور الأخرى ما زالت معلقة.


## 21 November 2026 — Sai Island photo verified live

Published the reviewed photograph of the Ottoman fort on Sai Island, taken 28 January 2016 by Valerian Guillot, CC BY2.0, with complete English/Arabic captions, alt text, date, credit and source/licence links. Release commit 891ffab0fc9d640f2f709c4b4be78e75023af07b (PR22); matching ready Netlify 6b01c96a4a3808ba849a4c05; actual publication 2026-11-21T16:41:13.030Z /10:41:13.030 CST. Independent six-route EN/AR detail/gallery/homepage and exact source-image hash checks passed by 2026-11-21 16:42:12 UTC. Source-provided 1024px JPEG SHA256 e9b648711d8d70b3c371327441aaf37059e0d37b8c64d349a7e1da197463cf01. Primary source and pixels inspected; historical-view disclosure retained. Kordofan steamer Af I2523 rechecked but remains held for conflicting capture geography. Two candidates reviewed; one published. Source/tests/build/preview/release evidence: docs/photo-weekly-2026-11-21.md. No article, artwork, Library or automation changes.

English: https://kandaka.com/images/2026-11-19-image-1-b2077cfe/
Arabic: https://kandaka.com/ar/images/2026-11-19-image-1-b2077cfe/

نُشرت صورة قلعة صاي بالعربية والإنجليزية، مع اسم المصوّر وتاريخ الالتقاط وروابط المصدر والترخيص. تحقّقنا من الصفحتين والصورة ومعرض الصور باللغتين. بقيت صورة باخرة كردفان معلّقة لعدم حسم مكان التقاطها.


## 21 November 2026 — Commissioned bilingual hair-history feature

Owner requests an extensive deep dive into Sudanese hair braiding AND men's hairstyles through the ages, plus an accurate review backlog and recommendation for next work. Category Culture with history context. Working title: **Braids, Barbers and Belonging: A History of Hair in Sudan** / **الضفائر والحلاقة والانتماء: تاريخ الشعر وتسريحاته في السودان**. Status: COMMISSIONED RESEARCH AND DRAFTING FOR OWNER REVIEW; not publication approval, no release date.

Scope: substantial illustrated Arabic/English feature; women's mushat traditions, named styles and regional variation; men's styles as a substantial parallel narrative (Beja/Hadendowa, other documented communities, barbers, twentieth-century urban fashions and contemporary practices); ancient Nubian evidence, medieval evidence where available, later historical records and living practice. Include practitioners' skill, tools, adornment, beauty, family occasions, changing taste and livelihoods without forcing a war/reconstruction narrative. Keep Nubia distinct from Nuba, historical Sudan labels distinct from present borders, and South Sudan comparisons explicitly identified. Do not infer unbroken continuity from visual resemblance, date a style by folklore alone, identify wigs/headgear as natural hair without evidence, or universalize a hairstyle's status/marital meaning. Correct colonial assumptions through Sudanese/community sources.

Research and visual plan: docs/sudan-hair-history-research-2026-11-21.md. Source-led photographs and historical depictions with dates, locations, creators and rights; no generic regional models or AI images presented as historical evidence. Show full EN/AR draft and proposed images to owner before publication. Initial discovery only; film not watched, key books not fully read, photographs not cleared. Men's chronology and ancient/medieval visual interpretation require deeper verification.

Backlog reconciliation: current main feature-content scan found no draft:true non-news/non-photo articles. Earlier USER REVIEW labels for Beyond the Pyramids, A Golden Sparrow and a Sea Cow, When a House Changes, Amber and broader cinema history are superseded by their publication records. Archived docs/research/karanog-dongola/revised-article.en.md is a research draft, not proof of a separate unpublished commission; corresponding bilingual article is already draft:false in content/history. Do not count historical review copies as outstanding approvals. Other local/chat-only drafts could not be established from available records. Music/instruments, crafts, artist/architect spotlights, book/film reviews and drinks/sweets remain ideas/research where no later title-specific commission exists. Prioritize this hair feature next; then music/instruments, then drinks/sweets or a specific artist profile.

طلب صاحب الموقع تحقيقاً مطوّلاً عن المشاط السوداني وتسريحات الرجال عبر العصور باللغتين. أُدرج بوصفه بحثاً وصياغة للمراجعة، لا إذناً بالنشر. يشمل تنوّع المجتمعات والفترات وأدوات الزينة والحلاقة وأصوات الممارسين، مع التمييز بين الشواهد الأثرية والروايات والتقاليد المعاصرة. تُعرض المسودتان والصور على صاحب الموقع قبل النشر. لا تُعاد إدراج المقالات المنشورة ضمن قائمة انتظار المراجعة بسبب بقاء نسخها القديمة في ملفات البحث.

## 21 November 2026 — Joplin screenshot ideas reconciled with website / أفكار جوبلين بعد مراجعة الموقع

Owner requested recording the visible ideas and continuing the bilingual hair feature for review. Screenshot shows 56 notes but only visible titles were supplied; no claim to have read all note bodies. All new topics below are IDEA/RESEARCH, not approved publication or scheduled releases. Preserve original Joplin notes. Website checked first: homepage plus Development, History and Culture listings; search engine section snapshots can lag, so absence here is not exhaustive proof of absence. Published coverage includes ports, universities, planning, Funj, medieval dress, Dongola, Miseeda, cinema and everyday archaeology.

أُدرجت العناوين الظاهرة فقط بوصفها أفكاراً للبحث، لا موافقة على النشر. لم تُقرأ أجسام ملاحظات جوبلين ولا جميع الملاحظات الست والخمسين. تُراجع التغطية المنشورة قبل التكليف بأي متابعة.

| Idea | العربية | Scope / overlap |
|---|---|---|
| Structural change in Sudan’s economy | التحول الهيكلي للاقتصاد السوداني | Distinct follow-up to First Year reforms and Sudan Planned Before: productivity, sector shifts and regional employment. |
| Import substitution | إحلال الواردات | Test competitiveness, imported inputs, consumer costs and export capability; no assumption that all local production saves foreign exchange. |
| What import and export reports miss | ما الذي تغفله تقارير الاستيراد والتصدير | Informal trade, coverage gaps, valuation and statistical uncertainty. |
| Higher education gaps | الفجوات في التعليم العالي | Follow-up to existing universities article: specific skills, research and employer links rather than duplicate overview. |
| Cities that need attention and why | مدن تحتاج إلى الاهتمام ولماذا | Regional centres and municipal services; distinguish from new megacity concepts. |
| Historic Sudanese hotels | تاريخ الفنادق في السودان | Date documented hotels and predecessor hospitality forms separately; do not describe prehistoric accommodation as hotels. |
| Wad Ban Naqa | ود بانقا | Site-specific archaeology; distinguish from existing Napata, Sanam and everyday archaeology coverage. |
| Christian Nubian kingdoms; Makuria and Alodia | الممالك النوبية المسيحية؛ المقرة وعلوة | Merge overlapping screenshot ideas; follow up existing medieval Nubia, Dongola and Miseeda treatments with a distinct question. |
| Funj and Hamaj; Nubian and Funj stories | الفونج والهمج؛ حكايات من تاريخ النوبة والفونج | Existing Funj Sultanate overview already published; prioritize Hamaj or a source-led focused story. |
| Gold in Kordofan | الذهب في كردفان | Research deposits, labour, processing and governance; gold-rich is a question, not established commercial reserves. |
| Iran’s self-sufficiency and innovation | الاكتفاء الذاتي والابتكار في إيران | Critical comparative research; costs, sanctions, institutions and transferability, no endorsement or assumed success. |
| Reimagining cities, including The Line comparison | إعادة تصور المدن ومقارنة بمشروع ذا لاين | Compare with servicing existing Sudanese cities; refresh actual project status. |
| A Ministry of Innovation | وزارة للابتكار | Examine institutional functions and alternatives before proposing a new ministry. |
| 6G and satellite internet | الجيل السادس والإنترنت عبر الأقمار الصناعية | Assess affordability, spectrum, maturity and local capacity; do not assume skipping 5G is feasible. |
| Sudanese and Arab streaming platform | منصة للمحتوى السوداني والعربي | Distinct business/distribution follow-up to published cinema history. |
| Islamic Golden Age; ijtihad and reform | العصر الذهبي الإسلامي والاجتهاد والإصلاح | Combine overlapping ijtihad notes; historical evidence and competing interpretations. |
| Minorities and Islam | الأقليات والإسلام | Research rights, citizenship and historically specific communities without generalization. |
| New archaeological sites | مواقع واكتشافات أثرية جديدة | Verify excavation publications and avoid duplicates of published sites. |
| Erkowit, Suakin and domestic tourism | أركويت وسواكن والسياحة الداخلية | Heritage and future possibilities; do not imply present safe access. |
| Five-year plans and constitution | الخطط الخمسية والدستور | Cross-reference existing planning coverage; constitutional angle needs separately defined thesis. |
| How to help Sudanese people | كيف نساند السودانيين | Define practical audience and verify organizations before any recommendation. |
| Sudan wallpapers for iOS, Windows and Android | خلفيات سودانية للهواتف والحواسيب | Product/technical idea, separate from article queue; rights-cleared imagery. |
| Comeuppance: criminals, rapists and money (screenshot wording uncertain) | المساءلة والجرائم والمال — عنوان يحتاج إلى توضيح | Preserve as unclear IDEA; do not infer allegations, named targets or publishable thesis. |
| Deep Sea Ports / Deep Sea Port | الموانئ البحرية العميقة | Two screenshot entries consolidated as ALREADY COVERED by published ports article; no duplicate commission. |

Priority economics development research: structural transformation, selective import substitution, trade-data gaps, regional cities and a narrowly focused university follow-up. Pair with current Library sources, independently checked; no automatic repetition of a starting paper. Hair feature remains the active full EN/AR drafting commission, historical and modern photo review required; no publication approval.

## 21 November 2026 — Hair feature initial bilingual review draft / مسودة الشعر الأولى

Local review package: D:/Kandaka-builds/hair-review-20261121/REVIEW.html with article.en.txt and article.ar.txt. Approximately 1,800 English words including source/review notes; matching Arabic text. Three source-checked and visually inspected proposed photographs: Library of Congress cph.3b34610 woman portrait (1890–1923 catalogue range; photographer unidentified in primary record, no known publication restrictions), Seligman Hadendowa paired portrait (published 1913, public-domain record; reject racial classification), Najla777 contemporary braids (11 February 2023, Sudan per contributor, CC BY-SA4.0). Exact locality/style name not invented. No approved cover. Review files LOCAL ONLY, not website publication; no draft flags changed. This is an initial substantive draft, not completion of the proposed extensive feature: medieval evidence, direct practitioner voices, regional breadth and dated twentieth-century men's fashion examples still need strengthening. Owner must see and approve final EN/AR text and images before publication. Film Braids of Identity not watched; its project page only used. Books accessed through secondary discussion not claimed fully read; Durham catalogue is not direct inspection of its photographs.

أُنجزت مسودة أولى باللغتين مع ثلاث صور تاريخية ومعاصرة للمراجعة محلياً فقط. لم تُنشر ولم يُعتمد غلاف. ما زال يلزم توسيع الشواهد الوسيطة والإقليمية وشهادات الممارسين وتسريحات الرجال في القرن العشرين. موافقة صاحب الموقع على النسختين والصور شرط للنشر.

Library-led next research: UNDP Solar Energy Value Chain Study (18 May2026, publisher summary checked) supports an article on affordable reliable solar services, finance and quality, distinct from megaprojects; SAMRA (4August2026, publisher summary checked) supports selective processing/import-substitution questions, but overlaps Beyond the Farm and small-farmers coverage and needs a narrower thesis. These are research directions, not full-report review or publication authorization. URLs: https://www.undp.org/sudan/publications/solar-energy-value-chain-study and https://www.undp.org/sudan/publications/restoring-trade-and-livelihoods-sudans-agri-food-and-market-resilience-analysis-samra .

## 21 November 2026 — Hair history review v2 / المراجعة الثانية لتاريخ الشعر

Continued authorized drafting, not publication. Updated local D:/Kandaka-builds/hair-review-20261121/REVIEW.html and article.en.txt / article.ar.txt; v1 preserved. About 2,400 EN words including notes, full aligned Arabic. Added four checked source strands: Kulubnarti hair-isotope study (Basha et al.2018, DOI10.1016/j.jasrep.2018.01.010; diet evidence not hairstyles); Ikhlas Hussein/Al-Ra'i al-Aam interview republished Alnilin19September2013 with salon owner Tahani al-Sayyid (reported testimony, no new Kandaka interview); Ali Abdelwahab Osman personal recollection, SudaneseOnline post240 dated19October2017, copying Ibrahim Awad's parted hair (retrospective memory, not national chronology); Elena Vezzadini January2024 conference abstract on beauty specialists' work/social ties (abstract only, talk not watched). Excluded unsupported ancient-origin/medical/national-prevalence claims from the salon report. Alrakoba celebrity-fashion pages blocked, kept as research leads rather than using their snippets as verified facts. Central library prescribed wrapper still fails missing runtime; same index searched via installed Python, no directly useful hair passage recovered. No original books altered.

Three prior inspected photographs retained; no new image or cover approved. HTML checks confirm complete EN/AR sections, RTL Arabic, three embedded images and numbered references1–13 in both. This is a developing review draft, not final release-ready extensive history. Remaining: stronger medieval hairstyle evidence, regional breadth, further practitioner testimony and dated twentieth-century men's photographs. No article flags, release schedules, deployment or live website content changed. Review assets local only; this master status committed separately.

أضيفت إلى النسختين شهادة صحفية لصاحبة صالون وذكرى شخصية عن تقليد تسريحة إبراهيم عوض، مع بحث أكاديمي عن مهن التجميل ودراسة شعر كلوبنارتي التي تتعلق بالغذاء لا التسريحات. بقيت الصور الثلاث السابقة ولم يُعتمد غلاف. المسودة قيد التطوير والمراجعة، غير منشورة؛ ما زال توسيع التغطية الإقليمية وشواهد التسريحات المؤرخة مطلوباً.


## 21 November 2026 — Library-only verified source additions

Owner authorized pending-source review and new bilingual Library acquisitions; no article work. Added UNDP Digital Financial Literacy in Sudan (page5November2026, launch12November) and World Bank Macro Poverty Outlook for Sudan: Annual Meetings2026 (document1October, disclosed16October). Two source-linked records, **577→579**, with exact official links, EN/AR summaries and explicit review/sample/forecast limits. Existing original batch, Rewind Forward, solar study and SAMRA are duplicates and were retained, not re-added.

Active Calibre database checked read-only, central catalog and both live Library editions screened. No matching candidate titles. UNDP original31-page PDF selected passages reviewed; WB country brief both pages reviewed. Neither mirrored: document-specific redistribution rights unverified; binary GET403 / certificate failure recorded without bypass. No R2 or inventory change. MSNA2026 held after official access403; no guessed PDF URL. Prior PDF-archiving queue and Khor Rafit access/rights remain open. November10 successful archives supersede earlier zero-upload notes.

Full provenance/rights/pending decisions: [acquisition log](docs/library-acquisition-2026-11-21.md); scoped bilingual checks: [verification](docs/library-acquisition-2026-11-21-checks.json). Actual deployment/live verification recorded separately after observation. No editorial article, cover, approval, release schedule or automation change.

**العربية:** أضيف تقرير الثقافة المالية الرقمية وموجز آفاق الاقتصاد والفقر بملخصات عربية وإنجليزية، من٥٧٧ إلى٥٧٩ سجلاً. رُوعيت حدود العينة والتوقعات وتواريخ النشر والإفصاح، ولم تُكرر المواد الموجودة أو تُخزن ملفات دون حقوق مؤكدة. بقي تقييم الاحتياجات معلقاً لتعذر الوصول المباشر. لا تغيير في المقالات أو اعتمادها أو مواعيدها.


## 21 November 2026 — Two Library additions verified live

Release `5fdecae377cd9a0bde0716f4aed98d2c4476a8bf`; matching Netlify production `6b027fa9683df2378dda2837` ready, no error. Actual publication **21 November 2026 23:38:48.427 America/Chicago (CST) / 22 November05:38:48.427UTC**. Independent live checks at05:39:05UTC confirmed HTTP200, **579 cards** in each Library, each new source once, both complete localized summaries and Arabic RTL. UNDP financial literacy and World Bank October2026 Sudan outlook are official-source links; **zero PDFs archived**. Existing577 records preserved. No article content/cover/approval/schedule/automation change. Receipt: [machine-readable evidence](docs/library-acquisition-2026-11-21-publication.json). The earlier preparation-only status is superseded for these two additions; pending rights/access/archive tasks remain open.

**العربية:** تحقق النشر الحي للإضافتين وعدد٥٧٩ سجلاً باللغتين وتطابق الملخصات والروابط واتجاه العربية. أُضيفت روابط المصدرين الرسميين دون أرشفة ملفات، ولم تُغيّر المقالات أو مواعيدها.


## 22 November 2026 — Five pending Library PDFs archived and publicly verified

Owner authorized pending PDF rights checks and legally permitted Kandaka archiving. **Five new PDFs, zero new records; catalog remains579.** Existing records upgraded: Pedagogy Under Fire (13pp), Crafting power in Kush (20pp), Eastern Sudan sorghum TPPs (17pp), Omdurman heat chapter (19pp), Sudan lustre ceramics (15pp). Total84pages /30,142,442bytes. CC BY4.0 evidence, caption screens, exact original metadata, PDF signatures, first-page visual checks and SHA256 recorded. All files unchanged; public GET200/application-pdf and byte/page-count matches verified before catalog links added.

Suakin (31-page original acquired) and Pluriversal Pasts (13-page original acquired) remain source-linked pending downstream rights clarity for credited third-party material. Flood paper remains source-linked: local PDF routes supplied HTML, which was rejected. Yesterday's two official reports retain unconfirmed redistribution status. These are blockers, not fabricated permissions or archived copies.

Repository safe explicit-manifest dry run passed. Actual uploads used installed Wrangler OAuth, not old embedded S3 keys; no temporary Worker. Legacy-key revocation remains separately unresolved and is not claimed completed. No existing object overwritten/deleted, no Nile bucket used. Five format/status-map and inventory updates; substantive bilingual summaries and source/DOI links preserved with localized archive notes.

[Rights and acquisition log](docs/pdf-archive-rights-2026-11-22.md) · [exact manifest](docs/pdf-archive-manifest-2026-11-22.json) · [checks](docs/pdf-archive-checks-2026-11-22.json). Normal production deployment and live Library buttons are verified separately after commit. No article, cover, editorial approval, cadence or automation changed.

**العربية:** أُضيفت خمسة ملفات PDF قابلة للتنزيل إلى سجلات موجودة؛ يبقى العدد٥٧٩. تحققت الحقوق والملفات والبصمات والصفحات وروابط التنزيل العامة. بقيت سواكن وماضيات متعددة معلقتين لحقوق المواد المعاد استخدامها، وبحث الفيضانات لتعذر الحصول على ملف صالح. لم تتغير المقالات أو مواعيدها.


## 22 November 2026 — Five PDF download upgrades VERIFIED LIVE

Release f0bf4388a35eecb9031679a87b1bd625329b040d; matching ready Netlify production6b02a0406e4491faf09cdd8f, no error. Actual publication **22November2026 01:57:47.607 America/Chicago (CST) /07:57:47.607UTC**. Independent EN/AR checks at07:58:26UTC confirmed HTTP200,579 Library cards each, all five corresponding PDF links once and localized CC BY4.0 download labels; Arabic RTL preserved. Public PDF responses already checked byte-for-byte and parsed with matching page counts. **Five new PDF files /84pages /30,142,442bytes; zero new bibliographic records.**

Suakin and Pluriversal Pasts retain third-party-rights holds; flood original retrieval remains blocked. Two21November reports remain source-linked pending rights confirmation. Other catalog entries, articles, approved content, covers and automation preserved. Publication receipt: docs/pdf-archive-publication-2026-11-22.json. This supersedes deployment-pending wording for these five upgrades only.

**العربية:** تحقق النشر الحي لخمسة روابط تنزيل جديدة بالعربية والإنجليزية. يبقى الفهرس٥٧٩ سجلاً؛ أُضيفت الملفات إلى سجلات قائمة دون تكرار. ظلت المواد المعلقة روابط للمصادر الأصلية دون ادعاء أرشفتها، ولم تتغير المقالات.

## 22 November 2026 — Five first-draft pairs now prepared; research continues

Supersedes intake-only status above: ten substantive first-pass manuscript files now exist under docs/five-series-review/, with an English/Arabic HTML review index, references, matching citation identifiers and explicit unfinished editorial checks. English drafts approximately 950–1146 words including references/notes; Arabic 730–919. These are initial drafts, not completion of the requested deep research. All remain outside content/ and unapproved for publication.

Four proposed contextual cover images are included in the local review: existing approved harbour illustration (reuse explicitly proposed, not approved for this new article), historical Omdurman market, historical Atbara workshops and Grand Hotel courtyard. No image is automatically approved by prior use elsewhere. Wad Ban Naqa CC0 source identified, but original/thumbnail retrieval returned 403/429; no pixels inspected or substitute image invented. Both Wad pages display an explicit source-preview hold rather than a broken image. More subject-specific images and historical comparisons remain to be sourced. Hotel photo recovered from existing audited local asset and visually checked; uncertain capture date retained.

Ten HTML pages checked: reference-number parity, EN LTR/AR RTL, desktop/mobile overflow, all included images load. Hotel Arabic preview visually inspected. These checks are for the local draft review only, not a production build or website verification. Further work: independent recent trade-data example; current provider/World Bank payment evidence; Sudan-specific innovation institutional/project evidence; full Wad excavation/object records; broader regional hotel documentation and original image checks. No article flags, dates, live content, Library entries or automations changed. Proposed publication spacing remains 48 hours after actual preceding release once each final bilingual/photo package is reviewed and approved. No dates or automatic releases are active.

أُعدت عشر مسودات أولى فعلية باللغتين مع مراجع وصفحات مراجعة وصور سياقية مقترحة لأربعة موضوعات. صورة ود بانقا محددة المصدر لكن جلبها ومعاينتها لم يكتملَا. لم يكتمل البحث المعمق والتحقق النهائي أو اختيار جميع الصور، ولم يعتمد أي نص أو غلاف للنشر.


## 22 November 2026 — Remaining PDF continuation: two further originals archived

Owner authorized rechecking Suakin, Pluriversal Pasts and flood paper. **Two additional PDFs saved and publicly verified: Suakin31pages and Nile flood susceptibility13pages.**44pages /14,755,662bytes; original eight-paper batch now seven archived, one held. Catalog remains579 records. Frontiers' explicit complete-article redistribution policy (including supplied third-party graphics) resolves Suakin's precautionary hold; policy read in normal browser. Flood publisher PDF retrieved successfully through browser session, replacing previous failed HTML responses. Original final-page licence explicitly includes third-party material unless excluded; eight captions screened, Getty attribution retained, no exclusion notice found. No standalone photo licence invented.

Pluriversal Pasts remains held: article CC BY4.0, but item-specific scope of adapted/credited illustrations not resolved after Cambridge policy checks. No permission correspondence sent. Neither a licence grant nor infringement inferred from missing evidence. Existing DOI and bilingual summaries preserved. Two21November reports remain source-linked pending their terms; no change to their records.

Safe explicit-manifest dry run passed; authenticated Wrangler OAuth used, not legacy keys. Two unchanged originals publicly downloaded with HTTP200/application-pdf and exact page/byte/SHA256 matches before catalog updates. Source links retained, format/status maps and inventory rows updated. Two background research tabs closed; all prior Chrome tabs preserved. No article, cover, approval, cadence or automation change; concurrent other-chat work preserved.

[Rights and retrieval continuation](docs/pdf-continuation-rights-2026-11-22.md) · [exact file manifest](docs/pdf-continuation-manifest-2026-11-22.json) · [checks](docs/pdf-continuation-checks-2026-11-22.json). Deployment/live Library verification recorded separately when observed. This supersedes earlier Suakin/flood storage holds only.

**العربية:** أُرشف أصل سواكن وأصل بحث الفيضانات بعد حسم سياسة إعادة النشر واسترجاع الملف الصحيح والتحقق من البصمات. أصبحت الدفعة سبعة ملفات من ثمانية، ويبقى الفهرس٥٧٩. بقيت ماضيات متعددة معلقة لحقوق الرسوم المعاد استخدامها، دون اختلاق أذونات أو تغيير المقالات.


## 22 November 2026 — Suakin and flood PDF downloads VERIFIED LIVE

Release45205def526f7d15b727b9daa8eebe8c61bd9577; matching ready Netlify6b02a98cb24fe5974da70c2c, no error. Actual publication **22November2026 02:37:31.857 America/Chicago (CST) /08:37:31.857UTC**. Independent live verification08:37:46UTC: HTTP200,579 cards in each Library, two new download links once, complete EN/AR summaries and localized CC BY4.0 labels, Arabic RTL; all five earlier batch downloads retained. Unchanged original PDFs publicly retrieved and SHA256/page/byte matched. **Two additional files /44pages /14,755,662bytes; cumulative seven of eight batch PDFs archived, zero new records.**

Pluriversal Pasts remains source-linked pending item-specific rights scope for reused illustrations. No permission invented or outreach sent. No user download needed. Earlier Suakin/flood holds superseded by recorded publisher-policy and browser-retrieval evidence. Articles, cover approvals, release cadence and automation preserved. Full receipt: docs/pdf-continuation-publication-2026-11-22.json.

**العربية:** تحقق النشر الحي لملفي سواكن والفيضانات وملخصيهما وروابط التنزيل باللغتين، مع بقاء الملفات الخمسة السابقة. أُرشف سبعة من ثمانية ملفات، والفهرس٥٧٩ سجلاً. بقيت ماضيات متعددة معلقة لحقوق الرسوم، دون تغيير المقالات أو طلب تنزيلات من المستخدم.


## 22 November 2026 — Pluriversal Pasts: Cambridge illustration clarification requested

Owner explicitly instructed contacting Cambridge about the remaining illustration-rights hold. One email sent **22November2026 10:42:20 America/Chicago (CST) /16:42:20UTC**, to permissions@cambridge.org, cc openaccess@cambridge.org, both verified official contacts. Sent message read back; recipients/subject/body and SENT label confirmed. Request identifies DOI10.1017/S0959774326100742 and all seven illustrations, asking whether CC BY4.0 covers redistribution of the unchanged complete English version-of-record PDF in Kandaka's public Library, including a website with advertising/bookstore promotions. Asked for figure-specific exclusions, rights holders and conditions if separate clearance is needed. No PDF attachment, standalone illustration reuse, paper translation, fee commitment or author outreach.

**Status: AWAITING CLARIFICATION; NO PERMISSION OR DELIVERY/REPLY CLAIM.** Official-source link retained; no PDF stored or download field added. Sending/acknowledgement/silence is not permission. Evaluate any answer before archiving. Private exact Gmail receipt kept locally, not published. [Request and verification record](docs/pluriversal-cambridge-rights-request-2026-11-22.md). No automation or reply-monitoring job created. Catalog579; original batch seven of eight archived. No article, cover, editorial approval, cadence or other correspondence changed. This one-message authorization supersedes earlier no-outreach notes only for this enquiry.

**العربية:** أُرسل طلب توضيح حقوق الرسوم إلى كامبريدج بتوجيه صريح من المستخدم، وتحقق من البريد المرسل. يبقى الملف معلقاً بانتظار جواب واضح؛ لا يُعد الإرسال أو السكوت إذناً. لا تغيير في الفهرس أو المقالات أو المواعيد.


## 22 November 2026 — Three bilingual Library source links

Added experimental archaeology of Neolithic rhyolite tools, a Sudanese manuscript digitization case study, and a Port Sudan rainwater harvesting siting study. The current production baseline was 579 records in each language, superseding the 567 recorded in the referenced chat. The new catalogue contains 582 records. See the [acquisition log](docs/library-acquisition-2026-11-22-source-links.md) for citations, deduplication and review scope. Production verification follows the GitHub push.

**العربية:** أضيفت ثلاثة سجلات ثنائية اللغة عن أدوات العصر الحجري الحديث ورقمنة المخطوطات السودانية وحصاد مياه الأمطار في بورتسودان، فأصبح الفهرس ٥٨٢ سجلاً، وجميع الإضافات روابط للمقالات الأصلية.


### Production verification

GitHub release `4fb604393dd377bc14def7d1b4386fe521d1bc65` was published by Netlify production deploy `6b031c0035e1c48cfef12810` on 22 November 2026 at 10:45:58 CST (`2026-11-22T16:45:58.359Z`). Direct checks of the English and Arabic production pages returned HTTP 200. Each displays 582 documents and contains 582 Library cards. Each new original article link appears once with its complete localized title and description. Arabic is rendered right to left. [Verification receipt](docs/library-acquisition-2026-11-22-source-links-live.json).

**العربية:** تحقق النشر على الموقع، وظهر العدد ٥٨٢ في كل من صفحتي المكتبة. وتحققت العناوين والأوصاف المترجمة وروابط المقالات الأصلية واتجاه النص العربي.


## 22 November 2026 — Atbai, Port Sudan and Gedaref Library research

Added original research on Atbai burial archaeology, Port Sudan soil salinity and infrastructure, and land cover in Gedaref. Both production pages had 582 records before this batch. The new catalogue contains 585 records. See the [acquisition log](docs/library-acquisition-2026-11-22-research-batch.md) for citations, deduplication and review scope. Production verification follows the GitHub push.

**العربية:** أضيفت ثلاثة سجلات ثنائية اللغة عن مدافن العتباي وملوحة التربة في بورتسودان وتغيّر الغطاء الأرضي في القضارف، فأصبح الفهرس ٥٨٥ سجلاً، وجميع الإضافات روابط للمقالات الأصلية.


### Production verification

GitHub release `db97583e99a6b50260d96fc24d77c9e99d86ec80` was published by Netlify production deploy `6b0342ada6efc0655f639436` on 22 November 2026 at 13:30:57 CST (`2026-11-22T19:30:57.419Z`). Direct checks of the English and Arabic production pages returned HTTP 200. Each displays 585 documents and contains 585 Library cards. Each new original article link appears once with its complete localized title and description. Arabic is rendered right to left. [Verification receipt](docs/library-acquisition-2026-11-22-research-batch-live.json).

**العربية:** تحقق النشر على الموقع، وظهر العدد ٥٨٥ في كل من صفحتي المكتبة. وتحققت العناوين والأوصاف المترجمة وروابط المقالات الأصلية واتجاه النص العربي.


## 22 November 2026 — Library continuation while Cambridge is pending

Owner authorized next verified Library sources, bilingual summaries and licensed PDF archives. Added three nonduplicate records: Sudan concrete alternatives (Elshaikh/Mahmoud, 27 October 2026); Gum Arabic Belt monitoring (Mohammed/Ahmed/Musa, 18 September 2026, accepted Article in Press); compressed stabilized earth blocks (Ahmed et al., 25 February 2025, older work newly cataloged). Catalog 588 → 591. English/Arabic summaries distinguish methods, coverage, interpretation and limitations. Selected full-text review, not a claim to have audited all references or replicated findings.

Two unchanged CC BY 4.0 PDFs archived: concrete 27 pages /3,064,452 bytes; gum-belt accepted version16 pages /5,626,963 bytes. All credits screened, public originals downloaded byte-for-byte and SHA256 verified before catalog insertion. Earth-block article linked only: publisher CC BY3.0 confirmed but downstream scope of attributed guide graphics/table unresolved; no permission presumed. Three DOIs/titles absent from actual live catalog, read-only active Calibre metadata and central CATALOG. Personal-library content search found only tangential gum value-chain context; no unverified book quotation used. Cambridge Pluriversal Pasts correspondence remains pending; no resend or mirrored PDF. No article/editorial/automation changes.

Evidence: [acquisition](docs/library-next-2026-11-22.md), [PDF manifest](docs/library-next-2026-11-22-manifest.json), [checks](docs/library-next-2026-11-22-checks.json). Production verification to be recorded after deployment.

**العربية:** أُضيفت ثلاثة مصادر بملخصات عربية وإنجليزية، وأُرشف أصلان مرخّصان عن الخرسانة وحزام الصمغ العربي، مع تمييز النسخة المقبولة المبكرة. بقي بحث كتل التربة رابطاً إلى الناشر لحين اتضاح حقوق المواد المعاد استخدامها، وبقي طلب كامبريدج معلقاً.


## 22 November 2026 — Three Library additions VERIFIED LIVE

Release 4f1a0942149fcf0dc04510a8659fd48f72135c39; matching ready Netlify 6b034423a6efc0655f63bf86; published 2026-11-22T13:37:08.560000-06:00 America/Chicago (CST). Independent production checks: HTTP200 and591 cards in each language; all three complete localized summaries; two new CC BY4.0 download links each once; earth-block publisher link; Arabic RTL and localized download labels. Two unchanged public originals:43pages /8,691,415bytes, exact SHA256/page/byte matches. Three new records added to latest588-record catalog, preserving concurrent updates. Original582 baseline was superseded by other Library work before this release.

Earth-block source only pending reused-guide graphics/table rights; Pluriversal Pasts remains pending Cambridge reply. No additional outreach, no implied permission. No user download needed. No article/editorial/automation changes. Exact receipt: docs/library-next-2026-11-22-publication.json.

**العربية:** تحقق النشر الحي لثلاثة ملخصات باللغتين ورابطي تنزيل مرخّصين. الفهرس٥٩١ سجلاً بعد حفظ الإضافات المتزامنة. بقي بحث كتل التربة رابطاً فقط، وبقي طلب كامبريدج معلقاً.


## 22 November 2026 — Next Library sources: agrivoltaic review and water-energy scenarios

Owner authorized continued Library intake, English/Arabic summaries and lawful PDF archives. Added two nonduplicate verified source-linked records: Altyeb Ali Abaker Omer's FAWEN agrivoltaic review (19March2026, DOI10.3389/fpos.2026.1758795), and Basheer/Elnour/Pérez/Liao/Siddig/Ringler's integrated hydropower-irrigation climate assessment (October2026 issue, DOI10.1016/j.jhydrol.2026.136135).591→593 records. Summaries distinguish international review benchmarks and conditional model scenarios from observed Sudanese project outcomes. Agrivoltaic full-text selected sections reviewed; water-energy metadata/abstract only, explicitly labelled. No article work.

**Zero new public PDFs in this batch.** Agrivoltaic article is CC BY4.0, but graphical abstract credits Canva permission whose downstream scope was not verified; source-linked precautionary hold. Water-energy licence listed CC BY4.0 by CGSpace/IFPRI, but no original attached at repository and publisher access blocked; no unseen PDF/credit clearance claimed. No Cloudflare mutation, format-map or inventory change. Original22-page review retained as private research cache only. Existing588+3 records preserved. Cambridge Pluriversal Pasts still pending; no repeated outreach or permission implied.

Live catalog, central CATALOG and active Calibre read-only DOI/title checks found no duplicate. Book content search consulted for context only, no quotations or page claims imported. Previously cataloged digital-heritage paper skipped as duplicate. Wadi Aribo university paper left as later candidate after direct source403; no metadata-only third addition invented. [Evidence and bilingual summaries](docs/library-followup-2026-11-22.md), [checks](docs/library-followup-2026-11-22-checks.json). Production receipt to follow after deployment.

**العربية:** أضيف مصدران بملخصين عربي وإنجليزي، مع تمييز المراجعة والمحاكاة عن النتائج الميدانية. لم تُضف ملفات عامة: حقوق مادة كانفا لم تتضح، وأصل البحث الآخر غير متاح للتحقق. يبقى طلب كامبريدج معلقاً دون تغيير المقالات.


## 22 November 2026 — Agrivoltaic and water-energy Library records VERIFIED LIVE

Release 16edeb7bc936a0c6b4acdedf809200585d60875d; matching ready Netlify 6b036b29b531788a80757b3c, published 2026-11-22T16:23:40.139000-06:00 America/Chicago (CST). Independently fetched production pages returned HTTP200 and593 cards each, with both complete localized descriptions and exact original source links; Arabic RTL confirmed. Two new bibliographic records, zero new public PDFs; all591 earlier records preserved. Agrivoltaic Canva scope and water-energy original-PDF retrieval remain open; Cambridge pending, no inferred permissions or new correspondence. No article/editorial/automation changes. Receipt: docs/library-followup-2026-11-22-publication.json.

**العربية:** تحقق النشر الحي للمصدرين وملخصيهما وروابطهما بالعربية والإنجليزية؛ الفهرس٥٩٣ سجلاً. لم تُضف ملفات عامة لعدم اكتمال حقوق المادة المعاد استخدامها أو التحقق من الأصل.


## 22 November 2026 — Digital payments bilingual review shown

Owner requested full next article and images before approval. Full EN/AR payments drafts shown in chat with historical Omdurman2009 Petr Adam Dohnálek photograph, CC BY-SA3.0CZ, and original bilingual service-standards graphics. Market photograph does not prove digital usage. World Bank summary paragraph moved into evidence section; Arabic typo corrected. NOT APPROVED; existing publication automation must hold this item. Current provider complaint procedures remain a final check; no provider interviewed or service tested.


## 28 November 2026 — Approved trade release prepared

Owner explicitly requested proceeding with final checks and publication of the individually approved trade feature. Exact reviewed EN/AR narrative and three approved image hashes preserved. Only draft flags and article dates changed. Pinned Hugo 0.160.0 production build passed (1390 EN / 4436 AR pages, 13.890 seconds); cover audit passed 5016 Markdown files. Both rendered editions passed cover/graphic uniqueness, five reference anchors, language links and Arabic RTL checks; payments remains excluded. CBOS half-year preliminary totals and C&F/FOB/shared-Comtrade methodology, UN bilateral-asymmetry guidance, GFI historical scope and Commons photo provenance rechecked. Latest substantive article release remains hair on 22 November; minimum48h gate satisfied. Publication/deployment remains pending verification.

Payments remains individually approved but must wait at least48h after actual verified trade release and any later substantive article release. Existing cadence task was not exposed by this session's automation lookup; no duplicate created. Other commissioned features retain approval holds.

أُكمل فحص مقال التجارة المعتمد باللغتين مع حفظ النصوص والصور المعتمدة. نجح البناء وفحص النسختين والمراجع. لا يثبت هذا التحضير النشر الحي؛ ينتظر مقال المدفوعات٤٨ساعة على الأقل بعد النشر الفعلي والتحقق منه.


## 28 November 2026 — Trade feature VERIFIED LIVE, English and Arabic

Published approved What Sudan’s Trade Figures Don’t Tell Us / ما الذي لا تخبرنا به أرقام تجارة السودان؟. Release a4f203dc49e4bad0e221eed0bdb65ecf5413ab3e; matching ready Netlify deployment6b0b20129729cc8ed41312f0, error null. Actual publication2026-11-28T18:41:26.048Z /28November2026 12:41:26.048CST. Independent checks: HTTP200 both complete articles; full rendered text exactly matches checked normal production build (9635EN/7182AR normalized characters); five reference anchors each, language links, Arabic RTL, approved cover once and localized diagram once per article. All three public asset bytes/SHA256 match approved originals. Both homepages and Development listings show article. Approved narrative bodies preserved.

English: https://kandaka.com/development/sudan-trade-figures/
Arabic: https://kandaka.com/ar/development/sudan-trade-figures/

Digital payments remains approved and draft-protected. Earliest eligible release2026-11-30T18:41:26.048Z /30November2026 12:41:26.048CST, subject to final checks and48h after any later substantive article release. This is an eligibility gate, not confirmation of an active automatic job. Existing cadence task was not exposed through this session's available automation lookup; no duplicate created. Next editorial action: final refresh of approved payments package and gated release. Innovation, Wad Ban Naqa and hotels still require individual review/approval. Evidence docs/trade-release-2026-11-28.json.

نُشر مقال التجارة المعتمد باللغتين وتحقق تطابق النصين والصور مع البناء المفحوص، وظهوره في صفحتي البداية وقسمي التنمية. أقرب وقت مسموح لمقال المدفوعات هو٣٠نوفمبر الساعة١٢:٤١:٢٦ظهراً بتوقيت شيكاغو، بعد الفحص النهائي ومراعاة أي إصدار لاحق. هذا حد زمني لا إثبات لوجود مهمة نشر تلقائية.

## 28 November 2026 — Innovation cover selection

The owner selected the private Leonardo rocket variant for the Innovation article. The illustration shows the engineer holding a miniature civilian satellite launcher against the Nile backdrop. This selection is for the cover. The bilingual manuscripts remain pending individual publication approval.

[Selected Leonardo cover](https://app.leonardo.ai/generation/image/replace-miniature-airplane-woman-s-hands-sleek-9edfb7a1-f47b-4737-90a9-3049d0f045c6)

## 28 November 2026 — Innovation article approved for publication

After confirming the rocket cover, the owner said to go ahead in response to the outstanding publication approval for the English and Arabic Innovation drafts. Approval applies to the reviewed bilingual texts and selected Leonardo cover. Obtain the exact approved image and verify the bilingual release package. Release Innovation in sequence, at least 48 hours after the verified Digital Payments publication and any later substantive article release. Digital Payments is currently queued for 30 November at 12:42 p.m. Houston time. Wad Ban Naqa and Historic Hotels remain pending individual approval.


## 30 November 2026 — Two approved source-linked Library additions

Owner approved the two recommendations from the weekly review: IFPRI Sudan SSP Policy Note 13 (August2026; handle10568/184964) and World Bank appraisal PIDIA01647/P514272 (prepared7November2026). Added complete English/Arabic titles, authors, original summaries and source links. Catalogue593→595; existing593 entries preserved. No new PDFs or media stored. Selected source sections reviewed, not full-source or impact audit. Institutional overview is not independent evaluation; appraisal document is not evidence of approval, disbursement or results. November23 recommendations remain outside this specific two-item authorization. No article bodies, draft flags, approvals or schedules changed. Local preparation only until deployment and both language pages are independently verified.

أُضيف المصدران المعتمدان بملخصات وعناوين وأسماء مؤلفين وروابط أصلية باللغتين، مع حفظ السجلات السابقة. العدد المعدّ٥٩٥؛ لم تُرفع ملفات أو تُنشر مقالات. يميّز الفهرس العرض المؤسسي ووثيقة المشروع المقترح عن نتائج التنفيذ. يُسجّل التحقق من النشر الحي بصورة مستقلة.


## 30 November 2026 — Two Library records VERIFIED LIVE

IFPRI Policy Note13 and World Bank PIDIA01647/P514272 published as source-linked bilingual records. Release7da778b43b2431d8e56db73d7e70cb07e3c78d03; matching successful Netlify6b0da75d5b2d29ea3c989493; actual publication2026-11-30T16:43:40.560Z /10:43:40.560CST. Independently fetched https://kandaka.com/library/ and https://kandaka.com/ar/library/:595 cards each, both new localized titles/authors/descriptions match catalogue exactly, original-source links present once per new record. Existing593 records preserved; no PDFs uploaded or article approvals/schedules changed. Local cover audit and normal production build passed; rendered and live bilingual checks passed. Evidence docs/library-two-sources-2026-11-30-live.json.

نُشر المصدران المعتمدان وتحققنا من صفحتي المكتبة الحيتين:٥٩٥ سجلاً في كل لغة، مع تطابق العناوين والمؤلفين والملخصات وروابط المصادر. لم تُرفع ملفات PDF ولم تتغير المقالات أو جداولها.

## 30 November 2026 — Payments schedule corrected by owner request

Owner requested correction of the existing schedule so the approved English and Arabic Digital Payments article publishes today after the 48-hour gate, with notification after both live pages are independently verified. Updated existing heartbeat kandaka-approved-bilingual-publication-cadence through the app tool; confirmed ACTIVE and daily eligibility check at 18:42 UTC /12:42 p.m. Chicago CST. Daily checking does NOT authorize daily releases: minimum 48 hours between actual successful article publications remains mandatory. No duplicate automation or changes to other schedules. Absolute payments gate remains 2026-11-30T18:41:27Z, based on verified trade release 2026-11-28T18:41:26.048Z. Build/deployment completion will be later than the trigger; trigger is not evidence of publication.

Latest main checked at 4a1e395. Both protected draft hashes and all three approved image hashes match docs/payments-approval-preflight-2026-11-22.md exactly. No prose, images, dates or draft flags changed. Release runner must refresh primary sources, perform normal production/cover checks and independently verify matching deployment, full EN/AR pages and images before reporting live. Library deployment on30November does not reset the article interval. Innovation follows at least48h after actual payments publication; remaining individual approval boundaries unchanged.

صُحح موعد مهمة النشر القائمة لفحص الأهلية الساعة١٢:٤٢ظهراً بتوقيت شيكاغو اليوم، مع الإبقاء على فاصل٤٨ساعة على الأقل بين النشرات الفعلية. النصان والصور مطابقون للحزمة المعتمدة؛ ما زالا مسودتين محميتين حتى موعد النشر والفحص النهائي. لا يُعد تشغيل المهمة أو حفظ التعديل دليلاً على النشر؛ يأتي الإشعار بعد التحقق من الصفحتين الحيتين.


## 30 November 2026 — Approved Innovation cover retrieved

Exact private Leonardo rocket variant downloaded with no privacy change. JPEG 1344 × 768, SHA256 c34e69cb95369bb9cf6c8d0733095e113921a6cff9cb1f04c2ecc63e8adadde9. Saved private review asset kandaka-innovation-approved.jpg, Library file libfile_fde3_f-8d74b9473b74819191f14666195a43d3_27853035c06481919f142d602ee9cb3e. Caption for release: AI-generated editorial illustration created with Leonardo.Ai. Alt text: Sudanese engineer holding a miniature civilian satellite launch rocket with the Nile in the background. Arabic caption: رسم تحريري مولّد بالذكاء الاصطناعي باستخدام Leonardo.Ai. Arabic alt text: مهندسة سودانية تحمل نموذجاً مصغراً لصاروخ إطلاق أقمار صناعية مدني، ويظهر النيل في الخلفية. Both Payments routes returned 404 before their scheduled attempt. Innovation remains queued for 2 December at 1:30 p.m. Houston time, contingent on the verified 48-hour gate and release checks.

## 30 November 2026 — Digital Payments verified live in English and Arabic

Published the individually approved **When a Transfer Fails: Making Digital Payments Work in Sudan** in the existing Git-to-Netlify production workflow. Release commit `ca21a99761a2a0e475a99438058b9377f0e7f106` changed only the date and draft flag of each approved article. Netlify deployment `6b0dc4936a9a8fb277ba9aaf` is ready and matched that commit on production `main`. Actual publication was 2026-11-30T18:47:57.024Z (30 November, 12:47:57.024 p.m. CST), 48 hours, 6 minutes and 30.976 seconds after the verified trade release. Later news, image and Library deployments contained no substantive article release. Both Payments routes returned 404 immediately before the guarded main update.

- [English](https://kandaka.com/development/sudan-digital-payments/)
- [العربية](https://kandaka.com/ar/development/sudan-digital-payments/)
- [Production deployment](https://app.netlify.com/sites/7b3b219d-135d-4dc8-a000-0d041eca1e08/deploys/6b0dc4936a9a8fb277ba9aaf)

The two protected drafts matched the approved SHA-256 values when normalized to CRLF for hashing. All three stored images matched their approved SHA-256 values directly. Production build passed with pinned Hugo 0.160.0 (1,409 EN pages and 4,518 AR pages), and the cover audit passed across 5,109 Markdown files. Primary-source refresh confirmed the scope of UNDP's 152 interviews, the World Bank's 2021 baseline and the FY2026 STARS summary, and the bank's published complaint channel. The reported national instant-payments rollout remains a plan and does not alter the article's claims. The approved prose and imagery were preserved. [UNDP](https://www.undp.org/sudan/publications/digital-financial-literacy-sudan) · [World Bank 2021](https://documents1.worldbank.org/curated/en/251051616767309548/pdf/Sudan-Reengagement-and-Reform-Development-Policy-Financing-Project.pdf) · [World Bank STARS FY2026](https://documents1.worldbank.org/curated/en/099346011052631617/pdf/IDU-014db926-ab10-4468-928f-82179522ff2e.pdf) · [Bank of Khartoum](https://bankofkhartoum.com/sudan/digital/mubasher-call-center) · [Central Bank tender](https://cbos.gov.sd/ar/node/24597)

Live checks completed by 2026-11-30T18:48:42Z at both the public domain and the immutable deployment URL. Both articles returned HTTP 200 and their complete rendered bodies and markup matched the production build (7,303 normalized EN characters and 5,566 AR). Each edition had one approved cover, one approved localized graphic, four working reference anchors, the canonical URL and reciprocal language links. All seven distinct editorial link targets returned HTTP 200. English displayed LTR and Arabic RTL. The three public image files matched the approved bytes. Both editions appeared on their respective homepage, Development and All Articles listings.

**Next editorial status.** Innovation is individually approved and remains pending its own gated release and verification. The earliest time is 2026-12-02T18:47:57.024Z (2 December, 12:47:57.024 p.m. CST), subject to any later substantive release. The previously recorded 2 December, 1:30 p.m. plan remains conditional. Wad Ban Naqa and Historic Hotels still await individual approval.

نُشر مقال المدفوعات الرقمية المعتمد باللغتين في ٣٠ نوفمبر ٢٠٢٦ الساعة ١٢:٤٧:٥٧ ظهراً بتوقيت شيكاغو. تطابق النصان والصور الثلاث مع الحزمة المعتمدة، وتحققنا من المراجع والربط بين اللغتين واتجاه العربية وظهور المقال في قوائم الموقع. مقال الابتكار معتمد وينتظر فحصه وموعده المؤهل بعد ٤٨ ساعة على الأقل. ويظل ود بانقا والفنادق التاريخية بانتظار اعتماد مستقل.

## 30 November 2026 — Wad Ban Naqa revised bilingual review

Owner requested discovery-specific research and verified images before approval. Both review manuscripts and HTML pages now incorporate palace-attribution evidence, temple entrances and alterations, and stratified pottery evidence from four primary research publications, with separate museum-object corroboration. Sources and actual reading coverage: docs/wad-ban-naqa-research-review-2026-11-30.md. Three retrieved and visually checked reusable images (two 2023 Berlin stand photographs, CC0; one public-domain historical site illustration) have complete bilingual captions, credits, source/rights links, alt text and recorded hashes. Modern excavation photograph remains source-linked only because reuse permission is unconfirmed. Both review pages render three images, five references and correct EN/AR directions. Status REVISED DRAFT AWAITING OWNER REVIEW, NOT APPROVED. No production files, article flags, release dates or schedules changed; no deployment or live publication claimed. Current review supersedes the initial missing-photo placeholder only for Wad Ban Naqa.

نُقحت مسودتا ود بانقا باللغتين بإضافة شواهد محددة من تقارير الحفريات ودراسة الفخار، وفُحصت ثلاث صور ورسوم قابلة لإعادة الاستخدام مع تعليقات ومصادر وحقوق باللغتين. تُعرض النسختان والصور على صاحب الموقع للمراجعة؛ المقال غير معتمد ولم يُنشر، ولم يتغير جدول النشر.

## 30 November 2026 — Wad Ban Naqa individually APPROVED for bilingual publication

Owner explicitly approved the full revised English/Arabic article and all three displayed images, requesting release two days after the preceding article. This supersedes the earlier Wad review-only hold. Exact package: docs/wad-ban-naqa-approval-preflight-2026-11-30.json; protected content/history/wad-ban-naqa.en.md and .ar.md. Cover is the full Berlin stand photograph (02); inline images are its carved detail (03) and the public-domain historical site illustration. Preserve all localized credits, dates, alt text and source/rights links. Do not add the uncleared modern excavation photograph. Narrative preserved; only formatting, reference anchors and 'this draft' to 'this article' changed for publication.

Order remains Innovation THEN Wad Ban Naqa. Innovation is planned 2 December 2026 at 1:30 p.m. America/Chicago, subject to final checks and at least 48h after actual Payments release (30 November 18:47:57.024 UTC). Wad conditional target is 4 December around 1:30 p.m. Chicago, but NEVER earlier than 48h after Innovation's actual successful independently verified publication. Shift later if necessary, no skipping/batching. Historic Hotels remains unapproved. Existing cadence automation updated, not duplicated: active daily eligibility check at 19:30 UTC /1:30 p.m. CST; daily checks do not authorize daily releases. Supersedes older trigger/approval statements only as described. Both drafts stay protected until eligible. This is approval/preparation, not live publication.

أُقر المقال المنقح كاملاً باللغتين والصور الثلاث في ٣٠ نوفمبر. يأتي ود بانقا بعد مقال الابتكار بفاصل لا يقل عن ٤٨ ساعة من نشره الفعلي المتحقق منه. الموعد التخطيطي ٤ ديسمبر نحو الواحدة والنصف ظهراً بتوقيت شيكاغو، ويتأخر إذا تأخر المقال السابق. المسودتان محميتان حتى الأهلية؛ الفنادق التاريخية ما زالت غير معتمدة.

Wad preflight completion: normal Hugo 0.160.0 production build passed (1,403 EN /4,483 AR pages), with Wad excluded as draft. Separate pair-only production-template check passed with three approved images and five references in each language, and all 21 reviewed paragraphs/headings preserved. Cover audit passed (5,071 Markdown files); source refresh returned HTTP200 for all five references. Preparation package commit 0d7f5f6 pushed; no live publication. Release-time source/build/live checks still required after the schedule gate.



## 30 November 2026 — Historic hotels expanded bilingual review, NOT APPROVED

Owner requested deeper regional research, verified photos and full EN/AR review before publication. Revised docs/five-series-review/hotels.{en,ar}.{txt,html} now covers Grand Hotel1906/1909, Wadi Halfa railway hotel photos, Port Sudan Red Sea railway-strike recollection and Olympia Park1977 hospitality, Atbara/Kosti rest houses, Erkowit seasonal camp, Sennar rest house and Acropole. Eight source references; six proposed matched bilingual images. See docs/hotels-expanded-review-2026-11-30.md and image ledger.

Grand Hotel faces Blue Nile/Nile Avenue, not the actual Al-Mogran confluence.1906 image found; two initially suspected river photos proved pool views and were rejected as river evidence. Exact remembered two Nile views not identified.1956 confluence-area image explicitly contextual, not from hotel. LOC image server accessible; some catalogue pages403, metadata corroborated with collection reproductions. Original1949almanac pp118–119 visually read.

Local bilingual desktop/mobile preview checks passed: six images load, all localized alt/captions, Arabic RTL, no overflow. Draft/owner-review status only, no production content, release date, deployment or schedule change. Other queued article approvals unchanged.

وُسعت مسودة الفنادق باللغتين لتشمل قصصاً موثقة من بورتسودان ووادي حلفا، مع التمييز بين الفنادق والاستراحات والمخيم الموسمي. أضيفت ست صور مقترحة ببيانات عربية وإنجليزية وثمانية مراجع. الفندق الكبير على النيل الأزرق وليس عند نقطة التقاء النيلين نفسها. عُثر على صورة١٩٠٦، ولم تُحدد صورتا النيل اللتان يتذكرهما صاحب الموقع. الحالة مراجعة فقط، ولم يُنشر المقال أو تتغير الموافقات والمواعيد الأخرى.


## 30 November 2026 — Historic Hotels individually APPROVED, after Wad Ban Naqa

Owner explicitly approved the displayed full revised English/Arabic article and all SIX photographs, requesting final checks and publication two days after Wad Ban Naqa. Supersedes all older Hotels review-only holds. Exact protected pair: content/history/sudan-historic-hotels.{en,ar}.md. Approval/hash/rights/render record: docs/hotels-approval-preflight-2026-11-30.json; research: docs/hotels-expanded-review-2026-11-30.md.1906Grand Hotel is the single cover; later facade, pool courtyard,1956confluence boats, Halfa garden and aerial images are inline. Preserve exact bytes and complete bilingual credits/alt/date limitations. Approved narrative unchanged; review labels removed, headings/footnotes formatted, Arabic reference labels translated, same obituary linked to accessible publisher repository.

Order Innovation → Wad Ban Naqa → Historic Hotels. Conditional target6December2026 around13:30 America/Chicago CST, only if Wad is verified live on4December and >=48h have passed since actual successful release (and any later article release). Shift later if predecessor delayed; no early release or batching. Existing active daily19:30UTC eligibility automation updated through app tool, no duplicate. Release runner must check actual deployment timestamps independently of planned dates. Draft:true stays until eligible; preparation is not publication. Notify with both live links only after independent full-body/image/deployment verification.

اعتمد صاحب الموقع المقال كاملاً باللغتين والصور الست في٣٠نوفمبر. يأتي بعد ود بانقا بفاصل لا يقل عن٤٨ساعة من النشر الفعلي المتحقق منه. الموعد التخطيطي٦ديسمبر نحو١:٣٠ظهراً بتوقيت شيكاغو، ويتأخر إذا تأخر المقال السابق. النصان محميان من النشر المبكر، وحُدث الجدول القائم دون إنشاء جدول مكرر. لا تشمل هذه الموافقة أي مقالات أخرى.

Final preparation complete: normal Hugo0.160.0 production build PASSED (1403EN/4483AR); both protected Hotels routes excluded. Cover audit5073files passed. Pair-only rendering passed with6approved editorial images and8references in each language. Package c819329 pushed with skip-netlify; no deployment or live publication. Both physical-byte and LF-normalized draft hashes recorded for release comparison. Existing cadence ACTIVE, target6December conditional on verified Wad+48h.


## 1 December 2026 — Kush in digital games: user-proposed article research

User remembers a digital game possibly called Kush and asks whether it can support an article. Exact identification UNCONFIRMED. Primary-source candidates:0 A.D. (Wildfire Games), playable Kushites introduced in Alpha23, https://play0ad.com/new-release-0-a-d-alpha-23-ken-wood/ and design record https://docs.wildfiregames.com/design/gameplay/civs/kushites.html ; Old World: Pharaohs of the Nile (Mohawk Games/Hooded Horse), playable Kush, https://store.steampowered.com/app/2587410/ . Neither is a standalone game titled Kush. Sankofa Studios Prince Shabaka of Kerma promotional page is a separate unverified lead, not proof of released game or historical accuracy.

Proposed bilingual angle: Playing Kush: How Video Games Reimagine Sudan’s Ancient Kingdom / كوش في ألعاب الفيديو: كيف يُعاد تخيّل مملكة السودان القديمة؟ Research only, no draft/publication approval or schedule change. First confirm user's intended game; then distinguish gameplay/faction design from archaeology, inspect actual gameplay/official press images, verify image terms, and explore creative-industry relevance without unsupported sales/jobs claims. No gameplay tested or developers contacted.

### Expanded owner brief — 1 December 2026: games, cultural agency and development

Expand the proposed bilingual article beyond Kush representation: investigate Sudan-based developers and Sudanese diaspora developers separately; explain gameplay in a short accessible box; examine cultural agency, inclusive national identity/national pride, economic opportunity, education, arts, illustration, animation, film, music, voice acting, translation, heritage interpretation and transferable software skills. Distinguish plausible spillovers from measured outcomes. No invented Sudan game-industry GDP, employment, revenue or multiplier estimates; consumer spending is not domestic value added. Address electricity/connectivity, devices, payment access, funding, training, distribution, IP ownership and platform dependence. Discuss diverse Sudanese histories rather than treating Kush as the only national identity.

Initial primary-source leads: UNICEF Sudan Can't Wait to Learn https://www.unicef.org/sudan/stories/sudan-cant-wait-learn (historical programme partnership including Ahfad University; not proof of a wholly Sudanese commercial game); GW Studios https://gwstudio-s.com/en/our-news/ (studio account of Battle of Khartoum equipment/data loss; current operating/release status unconfirmed, page fetch failed); Raji/Nodding Heads India https://www.rajithegame.com/ and studio anniversary https://www.youtube.com/watch?v=XffAe_ewADw (self-reported >2 million players, not sales); Coffee Talk/Toge Productions Indonesia https://www.togeproductions.com/ (developer/publisher and game-fund ecosystem; verify impact figures); Aurion/Kiro'o Games Cameroon (candidate, primary-site access unresolved). Never Alone/Cook Inlet Tribal Council may serve as explicitly separate Indigenous co-creation/education comparison, not a developing-country example: https://citci.org/citcs-never-alone-video-game-receives-prestigious-peabody-award/ . Assess actual outcomes and commercial difficulties as well as recognition.

Visual plan: real game screenshots and credited developer/artist material, not AI substitutes. 0 A.D. press page states screenshots/logos CC BY-SA 3.0, credit Wildfire Games: https://play0ad.com/es/press/ . Kush city image candidate https://play0ad.com/wp-content/uploads/2018/05/Kushcitycenter1-1.jpg and source record https://commons.wikimedia.org/wiki/File:0ad_Kush.jpg . Verify pixels, image-specific provenance and terms before website use. Include a Kush gameplay scene, clear game-versus-archaeology comparison, and comparative game imagery with permission/press terms; bilingual captions must label game art as game art. No assets downloaded or published in this step.

Owner requests these additions and strong images; this is an expanded research brief, not approval of a finished article or publication date. Exact remembered game still unidentified. Next: confirm intended title while independently researching Sudan developers, primary impact evidence, and image permissions; prepare full Arabic/English review draft before publication.

العنوان المقترح: من كوش إلى صناعة الألعاب: كيف يمكن للسودان أن يحكي قصصه ويطوّر مهاراته؟ يشمل البحث المطورين السودانيين والتعليم والفنون والسينما والهوية الوطنية والفرص الاقتصادية، مع الفصل بين النتائج المثبتة والإمكانات، ودون اختلاق تقديرات للناتج المحلي أو الوظائف. تُعرض المسودة والصور باللغتين للمراجعة قبل النشر.

### 1 December 2026 — Related owner idea: Sudanese animation production

Owner proposes a separate related article on developing an animation studio or government-subsidised animation for television, schools and eventually film. Preserve as IDEA/research only, no publication approval or schedule. Potential bilingual title: Building Sudan's Animation Industry / بناء صناعة الرسوم المتحركة في السودان. Examine independent studios, transparent public commissions/subsidies, educational production, local languages/stories, training, distribution, IP ownership, audience demand, sustainable budgets and editorial independence. Distinguish a viable small studio from a national subsidy programme; assess benefits and risks using documented comparable cases. Link to games through shared illustration, writing, sound, animation and production skills, without assuming automatic economic spillovers. Owner explicitly says continue the games article first; animation is a later separate article.

طلب صاحب الموقع فكرة مقال لاحق عن إنشاء استوديو سوداني للرسوم المتحركة أو دعم حكومي لإنتاج أعمال للتلفزيون والمدارس ثم السينما. تبقى فكرة للبحث والمراجعة وليست موافقة على النشر. الأولوية الحالية لاستكمال مقال الألعاب.

### Games review package — 1 December 2026

Owner requested full English/Arabic article and images in chat before publication. Research expanded with Ahmed Elnour's primary professional record of Khartoum game-development work, Raji founder interview, Toge prototype-fund terms, Kiro'o cross-media catalogue, and publisher-indexed Sudan education evaluation. Three actual 0 A.D. screenshots downloaded, visually inspected and CC BY-SA 3.0 reuse verified; proposed cover Kushcitycenter1.jpg. Local source/limitations/image record: docs/kush-games-review/REVIEW-STATUS.txt. Full bilingual review copy to be presented in chat. Status USER REVIEW, not approved or scheduled; no production files, commit or deployment in this preparation. No GDP estimates, completed Sudan studio release, original-game identification, hands-on gameplay or full evaluation reading claimed. Separate animation idea remains deferred.

### 1 December 2026 — Games article individually APPROVED

Owner approved displayed full English/Arabic games article and all three Wildfire screenshots, requesting final checks and publication. Supersedes preceding review-only status for this title. Protected pair content/development/sudan-kush-games-industry.{en,ar}.md; exact cover kush-games-city-wildfire.jpg; settlement and characters images inline. Read docs/kush-games-approved-2026-12-01.md and docs/kush-games-preflight-2026-12-01.json. Preserve full approved bodies, historical/game distinctions, evidence limits and localized credits/licences/alt. No material changes without owner direction.

Preserve two-day cadence and existing Innovation → Wad Ban Naqa → Historic Hotels sequence; append Games after Hotels, conditional 8 December around13:30CST only if prior actual verified release+48h allows it. No immediate publication on1December: Digital Payments released30November18:47:57.024UTC. No bypass or extra schedule. Existing cadence to be extended; preparation/commit not publication. Separate animation article remains idea only.

اعتمد صاحب الموقع مقال الألعاب كاملاً بالعربية والإنجليزية والصور الثلاث في١ديسمبر. يأتي بعد مقال الفنادق ضمن الفاصل القائم الذي لا يقل عن٤٨ساعة بين الإصدارات الفعلية. الموعد التخطيطي٨ديسمبر مع التأخير إذا تأخر السابق. النسختان محميتان حتى الأهلية؛ الموافقة لا تشمل فكرة مقال الرسوم المتحركة المنفصل.


Final preparation passed on 1 December: normal Hugo0.160.0 production build (1410EN/4505AR), cover audit5104files, protected pair excluded. Isolated pair render: seven sections, three approved images, localized alt/captions and reciprocal language links in both editions; Arabic RTL checked. Same reviewed image bytes/hashes. Existing cadence ACTIVE and extended after Hotels, conditional8December13:30CST and >=48h after prior actual release. No deployment or live publication.

## 1 December 2026 — Animation article commissioned for bilingual review

Owner requests animation-studio article next, English/Arabic, with examples and images, shown before publishing. Status DRAFT FOR REVIEW; no publication approval or queue slot. Examine viable small studio plus transparent public commissions/paid training/shared infrastructure rather than presuppose state-owned monopoly. TV/schools first, film after demonstrated delivery and finance. Case sources: Tartar Studio's own channel (historical self-description, current scale unverified); Tanzania Ubongo evaluation DOI10.3390/ijerph19105884 (411 children, associations in voluntary screenings, not randomized proof); Malaysia MDEC DCG (policy design, not causal success claim); Canada's NFB Hothouse (paid mentorship, not comparable Sudan budget); Blender/Sintel open production learning.

Proposed technical illustrations: two unmodified David Revoy Sintel concept artworks, CC BY4.0 per artist page, clearly foreign production examples, not Sudanese imagery or approved cover. No Tartar/Ubongo stills copied without permissions. User's Tony White reference-library text selectively consulted on timing/animatics; not full book reading or verified edition/page. Review package docs/animation-review-2026-12-01/. No website production changes or automation changes.

كُلّف إعداد مقال الرسوم المتحركة بالعربية والإنجليزية مع أمثلة وصور للمراجعة قبل النشر. لا موافقة على النشر ولا موعد. تُفصل مقترحات كنداكة عن النتائج المثبتة، وتُعرض صور الإنتاج الأجنبية بصفتها أمثلة تقنية لا صوراً سودانية.

### Animation individually APPROVED — 1 December 2026

Owner reviewed the full bilingual draft and two technical images and approved final checks, a Sudan-focused cover, and publication two days after Games. This supersedes all preceding animation review-only/IDEA labels. Protected pair content/development/sudan-animation-industry.{en,ar}.md; single original OpenAI Omdurman-inspired studio concept cover sudan-animation-studio-concept.png, explicitly disclosed as AI illustration, not an actual studio. Two unchanged David Revoy/Sintel technical examples retained with localized CC BY4.0/source credits and foreign-production descriptions. See docs/animation-approved-2026-12-01.md and docs/animation-preflight-2026-12-01.json for exact bodies/images and release gates.

Existing ACTIVE cadence extended, not duplicated: Innovation → Wad Ban Naqa → Historic Hotels → Games → Animation. Conditional animation target 10 December 2026 around13:30CST, always >=48h after Games' actual verified successful release and latest prior article. Delay successors if necessary. No early publication. Preparation is protected draft work, not deployment or live publication. Source checks preserve approved thesis and evidence limitations; no substantive findings added or claimed as revisions.

اعتمد صاحب الموقع النص الكامل بالعربية والإنجليزية والصورتين التقنيتين، وطلب غلافاً سودانياً والنشر بعد مقال الألعاب بيومين. أُضيف غلاف تخيلي مولّد بالذكاء الاصطناعي لاستوديو مستوحى من أم درمان، مع الإفصاح بالعربية والإنجليزية. الموعد التخطيطي ١٠ ديسمبر، بشرط مرور ٤٨ ساعة على النشر الفعلي المتحقق منه لمقال الألعاب. النسختان محميتان حتى الموعد، ولم تُنشرا بعد.

Animation preparation checks passed: normal production build1410EN/4505AR, cover audit5106files, protected routes excluded; isolated pair eight sections/three images/RTL/reciprocal links verified. Approved prose retained. Cadence extension ACTIVE. Commit is preparation only, not publication.


## 2 December 2026 — Innovation verified live in English and Arabic

Published the individually approved **Does Sudan Need a Ministry of Innovation—or Better Support for Inventors?** via a single guarded, non-forced update to `main`. Owner approval is recorded in `9026a86acfeabd25c4655487af5a45c4bc402db7`. Release commit `222f05efa970387f913233407e66ff42a6df07cd` matched Netlify production deploy `6b1071f43f2157852ff1a51f`. Netlify published the article at 2026-12-02T19:32:31.835Z (2 December, 1:32:31.835 p.m. CST). Digital Payments was live in both languages, and its actual production timestamp was 48 hours, 44 minutes and 34.811 seconds earlier. Review of intervening main changes and the production deployment sequence found no later substantive article release. Both Innovation routes returned HTTP 404 before the update.

- [English](https://kandaka.com/development/sudan-innovation-support/)
- [العربية](https://kandaka.com/ar/development/sudan-innovation-support/)
- [Netlify production receipt](https://app.netlify.com/sites/7b3b219d-135d-4dc8-a000-0d041eca1e08/deploys/6b1071f43f2157852ff1a51f)

Both live article bodies match the pinned Hugo 0.160.0 production build and the 17 reviewed paragraphs per language. The reviewed files in `docs/five-series-review` were preserved. The cover audit passed across 5,147 Markdown files. The public and immutable deployment URLs passed checks for the full texts, reciprocal language links, four linked references per language, LTR and RTL direction, and each locale’s homepage, Development and All Articles listings. All cited destinations returned HTTP 200. The live 1344 × 768 cover matched the approved private Leonardo export byte-for-byte (SHA-256 `c34e69cb95369bb9cf6c8d0733095e113921a6cff9cb1f04c2ecc63e8adadde9`). Its localized figcaption credits Leonardo.Ai and identifies it as an AI-generated editorial illustration. Each edition has localized alt text. The authorized original download had no privacy change.

**Next editorial status.** Wad Ban Naqa remains the next individually approved article in the queue. Its earliest eligible release is 2026-12-04T19:32:31.835Z (4 December, 1:32:31.835 p.m. CST), subject to any later substantive release and its own release checks. Keep the established order and recalculate downstream dates from verified publication times.

نُشر مقال الابتكار المعتمد باللغتين في ٢ ديسمبر ٢٠٢٦ عند الساعة ١:٣٢:٣١ بعد الظهر بتوقيت شيكاغو. تحققنا من النصين الكاملين والمراجع والربط بين اللغتين واتجاه العربية وظهور المقال في القوائم. تطابقت صورة الغلاف مع ملف ليوناردو المعتمد، ووُصفت باللغتين بأنها رسم تحريري مولّد بالذكاء الاصطناعي. ود بانقا هو التالي في ترتيب النشر، وأقرب وقت مؤهل له ٤ ديسمبر بعد الساعة ١:٣٢:٣١ ظهراً، رهناً بالفحوص وأي إصدار لاحق.

## 4 December 2026 — Wad Ban Naqa VERIFIED LIVE in both languages
Approved bilingual pair released unchanged apart from date/draft metadata, commit a96a581d1e1168317742240a89eefd34e61eeb1f; matching successful Netlify6b136baad867759351f55268. Actual publication2026-12-05T01:42:11.620Z /4December19:42:11.620CST, later than afternoon plan. Full public and immutable EN/AR bodies match checked Hugo production; single cover and two inline images match approved hashes, localized credits/alt and language links checked. Verified by01:43:14UTC. Cover audit5220files and normal build1445EN/4594AR passed; five primary references refreshed, no substantive body/research changes. Read docs/wad-ban-naqa-release-2026-12-04.md. Do not republish.
English https://kandaka.com/history/wad-ban-naqa/
Arabic https://kandaka.com/ar/history/wad-ban-naqa/
Next ONLY Historic Hotels, no earlier than2026-12-07T01:42:12Z /6December19:42:12CST, then Games and Animation each >=48h after prior actual verified release. Earlier afternoon targets are superseded by actual spacing. All remain individually approved; other drafts/ideas not authorized.
نُشر ود بانقا بالعربية والإنجليزية في٤ديسمبر الساعة٧:٤٢مساءً بتوقيت شيكاغو. تحقق النصان والصور الثلاث. التالي فنادق السودان التاريخية، بعد٤٨ساعة على الأقل من النشر الفعلي؛ لا يُعاد نشر ود بانقا.


## 5 December 2026 — Two Faras metalwork candidates, LOCAL OWNER REVIEW ONLY
Prepared pictured bilingual package docs/artwork-review-2026-12-05/REVIEW.html with proposed data/artworks.json and source-keyed artworks_ar.json in that review directory only. Met objects561742 (pair of bracelets or anklets) and561743 (pair of earrings), both Faras Cemetery1 Grave489,270BCE–320CE, makers unrecorded, copper alloy. Exact original Met public-domain photographs inspected; CC0, dimensions and hashes retained in receipt.json. Arabic titles explicitly editorial translations. No duplicate catalogue/source identity or photo-stream object accession found. Contemporary Sudan Art Archive checked; no blanket image republication permission established. Each candidate awaits owner visual approval under24October rule. No production data edits, commit, deployment or publication; homepage_since intentionally absent until approved actual release. Article queue, photo stream and automations unchanged.
أُعدت صورتان لحُلي مروية من فرس مع بيانات عربية وإنجليزية للمراجعة فقط. يلزم اعتماد كل عمل قبل النشر؛ لم تتغير المجموعة المنشورة أو مواعيد المقالات.

## 5 December 2026 — Faras jewellery individually APPROVED
Owner replied yes to the exact two pictured candidates and their English/Arabic descriptions. Met561742 and561743 approved for gallery and seven-day homepage display. Original unmodified images, CC0 and complete localized credits retained. Approval completed2026-12-05T16:19:31.802315Z; homepage_since records this real approved-release preparation time, hosted publication recorded separately. Production build and verification pending; no publication claim.


## VERIFIED LIVE — 5 December 2026
Release7c1bc6a1bb1e6fad96f50e9256341ccc8a1b5997 matches successful Netlify6b143c3eb13fbf20d69cd01f. Actual hosted publication2026-12-05T16:32:23.250Z /10:32:23CST. Independent verification completed 2026-12-05T16:33:15.288949+00:00. Both galleries and both homepages HTTP200; eight actual Chrome desktop/mobile checks passed full localized titles/maker/date/genre/descriptions/credits/rights/alt, visible uncropped loaded images, ArabicRTL and no horizontal overflow. Both live image SHA256 match approved originals. English desktop and Arabic mobile screenshots inspected. Internal review/rotation timestamps absent. Final normal build1445EN/4607AR passed. Gallery EN https://kandaka.com/images/#artwork-heading ; AR https://kandaka.com/ar/images/#artwork-heading . Two approved works now live and immediately homepage-visible under168h rule; no article release/approval/date or other automation changed.


## 5 December 2026 — November 21 Faras cup and beads approved for publication

The owner individually approved the exact November 21 review images and bilingual descriptions for Cup with geometric decoration (Met 552298, 13.125.37) and String of beads (Met 561733, 13.125.54). Release both to the English and Arabic galleries with the reviewed, unmodified Met Open Access images, full localized descriptions and credits. Both works qualify for the existing seven-day homepage feature. Approved release preparation and homepage eligibility timestamp: `2026-12-05T23:50:37.427432Z`. Hosted publication and verification are recorded separately.


## VERIFIED LIVE — Historic Hotels, 6 December 2026 (Chicago)
Release5b1672e30f157b2d1b80412b0b00d29e794c39d9 matches Netlify6b1610139572c9a0348c70aa. Actual publication2026-12-07T01:48:13.496Z /6December19:48:13.496CST; public and immutable complete EN/AR bodies and all six approved photo hashes verified by01:49:21.716086UTC. Single1906Grand cover, five inline photos, bilingual credits/alt/rights retained. Approved prose unchanged; metadata-only release after48h gate. Cover audit5283files and normal build1455EN/4653AR passed. Source-refresh access limitations recorded in docs/hotels-release-2026-12-06.md; no new research findings claimed. EN https://kandaka.com/history/sudan-historic-hotels/ ; AR https://kandaka.com/ar/history/sudan-historic-hotels/ . NEXT Games not before2026-12-09T01:48:14Z /8December19:48:14CST, then Animation >=48h after actual Games. Separate Hotels with a View remains review-only. Other automations unchanged.
نُشر مقال فنادق السودان التاريخية بالعربية والإنجليزية مساء٦ديسمبر، وتحققت مطابقة النصين والصور الست. التالي مقال الألعاب، بعد٤٨ساعة على الأقل من النشر الفعلي، ثم الرسوم المتحركة. مقال الفنادق ذات الإطلالة يبقى للمراجعة فقط.


## VERIFIED LIVE — Games, 10 December 2026 (Chicago)
Release eccf40499ff31d4cd7b13b7f608ec0626540fe82 matched successful Netlify 6b1b544695d70c9e56b4c873. Actual publication 2026-12-11T01:40:33.750Z; public and immutable complete English/Arabic bodies, all three approved image hashes, single cover, localized alt/source/rights and reciprocal language links independently verified by 2026-12-11T01:41:27.987524+00:00. Preparation 2026-12-11T01:34:39.173757+00:00 changed only release date and draft flag; approved text/images unchanged. Cover audit 5402 Markdown files and normal Hugo0.160.0 production build (1483 EN/4747 AR, 180 seconds) passed. Research refresh and access limits in docs/kush-games-release-2026-12-10.md. Never republish Games.
English: https://kandaka.com/development/sudan-kush-games-industry/
Arabic: https://kandaka.com/ar/development/sudan-kush-games-industry/
NEXT ONLY individually approved Animation, not before 2026-12-13T01:40:34+00:00 and at least48h after latest actual substantive release. Hotels with a View remains review-only; other automations/approvals unchanged.
نُشر مقال الألعاب بالعربية والإنجليزية، وتحققت مطابقة النصين والصور الثلاث المعتمدة. التالي مقال الرسوم المتحركة بعد٤٨ساعة على الأقل من النشر الفعلي. مقال الفنادق ذات الإطلالة يبقى للمراجعة فقط.

## Verified publication — Sudan on Screen, 13 December 2026

Owner approved the bilingual Animation feature on 1 December and moved the release to 13 December at 10 a.m. Chicago on 12 December. Games went live 11 December at 01:40:33.750 UTC. Preparation 2026-12-13T16:00:13.851723+00:00 followed both timing requirements. Only date and draft flags changed. Approved text and three original asset hashes matched the preflight record.

Release commit 57e9713cc315ac214eaaec01b68e16fcab96d3e2 matched Netlify production 6b1ec23859bb7d6ad6434cde. Actual publication 2026-12-13T16:06:28.304Z. Independent public verification 2026-12-13T16:06:58.029838+00:00 and immutable verification 2026-12-13T16:06:56.915846+00:00. Both full bodies, all eight sections, reciprocal links, Arabic direction, localized alt text, credits, source links, one cover and two inline images checked against production.

English https://kandaka.com/development/sudan-animation-industry/
Arabic https://kandaka.com/ar/development/sudan-animation-industry/

This completes the approved queue. Hotels with a View remains for owner review only.
نُشر مقال «السودان على الشاشة» باللغتين وتحققنا من النصين والصور الثلاث والروابط. اكتملت قائمة النشر المعتمدة، وبقي مقال الفنادق ذات الإطلالة للمراجعة فقط.

## Hotels with a View — editorial research

Status: RESEARCH / English outline for owner review. Proposed framing: what a hotel or rest camp let guests see, and how riverfronts, ports and seasonal hill stations shaped hospitality. This is a separate follow-up to the published Historic Hotels article.

- Khartoum: use the documented Grand Hotel frontage on the Blue Nile. Keep the 1906 street view in the proposed historical image pair. Seek a separately cleared later photo showing both the frontage and river or a documented guest vantage. The 1956 confluence photograph is geographic context.
- Port Sudan: the 1949 Sudan Almanac (pp. 118–119) lists the railway-run Red Sea Hotel. The Marina (former Hilton/Coral) is a separate waterfront lead. Verify its exact photo location and guest vantage and establish any relationship between the properties from archival evidence before asserting one. https://humanities-collections.exeter.ac.uk/dame/files/original/932479bf1239fa14a41a13b4ffe4134c19094910.pdf#page=62 and https://lamha-sd.com/en/hotels/marina-hotel-port-sudan/
- Hills and volcano: the same almanac records Erkowit as a seasonal railway rest camp. Sudan's UNESCO tentative-list submission documents the volcanic Deriba Caldera in Jebel Marra. The remembered hotel near the volcano remains unidentified. Require a named property, location and evidence of its view before treating it as a hotel case. https://whc.unesco.org/en/tentativelists/6519/

Review images in historical and later pairs where evidence and rights permit. Confirm creator, permissions, date, location and viewpoint for each proposed photograph. No new images cleared in this research pass. No publication approval or date.

### Hotels with a View — English draft for owner review

[English review draft](docs/hotels-with-a-view-en-review.md) covers Khartoum, Port Sudan and Erkowit. Durham's Howie catalogue documents the December 1948 Red Sea Hotel reception and menu, and separate 1947 Erkowit hotel and Jebel el Sela prints. Durham's Acland catalogue documents the 1933 Erkowit rest-house verandah. Catalogue records inspected; original scans and publication terms pending. The 1949-postmarked Port Sudan postcard provides a facade lead; hotel sightline still open. No named hotel near Deriba was verified. Research: in progress; English draft: complete for review; review: awaiting owner; approved: no; published: no. Next: obtain archival previews and rights information, then present the proposed photograph pairs.


## 13 December 2026 — Two individually approved bilingual Library additions

Owner explicitly approved both prepared entries for publication in Arabic and English. Added Wadi Arab groundwater uncertainty mapping (Kazem et al.,9April2026,DOI10.3390/w18080901) and Antonia Vadala/UNHCR White Nile solar-irrigation account (22May2026). Catalog611→613; all prior records preserved. Approved English/Arabic summaries unchanged. Both remain source-linked; zero public PDF uploads. Groundwater original retained locally only (31pages,2,824,740bytes,SHA256 b613166cca0b803945b790713a5a59d3d915284b1723cf67202747b1965efe4a). Underlying institutional data and individual maps not relicensed; UNHCR photo/content not mirrored. No new Cambridge check or correspondence; no presumed permission. No articles/editorial approvals/news/analytics/automations changed. Release via authenticated GitHub connector, no sandbox git push or dirty checkout changes. Inventory source-link rows added alongside catalog. Evidence docs/library-approved-2026-12-13.md. Production verification follows observed matching deploy.

**العربية:** اعتمد المستخدم المصدرين وملخصيهما بالعربية والإنجليزية. أضيفا بروابط أصلية، فأصبح الفهرس٦١٣ مع حفظ كل السجلات السابقة. لم يُنشر PDF عام، وبقي أصل المياه الجوفية محفوظاً محلياً. لم تتغير المقالات أو الموافقات الأخرى.


## 13 December 2026 — Two approved Library records VERIFIED LIVE

Release a424aeaf3ed9261b452275397f4e8f1de3dab4a0; matching ready Netlify 6b1f3a14d613dda283e33e60; published13December2026 at18:37:50.404 America/Chicago(CST),14December00:37:50.404UTC. Independent production check00:39:45.508UTC: HTTP200 and613cards in both languages; exact approved titles, authors and full summaries; each original-source link once; Arabic RTL. Two new records, all611 prior records preserved. Zero public PDFs:31-page groundwater original remains local; UNHCR account source-linked only. No article/editorial/news/analytics/automation change. Explicit owner approval applied to these two entries only. Receipt docs/library-approved-2026-12-13-live.json.

**العربية:** نُشر المصدران المعتمدان وملخصاهما وتحققنا من النصوص وروابط المصادر بالعربية والإنجليزية. الفهرس٦١٣ سجلاً؛ لا ملفات عامة جديدة ولا تغيير في المقالات.


### Hotels with a View — illustrated review and scan enquiry

Durham University Sudan Archive asked for previews, publication-quality scan quote, rights, credits and any third-party permissions for SAD.D60/1/116, SAD.D60/1/118, SAD.778/5/1–2 and SAD.D60/2/27–28, plus identification of any exterior/view in the Red Sea Hotel reception album. No charges authorized. Reply pending. The English review draft shows the 1906 Grand Hotel frontage beside a later façade image uploaded March 2023 (capture date unconfirmed) and adds a CC BY 3.0 Port Sudan harbour context photograph from 2008. Erkowit scans and permissions remain pending. Editorial review only.

## 2026-12-15 16:22:50 UTC — Codex — Hotels with a View verified live / نُشر مقال فنادق بإطلالة
Owner approved immediate bilingual publication with the three available images. Supersedes prior hold. D:/Kandaka-builds/hotels-view-20261215 content/history/sudan-hotels-with-a-view.{en,ar}.md and static/images/uploads/port-sudan-harbour-2008.jpg. Arabic aligned to docs/hotels-with-a-view-en-review.md. Earlier local travel draft separate. Build and audit passed. Pushed f1486bfc65ff650613281a5ba284101cfcb9894c. Matching Netlify production 6b2168ea2ba5b0e2f4d46cee published 16:22:19.343 UTC. At 16:22:50 UTC both article texts matched production build. Both homepages and history listings linked the article. All three credited originals matched live bytes and appeared once per page. Port Sudan 2008 city view cover, Grand Hotel 1906 publication and later facade inline.
https://kandaka.com/history/sudan-hotels-with-a-view/
https://kandaka.com/ar/history/sudan-hotels-with-a-view/
No Durham scans used. Future editor to use Durham form when available January 2027 if still needed, verify rights, caption and source before adding any images to both. No costs authorized. Local shared log and repo master updated separately.
تحققنا من النصين والصور الثلاث في الموقع. لم تُستخدم صور أرشيف دُرَم. تُراجع الحقوق قبل إضافة أي صور لاحقاً.


## 17 December 2026 — Two bilingual Library sources and Cambridge rights update

Owner approved the leads for addition. Added the Jebel Barkal project’s 15 December announcement of the Napata article and FEWS NET’s 2 December special report, with original links and English and Arabic summaries. 613 → 615 records. The magazine full text and redistribution rights remain to be checked. The emailed Akwetey chapter remains a lead because the 11-page email listing and the related 2016 12-page record have not been reconciled. Cambridge’s 24 November reply on Pluriversal Pasts requests seven figure credits through Rights & Permissions. Publisher link retained pending clearance. No PDF mirrored or new correspondence submitted.


## Napata access and Cambridge permissions follow-up

The publisher lists Egyptian Archaeology 69 as a members’ issue. The Napata announcement entry now identifies that access limit and the related open PNAS study already cataloged at DOI 10.1073/pnas.2529986123. Magazine full text and PDF redistribution rights remain unverified. All seven Pluriversal Pasts figure credits were checked against Cambridge Core and sent in reply to permissions ticket 3792893. Figure clearance remains pending. Both entries retain their source links.


## Two approved Library additions

Published the owner-approved bilingual records for Seeing Beneath the Surface (Kelsey Museum, Fall 2026, pp. 26–28) and IFPRI Sudan Market Prices and Availability Report 22 (November 2026 observations), with links to the publishers’ PDFs. Catalog 615 → 617. Review covered all three Kelsey article pages and selected IFPRI report sections. Both records link to the originals. The IFPRI report reserves all rights and redistribution permission for the Kelsey PDF remains unverified.


## Approved Kordofan displacement and Sudan enterprise reports

Added the approved English and Arabic summaries for IOM DTM Sudan Focused Flash Alert: Kordofan Region (9) and the IFPRI–UNDP report The Impact of Sudan’s Armed Conflict on Micro-, Small-, and Medium-sized Enterprises. Both link to their original publishers. Catalog 617 → 619. The joint report carries CC BY 4.0. Public archiving remains on hold because the cover photograph’s rights provenance could not be verified from the publisher copies reviewed.


## Approved irrigation and Jebel Barkal field school entries

Added the owner-approved English and Arabic summaries for the UNDP–Netherlands irrigation announcement of 16 December 2026 and Geoff Emberling’s Jebel Barkal field school report (Kelsey Museum Newsletter, Fall 2026, p. 6). Both link to their originals. Catalog 619 → 621. The irrigation entry describes planned work and projected output. The training entry reflects the complete one-page museum account.


## Approved UNESCO education review and UNICEF Blue Nile update

Added the approved English and Arabic summaries for the UNESCO Transitional Education Plan review (11 December 2026, updated 15 December) and the UNICEF Blue Nile operational update (14 December 2026). Both link to their original institutional pages. Catalog 621 → 623. UNESCO figures are reported programme figures. The UNICEF nutrition percentage describes the children screened at reception sites in November.


## Approved IOM needs assessment and Federal Register notice

Added the approved English and Arabic summaries for Sudan Multi-Sector Needs Assessment (MSNA) 2026 and U.S. Federal Register document 2026-25758. Both link to their original institutional pages. Catalog 623 → 625. The Federal Register summary attributes its effective date to the published notice.

## 19 December 2026 — When Diesel Gets Dearer, Who Pays for Sudan’s Food?

**Category:** Development. **Status:** PUBLISHED AND VERIFIED. **Research:** Two-market comparison and source review complete. **Draft:** English and Arabic editions complete. **Review:** Owner approved both editions. **Approved:** Yes, 26 December 2026. **Published:** Yes, 26 December 2026.

**Proposed angle:** Follow sorghum from farm to mill to market to see where higher diesel costs reach households. Compare two markets with consistent coverage and test whether differences track fuel, freight, local shortages, harvest timing or exchange-rate depreciation. Ask who absorbs the cost when retail prices rise faster than farm-gate prices or wages.

**Evidence:** Kandaka’s Library lists [IFPRI’s December policy note](https://hdl.handle.net/10568/186832) and [IFPRI’s November market monitoring report](https://sudan.ifpri.info/5-price-and-availability-reports/). The policy note reports that diesel prices nearly doubled and sorghum prices more than tripled from early February to late September in its series. These are concurrent movements. The data in the note do not quantify the contribution of diesel, the Iran war or other individual drivers. November monitoring reports further staple/input price increases and uneven availability across monitored markets. Merchant responses describe the survey sample.

**Research requirements:** Check market and week coverage, price units and official versus parallel-market fuel prices before comparing series. Seek comparable farm-gate and retail prices, freight or milling charges, harvest timing and wage data. Mark missing links openly. Compare the likely reach, delivery cost and leakage risks of targeted transport or farm-input support and household cash assistance, with locally maintainable measures to reduce diesel exposure over time. Support any proposed intervention with case evidence and identify who could deliver and monitor it.

**Review record (19 December 2026):** English draft prepared for owner review. It compares Atar’s Gedaref and Atbara sorghum and diesel quotes on 12 November, 26 November and 17 December, cross-checked against the original bulletins. WFP auction data and IFPRI fuel and market monitoring inform the analysis. The reported quotes omit grain grade, sack weight and diesel sales channel. The sources reviewed did not supply matched freight, farm-gate, milling or local wage series for those dates. The comparison does not estimate diesel’s contribution to the food-price gap.

**Source refresh (19 December 2026):** The revised private review copy adds [FAO’s 16 December price warning](https://www.fao.org/giews/food-prices/price-warnings/detail/en/c/1760955/) and the [17 December Gedaref crop bulletin](https://souq.mib-sd.com/bulletin/2026-12-17). The bulletin quotes Feterita per ardab. Compare with Atar’s sack quotes only after verifying the unit conversion and variety. The two-market comparison retains the original Atar observations.

**Arabic review (19 December 2026):** Owner directed continuation in response to the request to prepare the Arabic edition for review. Prepared a private right-to-left Arabic draft from English review revision 1. The comparison table, prices and underlying source links match the English copy.

**Bilingual preview (26 December 2026):** Saved a private HTML review copy of the existing English and Arabic drafts. Verified both article bodies, quoted prices and 12 source links per edition against the review copies. The latest comparable two-market observation verified in this pass is 17 December. A newer Gedaref bulletin on 23 December quotes Feterita at SDG 1.95–2.00 million per ardab. This is a single-market, named-variety series with a different unit and was left out of the paired table.

**Publication approval (26 December 2026):** The owner replied “yes” to the explicit request to publish both reviewed editions. The release files preserve the full article bodies, 12 source links per language and the three-date price table. The reviewed package includes no cover. Checked the preceding substantive article, Tuti Island flood watch, live in both languages with a 19 December publication date. The 48-hour release interval has passed.

**Verified production publication (26 December 2026):** Netlify production deploy [6b2fe5f55a8fa1596c830ae6](https://6b2fe5f55a8fa1596c830ae6--kandaka.netlify.app) matched release commit `131bfd5ee91c10f3a9c8b7ccbb30c79169565e64` and published at 2026-12-26T16:07:33.586Z (10:07 a.m. Chicago). At 2026-12-26T16:08:22.298Z, independently verified both complete editions on kandaka.com and the immutable deploy: titles and bodies matching the bilingual review, all market-table values and 12 source links per edition, Arabic RTL, reciprocal translation links, and each language’s home and Development listings.

- [English edition](https://kandaka.com/development/sudan-diesel-and-food-prices/)
- [Arabic edition](https://kandaka.com/ar/development/sudan-diesel-and-food-prices/)

**Next action:** The next substantive article is eligible no earlier than 28 December 2026 at `2026-12-28T16:07:33.586Z` (10:07:33.586 a.m. Chicago), 48 hours after this deployment, subject to article-specific approval and any later actual release.

**Bilingual cover approval (26 December 2026):** The owner switched this commission to Leonardo.Ai, reviewed the generated artwork, and approved it for both language editions. Use the exact 1376 × 768 JPEG at `/images/uploads/sudan-diesel-and-food-prices-leonardo.jpg`. The illustration was generated with Phoenix 1.0 on 26 December 2026. It shows an open sack of sorghum and a blue diesel can, with a grain truck in the background. [Artwork source](https://app.leonardo.ai/generation/image/wide-16-9-painted-editorial-illustration-sudanese-2e02c200-8468-4f85-9138-147e56059db6). SHA-256 `cf4d7aa6283f74e2a5961c57830c54f766e4ec5e86cc0112472a89e6074aea6e`. English alt text: An open sack of sorghum beside a blue diesel can, with a grain truck in the background. Arabic alt text: جوال ذرة مفتوح بجوار عبوة جازولين زرقاء، وتظهر شاحنة لنقل الحبوب في الخلفية. English caption: AI-generated editorial illustration created with Leonardo.Ai. Arabic caption: رسم تحريري مولّد بالذكاء الاصطناعي باستخدام Leonardo.Ai. Use the landscape original; keep the sack and fuel can in frame if cropped. This cover-only update preserves the original publication date and substantive release interval.

**Inline promotion exclusion (26 December 2026):** At the owner’s request, exclude both language editions of this article from Nile Book Store’s inline promotion using the shared article key `development/sudan-diesel-and-food-prices`. Keep the approved Leonardo.Ai cover, localized image descriptions and credits, and the original publication date.

## 26 December 2026 — B07: What Degrees and Vocations Should Sudanese Study Abroad?

**Category:** Development. **Status:** APPROVED AND SCHEDULED. **Research:** Draft sources reviewed; final refresh due before release. **Draft:** English and Arabic site files prepared. **Review:** Owner approved the expanded article. **Approved:** Yes, 26 December 2026. **Published:** No.

**Commission and proposed thesis:** The owner requested research on B07 and the English draft first, including priority degrees, technical skills and how graduates can use them in Sudan. Begin with district health and reliable water/power, followed by agriculture and food systems, safe repair and reconstruction, and teacher/trainer development where funded placements exist. These are recovery priorities proposed from sector evidence, with state-specific placement needs to be checked and no national occupational quotas inferred.

**Training and placement:** Help interrupted students finish through safe supervised placements or recognized credits. Compare specialist study abroad, short placements for people already qualified and paid local or regional apprenticeships. Give Sudanese employers and training institutions a named, funded role in applying and passing on skills. Include remote contribution and short voluntary visits when safe in-country employment is unavailable. Track graduates, service outcomes and capacity to train others at six and twelve months.

**Research anchors:** [Sudan Health Cluster Darfur assessment](https://healthcluster.who.int/newsroom/news/item/14-12-2026-a-health-cluster-mission-to-darfur-spotlights-progress-and-challenges-in-health-care), [UNDP solar skills and maintenance evidence](https://www.undp.org/sites/g/files/zskgke326/files/2026-11/undp_solar_energy_report.pdf#page=11), [UNDP agrifood analysis](https://www.undp.org/sudan/publications/restoring-trade-and-livelihoods-sudans-agri-food-and-market-resilience-analysis-samra), [UNESCO education plan review](https://www.unesco.org/en/articles/successful-review-cairo-puts-sudans-transitional-education-plan-track-decisive-final-year) and [SAMA learning centres](https://sama-sd.org/learning/).

**English review revision (26 December 2026):** Added documented wartime overseas placements for interrupted animal production and laboratory studies in Türkiye and medical fellowship training in Egypt. The draft asks institutions to confirm the exact missing module, supervisor and credit before funding travel. It explains how to expand provision in Sudan through regional rotations, restored workshops, paid instructors and assessed vocational apprenticeships, using the cardiology, labour-market and Aroma Agricultural School examples. It does not infer a nationwide list of unavailable programmes from these cases.

**Ten-year scope expansion (26 December 2026):** Owner asked B07 to examine how Sudan could become a regional education leader from early childhood through adult learning and retirement, while building both trades and advanced industry. The private English draft is now titled *Could Sudan Become an Education Superpower?* and proposes 2027–2036 phases for recovery, local capacity and regional reach. It retains priority health, water, power, agriculture, reconstruction and teacher training, and adds paid local craft and culinary apprenticeships, film and set production, responsible mining services, civil aerospace, genetics, applied AI, and chip design and testing. It proposes multilingual schooling, language preparation and full-cost overseas placement budgets, joint postgraduate supervision, paid roles in Sudan and shared facilities with maintenance funding. Documented overseas placements and potential partners are identified separately. A US$7.32m–$14.64m one-year pilot uses explicit illustrative unit-cost assumptions, including a 20% reserve. It does not constitute a national budget or approval to translate or publish.

**Publication approval (26 December 2026):** The owner approved the expanded ten-year B07 article for publication and reaffirmed the standing instruction to update articles when material research arrives. Use the reviewed English narrative and its faithful Arabic edition under `content/development/sudan-education-superpower.{en,ar}.md`. Release the approved text package with its localized description and tags. Both editions contain 26 shared sources and the same budget and phases. English and Arabic file SHA-256 values before release metadata: `57ed309e64d86723bf8ccb306e8048f2ad323a01ae9211dddbbad7d0f5e0c8f1` and `e777ce69ae30641e13be4d14e2a201526e3b894453277fe73e788463e2f0813a`. Verified the two prospective routes return 404 and both rendered drafts show the six sections, two tables and reciprocal source order; Arabic draft preview uses RTL. Before clearing both draft flags, refresh key sources and recheck the latest substantive production deployment. On current evidence, the 48-hour gate from the diesel article opens on 28 December at 10:07:33.586 a.m. Chicago time (`2026-12-28T16:07:33.586Z`), subject to any later substantive release. Record actual production time and both verified URLs after release.

**Scheduled release:** 28 December 2026 at 10:15 a.m. Chicago time (`2026-12-28T16:15:00Z`). Active one-time release task `Automation_0544098b68cc8191ad8c7803696cce88` is authorized for the B07 bilingual pair only. It checks the latest substantive publication before release, requeues if the 48-hour gate moves, and records actual production verification. Research follow-up uses the active Friday Kandaka research brief `Automation_35cfa0779818819198f147c3c8e20e55`.

**Research follow-up:** Include B07 in the active research brief under the standing update policy.

## 26 December 2026 — Midjourney approved for editorial illustrations

The owner added [Midjourney](https://www.midjourney.com/) as an approved image-generation option for Kandaka and selected it for the first cover of **When Diesel Gets Dearer, Who Pays for Sudan’s Food?** in English and Arabic. Observe the existing article-specific cover review. Record the provider, selected artwork and localized alt text and label the final cover as an AI-generated editorial illustration.

The published diesel article initially had no article cover. Its inline Meroë book promotion supplied the image the owner flagged. The original cover brief proposed a sack of sorghum beside a diesel container in a contemporary Sudanese grain market. See the diesel article’s cover approval for the Leonardo.Ai artwork the owner ultimately selected.

## 27 December 2026 Chicago — B07 headline update and standing headline preference

The owner requested optimistic, declarative headlines in both languages. Avoid question titles for future Kandaka articles. Present proposals as plans and distinguish them from adopted government policy. Preserve other reviewed packages pending any title-specific edits.

Use **A Ten-Year Plan to Make Sudan a Leader in Education** / **خطة عشرية لجعل السودان رائداً في التعليم** for B07. This replaces the question titles and pre-release checksums in the earlier approval record. Only the two title fields changed. Both approved bodies, URLs, draft protection and the 28 December 10:15 a.m. Chicago schedule with 48-hour minimum spacing remain unchanged.

- EN SHA-256 `9aa88afb7d204b7dacb1f336f546dc5e8c968019377d038a3fd873567f5860e7`
- AR SHA-256 `1d66ad8cce6d506f584b1858ce52e0068fd5116172d47e8955b51efc6b63e32c`

## 28 December 2026 — B07 bilingual publication verified

**Production publication:** Netlify published the approved bilingual B07 pair at `2026-12-28T16:23:28.568Z` (10:23:28.568 a.m. Chicago time), in [production deploy 6b328caa4d8b1d51ad468ed5](https://6b328caa4d8b1d51ad468ed5--kandaka.netlify.app) from GitHub commit `d8970be77aad2f8fbf45b07806d6feeb3d31da52`. Both editions use the same publication date in Hugo (`2026-12-28T16:21:43.000Z`). The diesel article was the previous substantive release at `2026-12-26T16:07:33.586Z` in deploy `6b2fe5f55a8fa1596c830ae6`. The intervening site changes included the diesel cover and promotion, news, gallery and Library updates. The 48-hour gate opened at `2026-12-28T16:07:33.586Z`.

- English: [A Ten-Year Plan to Make Sudan a Leader in Education](https://kandaka.com/development/sudan-education-superpower/) · [immutable edition](https://6b328caa4d8b1d51ad468ed5--kandaka.netlify.app/development/sudan-education-superpower/)
- العربية: [خطة عشرية لجعل السودان رائداً في التعليم](https://kandaka.com/ar/development/sudan-education-superpower/) · [النسخة المؤرشفة](https://6b328caa4d8b1d51ad468ed5--kandaka.netlify.app/ar/development/sudan-education-superpower/)

**Verification:** Both approved files matched the updated headline record and its SHA-256 checksums before release. The public and immutable pages matched the reviewed prose and both complete tables in each language, with the same 26 source links in the same order, working links between editions, correct language metadata and Arabic right-to-left markup. Both editions appeared on their respective home and Development listings on both hosts. The release commit changed only the two approved draft flags and dates. No article cover was added.

**Research review:** [UNESCO’s Cairo review](https://www.unesco.org/en/articles/successful-review-cairo-puts-sudans-transitional-education-plan-track-decisive-final-year) confirmed a US$580 million Transitional Education Plan, US$186 million available, a US$394 million gap and just over two million children reachable against the 7.5 million target. The [DAAD benchmark](https://www.daad.de/en/studying-in-germany/scholarships/information-for-scholarship-applicants/) remained €992 per month for a typical master’s scholarship. The Niğde placement and the regional production design, mining, aviation and chip-design examples were rechecked. The cited October 2023 Egyptian government newsletter returned its site shell without the original article text during the recheck. The [Sudanese Embassy’s medical office](https://www.sudanembassyeg.gov.sd/medical/) and [Egypt’s State Information Service](https://africa.sis.gov.eg/english/egypt-africa/sudan/egyptian-sudanese-relations/) corroborate the fellowship route. This source-access limitation did not call for revising the approved argument.

**Ongoing review:** Keep B07 in the active Friday Kandaka research brief under the standing Research Update Policy. Track education access and finance, language and programme availability, apprenticeships and local industrial capacity. Follow [the proposed Restoring Education and Learning for Sudan project (P519556)](https://ewsdata.rightsindevelopment.org/projects/p519556-restoring-education-and-learning-for-sudan/) for approval, scope and any documented change to funded education coverage. Bring any material change back for bilingual review with the affected claim and evidence. Preserve the original publication date, and verify any approved update in both languages.

**العربية:** نُشر المقال باللغتين صباح ٢٨ ديسمبر ٢٠٢٦ بتوقيت شيكاغو. وتحقّقنا من النصين والجدولين وروابط المصادر الستة والعشرين والربط بين النسختين واتجاه العربية وظهور المقال في صفحتي البداية وقسمي التنمية. تستمر متابعة تمويل التعليم وإتاحته، ولغات التدريس والبرامج المتاحة، والتلمذة المهنية والقدرات الصناعية المحلية ضمن الموجز البحثي الأسبوعي. تُعرض أي مراجعة جوهرية باللغتين قبل النشر.

## 28 December 2026 — B07 correction approved and verified live / تصحيح منشور ومتحقق منه
Educating Sudan for an Industrial Future / تعليم السودان من أجل مستقبل صناعي. Owner approved the bilingual revision after review. Supersedes private correction hold. Existing article date and paths preserved. English teaching and school stages corrected using SMILE and Sudan Transitional Education Plan (references 4, 8–9). Planning, imports and finance evidence in references 12–23. No schedule reset.
Cover audit and minified Hugo 0.160.0 passed. Release f2483b91727aff10ccd8400dd049343341a8d82e. Netlify production 6b32a9367b8f6a4e00fea3fb published 2026-12-28T18:25:18.930Z. Verified 2026-12-28T18:25:24.669Z. HTTP 200 and full text and links matched build, 47 distinct editorial sources each.
https://kandaka.com/development/sudan-education-superpower/
https://kandaka.com/ar/development/sudan-education-superpower/

## B07 workshop cover verified live / غلاف ورشة الأبيض
28 December 2026 Chicago. Owner approved the OpenAI illustration education-workshop-el-obeid.png for both editions, captions and alt localized. Commit b5fb8e431147b15542d5308d17c71b786c99bfb3, production 6b3308bab82a59c2e6e24468 published 2026-12-29T01:13:06.580Z. Verified 01:13:40Z, exact SHA256 a367a5c86f4591048ec8eee700ada5fe70303ce19a133bde83a52b30043615f2. Both pages, homepage carousel and cards, sharing image tags checked, bodies and publication date unchanged. No scheduling changes.


## Approved OneDrive Library pair — Ghaba and Muweis

Owner explicitly approved publication of Ghaba in Context (Salvatori and Usai, 2016, pp.121–134) and Maillot's The Palace of Muweis and the Early Meroitic Levels (Dotawo 3, 2016, pp.179–200), in English and Arabic with original-source links. Catalog commit c4bba241085490929f4831d46666d71ce8992a28 increases 674 to 676 records; all previous records retained. Approved bilingual summaries preserved. Exact titles and source URLs rechecked for duplicates. The existing Palace of Muweis in the Shendi Reach is a separate work and remains unchanged. Selected local passages reviewed, not every figure or the complete Ghaba book. Source-linked entries only: https://www.academia.edu/37540954/Ghaba_in_Context and https://digitalcommons.fairfield.edu/djns/vol3/iss1/10/ . Zero PDF uploads; redistribution/figure rights remain unverified. OneDrive originals preserved. No article publication, editorial approval or schedule changed. Production verification to be recorded in the local release receipt.


## Approved OneDrive Library pair — Suakin design and Meroitic aromatics

Owner explicitly approved both reviewed bilingual Library entries and links to the originals: AbdulRaheem and Rayis, Design of Generative Model for the Language of Traditional Suakin Using Parametric Shape Grammar (July 2016, IJCAx 3(2/3), 1–18, DOI 10.5121/ijcax.2016.3301), and Marco Baldi, Aromatic essences in ancient Nubia (JIIA issue 01/2014, 73–88, DOI 10.11588/jiia.2014.01.20018; second edition's online publication 12 May 2015). Catalog commit 2b7e6bdadf247dd448403d24d32331d3806211c2 adds two records, 676→678. All prior records preserved; approved English and Arabic summaries unchanged. Fresh title/DOI/source duplicate check returned no matches. Suakin tags use existing Art & Architecture and Archaeology & Heritage taxonomy. Source links https://aircconline.com/ijcax/V3N3/3316ijcax01.pdf and https://journals.ub.uni-heidelberg.de/index.php/jiia/article/view/20018 . Selected local passages reviewed; not a full figure/model validation. Baldi local copy lacks final article page 88; official complete edition linked. Reading and rights limitations retained. Zero PDF/image uploads; OneDrive originals untouched. No article publication, editorial approval or schedule changed. Independent bilingual production verification to be saved in the local release receipt.


## Approved OneDrive Library pair — Neolithic chronology and Abu Erteila basins

Owner explicitly approved both reviewed bilingual entries and original-source links: Azhari M. Sadig, Chronology and Cultural Development of the Sudanese Neolithic (2012, Beiträge zur Sudanforschung 11, 137–184), and Svetlana E. Malykh, Ceramic libation basins from the Meroitic temple in Abu Erteila (2018, Der Antike Sudan 29, 59–64, DOI 10.48641/mittsag.2018.1.90579). Catalog commit d752d6e5fcbf980926119d92e9e37170f73759be adds two records, 678→680; all prior records retained, approved English and Arabic summaries unchanged. Fresh title/source/identifier duplicate check found no matches. Sources: https://www.academia.edu/3063518/CHRONOLOGY_AND_CULTURAL_DEVELOPMENT_OF_THE_SUDANESE_NEOLITHIC and https://journals.ub.uni-heidelberg.de/index.php/mittsag/article/view/90579 . Selected local passages reviewed; not every date, table, figure or comparison independently checked. Reading and rights limitations retained. Source-linked entries only, zero PDFs/images uploaded. OneDrive and Calibre originals preserved. No article publication, editorial approval or schedule changed. Independent production verification to be saved in the local release receipt.


## Approved OneDrive Library pair — Ferguson food crops and eastern Sudan 2011 report

Owner explicitly approved both bilingual entries with source links and access limitations. Added H. Ferguson, The Food Crops of the Sudan and Their Relation to Environment (1954; paper at 1953 conference), and Andrea Manzo with named contributors, Italian Archaeological Expedition to the Eastern Sudan of the University of Naples “L’Orientale”: Report of the 2011 Field Season (published 2012, ISBN 978-88-6719-008-9). Catalog commit 53396f88c80d0060ce6a5b8795ad0453d3867044 adds two records, 680→682. All previous records preserved; reviewed summary prose retained with explicit bilingual access/partial-reading notes appended visibly. Ferguson button says View archival record / عرض السجل الأرشيفي and links https://reed.dur.ac.uk/xtf/view?docId=ark%2F32150_s1sb3978288.xml ; no online full text verified. Manzo button says View university record / عرض السجل الجامعي and links https://unora.unior.it/handle/11574/37345 ; public repository PDF download unverified. Full local copies available, selectively reviewed. Fresh duplicate check by title/identifier returned no matches. No redistribution licences established; zero PDFs/images uploaded, originals untouched. No articles, editorial approvals or schedules modified. Production verification to be saved in local release receipt.


## 30 December 2026 — Temple of Mut feature (owner-approved bilingual release)
Owner approved the corrected EN/AR text, Bertramz's CC BY 3.0 photograph and book cutaways on Dec 28 Houston (Sentinel_30849696994c81918830b0b86837c610). 48-hour gate passed from B07 verified 2026-12-28T16:23:28.568Z; later Library and automated news/image updates are not new substantive articles. Prepared both History pages together; actual approved Arabic EPUB SHA 32d9f5cdd13dc1df9cb053c880e1e45be9d431349adca757ee3a6539739867c7 supplied its localized figure (the two CDN images were identical Western-numbered copies). Kept existing Arabic-number overlay, exact illustration and label key; original photo, English cutaway, translated alt and inline credits intact. Hugo 0.160.0 minified build passed; cover audit 6329 Markdown files; 390 and 1280 px browser QA passed both editorial images (no crop), bilingual links, RTL/LTR, History listings and source/referral links. Publication pending production readback. No other editorial article, Shopify or release scope changed.

## 2026-12-30 10:41:20 -06:00 — Dot — Temple of Mut bilingual publication VERIFIED
Owner approved both posts Dec 28 Houston. Publication commit db3bf16a3ce6811b1c6a393fc3d931a4ae3f5014, production Netlify deploy 6b3533a6a9c375294fed3f75 published 2026-12-30T16:40:26.030Z (10:40 Houston). Both pages HTTP 200; titles, full article bodies and link sets exactly match pinned local build; both History listings, reciprocal languages, credits and source/referral links verified. Browser 390/1280 px checks passed all four cases; image SHA-256 readback matches local approved assets. Arabic cutaway uses actual Arabic-number overlay from approved AR-GIANTS-NILE EPUB, not the identical Western-digit CDN image. The four destination pages (paired Napata and Nile book editions) returned HTTP 200. Canonical URLs: https://kandaka.com/history/temple-of-mut-jebel-barkal/ and https://kandaka.com/ar/history/temple-of-mut-jebel-barkal/ . QA: D:\Kandaka-builds\temple-mut-release-20261230\qa-temple-live.json; offline proof qa-temple-local.json in same worktree. Cover audit 6329 Markdown files; minified Hugo 0.160.0 passed. No additional articles, account settings, Shopify or orders changed. Release claim complete; next substantive release no earlier than 2027-01-01T16:40:26.030Z and any later actual release resets 48h gate.

## 30 December 2026 — B07 education financing follow-up

**Live verification:** Both editions of *Educating Sudan for an Industrial Future* returned HTTP 200 and link to one another. The Arabic page uses right-to-left layout. The El Obeid workshop illustration loaded, matched the approved asset hash and has localized alt text on both pages.

**Evidence on education funding:** The Global Partnership for Education’s Sudan grant table lists US$38.25 million allocated and US$6,243,163 recorded as utilized for BRIDGES (2026–2028), administered by Save the Children Norway and UNICEF. The programme document aligns BRIDGES with Sudan’s 2025–2027 Transitional Education Plan. The sources reviewed do not show how much of the grant UNESCO already included in its December financing figures or how many additional learners the grant actually reached. The review therefore gives no basis to revise the reported US$394 million funding gap. [GPE grant table](https://www.globalpartnership.org/where-we-work/sudan) · [BRIDGES programme document](https://www.globalpartnership.org/library/program-document-system-transformation-grant-sudan-2025) · [UNESCO review](https://www.unesco.org/en/articles/successful-review-cairo-puts-sudans-transitional-education-plan-track-decisive-final-year).

**World Bank pipeline:** The Early Warning System lists REALS (P519556) as a proposed US$100 million project with a tentative 30 March 2027 Board date. UNICEF’s December screening and stakeholder engagement plans document project preparation. The original World Bank project information document could not be retrieved in this check, and Board approval and new funded coverage remain unverified. [Project tracker](https://ewsdata.rightsindevelopment.org/projects/p519556-restoring-education-and-learning-for-sudan/) · [UNICEF screening plan](https://www.unicef.org/sudan/reports/reals-restoring-education-and-learning-sudan-1) · [UNICEF stakeholder engagement plan](https://www.unicef.org/sudan/reports/reals-restoring-education-and-learning-sudan).

**Next action:** Use the standing Friday brief to look for revised Transitional Education Plan accounts, BRIDGES delivery figures and a World Bank decision on REALS. Prepare a bilingual revision for review when evidence changes the funding gap, verified reach or another substantive claim in the article.

**العربية:** تحقّقنا من النسختين المنشورتين ومن غلاف ورشة الأبيض. يسجّل تقرير الشراكة العالمية من أجل التعليم تخصيص ٣٨٫٢٥ مليون دولار لبرنامج «بريدجز»، منها نحو ٦٫٢٤ ملايين دولار مسجّلة كمبالغ مستخدمة. لم يتضح ما أُدرج منها في حسابات اليونسكو لفجوة التمويل. وما زال اعتماد مشروع البنك الدولي «استعادة التعليم والتعلّم في السودان» غير مؤكّد. تستمر المتابعة ضمن الموجز البحثي الأسبوعي.

### BRIDGES grant and the December 2026 education funding gap

The original 2025–2027 Transitional Education Plan counts US$15.3 million under the GPE System Transformation Grant in Table 6 (US$7 million for UNICEF and US$8.3 million for Save the Children). Its original funding estimate was US$272.4 million available and a US$307.3 million gap. GPE subsequently approved US$38.25 million for BRIDGES under that grant, with a 2026–2028 implementation period and annual funding installments. [Original plan, chapter 6 and table 6](https://www.globalpartnership.org/node/document/download?file=document%2Ffile%2F2025-06-transitional-education-plan-sudan.pdf#page=117) · [GPE Board decision, p. 4](https://www.globalpartnership.org/node/document/download?file=document%2Ffile%2F2025-10-gpe-board-decisions-affirmative-votes-rev1.pdf#page=4).

UNESCO’s December 2026 Cairo review reports US$186 million available and a US$394 million gap. Its public summary provides no grant-level table. The original plan establishes that the grant was already in the earlier baseline. It does not establish its treatment or amount in the December 2026 calculation. The user authorized editing both editions if that inclusion can be confirmed. No article update is warranted on current evidence. Seek the Cairo review’s grant-level funding worksheet, or written confirmation of the amount included and the reporting cutoff, from the UNESCO Sudan education team or the Local Education Group. [December review](https://www.unesco.org/en/articles/successful-review-cairo-puts-sudans-transitional-education-plan-track-decisive-final-year).

**العربية:** أدرجت الخطة الأصلية ١٥٫٣ مليون دولار من منحة تحويل النظام التعليمي ضمن التمويل المتاح. واعتمدت الشراكة العالمية لاحقاً ٣٨٫٢٥ مليون دولار لبرنامج «بريدجز» في الفترة ٢٠٢٦–٢٠٢٨. لم تنشر اليونسكو في ملخص مراجعة القاهرة تفصيلاً يبيّن ما احتُسب من المنحة ضمن التمويل المتاح البالغ ١٨٦ مليون دولار. يُعلّق تحديث النسختين إلى حين الحصول على جدول التمويل أو تأكيد مكتوب.


## Approved Library release — farmland acquisitions, Sudd and Ombadda

Owner approved all three bilingual entries with source links and access limitations. Catalog commit 5bafa5a95f4a0078e7e5468ff868de0829f9e887 adds Keulertz (2012), Drivers and actors in large-scale farmland acquisitions in Sudan; Darbyshire/CEOBS (6 November 2021), Is South Sudan's Sudd wetland at a fork in the road?; Bello/Fadul (2015), FAO Contribution to food and income security in Sudan: An Assessment, DOI 10.7537/marswro070415.11. Catalog 682→685, all 682 previous records preserved exactly. Reviewed English/Arabic summaries retained with visible bilingual access/partial-review notes. Dated Southern Sudan/South Sudan scope explicit; Ombadda independent study distinguished from FAO-authored evaluation, non-random comparison-group limits retained. University/journal record links do not promise newly verified PDF downloads; CEOBS HTML public. Sources: https://uwcscholar.uwc.ac.za/items/68690595-4833-47af-8fd9-866536d932a6 ; https://ceobs.org/report-is-south-sudans-sudd-wetland-at-a-fork-in-the-road/ ; https://www.sciencepub.net/rural/rural070415/index.htm . Duplicate checks passed. Zero public PDFs/images; originals and article approvals/schedules unchanged. Local release proof confirms exact three additions and unchanged prior records; production receipt follows live verification.


## Meroitic palaces duplicate caught — existing record corrected

Owner approved the reviewed bilingual paper but challenged its novelty. Broader alternate-title audit found existing Palace of the Kingdom of Meroe: Relay Points of Central Power, with erroneous Grace Gershuny/Deborah Martin author metadata and inaccessible R2 EPUB. The earlier intake's no-duplicate conclusion was incorrect: it missed this translated title. Do not add another record. Commit 1dbda0398d06e7f7b6407cca7a03025a0f74a71b corrects that single existing record: Marc Maillot, June 2008, Camenulae 2, 1–8, original title Palais du royaume de Méroé : les relais du pouvoir central; publisher issue name differs from PDF running header Camenae. Retained existing display titles, replaced source with https://lettres.sorbonne-universite.fr/sites/default/files/media/2020-06/m_maillot.pdf and applied approved English/Arabic summaries with visible partial-review/rights limitations. Count remains685; all other684 records unchanged. No PDF/image upload or original file deletion. Old EPUB bytes could not be inspected; do not claim a byte-level match. Previous draft is withdrawn as a new acquisition. Future intake must compare translated/alternate titles and content, not only title/author strings. Sudan scope retained; South Sudan requires explicit direct relevance to Sudan. No article workflow changed. Local production receipt follows verification.


## 31 December 2026 — Permanent bilingual homepage carousel rule (owner approved)

Owner approved updating "Latest on Kandaka" on both English and Arabic homepages after the 13 November Ideas feature remained the opening slide despite subsequent publications. Preserve the existing carousel and category diversity. Select the most recent already-published bilingual pair in each of Ideas, Development, History and Culture, order those four by the canonical English publication date (newest first), and render the same pair order in each language. Refresh on every normal rebuild/publication; no hand-maintained featured links. Add one older, nonduplicated bilingual article using the shared weekly visual selection (Saturday 10:30 America/Chicago), and retain the separately reviewed weekly archival image. Keep navigation, RTL, pause, keyboard and reduced-motion behavior. Never include an unapproved, draft, future, expired or untranslated article. This is a homepage display rule only; it does not authorize publication of article drafts or change existing approval/cadence rules. Verify both production homepages after any carousel change and check the first slide and paired order during the weekly editorial review.

**العربية:** وافق صاحب الموقع على جعل أحدث مقال منشور باللغتين أول شريحة في واجهتي كاندكة، مع المحافظة على تنوع الأقسام، وتدوير مقال أقدم وصورة أرشيفية أسبوعياً. لا يغيّر ذلك قواعد اعتماد المقالات أو نشرها.


## Owner-requested Library duplicate/author audit — no acquisitions

Owner requested recent-addition audit including translated titles and author details, and correction of existing records before further additions. Scope:13 OneDrive additions in this conversation, prior palaces repair and related older candidates. Original bylines/publication identities checked; no additional duplicate or wrong author confirmed among13recent records. Related older corrections in commit 4099be5a4bec585e82a99680d7a5ad9f4c61779d: merge Saving Water from the Sudd into existing F.Lempérière HydroCoop January2011 proposal (posted16August2013), preserving alias; remove Grace Gershuny/Deborah Martin duplicate card; Suakin revival author/year corrected MohamedAwad2010→AbdelRahimSalim1997,TDSR8(2),63–74; Nile Basin Neolithic Parts1–3 corrected to Sadig's one2010book The Neolithic of the Middle Nile Region, not three publications; Mesolithic Arabic title corrected الأوسط→الوسيط. Four surviving records corrected, one duplicate removed, count685→684, all other680records including recent13 unchanged. No original/local/Calibre files deleted or modified; no PDFs/images uploaded. Full evidence and before/after manifest in local deliverables/recent-library-audit-2026-12-31.md and recent-library-audit-changes.json. Not certification that entire historical catalog is error-free. No articles/editorial approvals/schedules changed. Future acquisition remains paused pending completion of live verification; SouthSudan still requires direct relevance toSudan. Production receipt follows independent bilingual checks.


## Library audit final related-author correction

Further check of the Dixon near-match confirmed The Queen Mother in the Kingdom of Kush is Dan'el Kahn2012, not O.G.S.Crawford. Local chapter byline and University of Haifa citation agree; source https://cris.haifa.ac.il/en/publications/the-queen-mother-in-the-kingdom-of-kush-status-power-and-cultic-r/ . Commit8db463d9de985ad4284fe0cf859ff9307caadccf corrects that existing author/year/citation/link and removes unsupported ruling-queens superlative; local scan completeness unverified. Penelope Aubin byline separately confirmed. Final audit outcome supersedes preceding four-record subtotal:5existing surviving records corrected,1duplicate removed,0newentries;685→684;679otherrecords preserved exactly, including all13recent OneDrive additions. Local evidence/manifest updated. No articles/originalfiles changed. Independent bilingual production verification follows final release.


## Library-wide duplicate and credit audit — 1 January 2027

User requested continued correction before acquisitions. Catalog commit c645e6d7e0f0e35100a7153c8a601c4d321e64df: 684→670 records, no acquisitions. Merged 12 pairs sharing the same specific source URL; retained English and Arabic alternative titles as aliases, unioned tags and filled missing metadata. Four surviving records corrected from inspected sources: British Museum newsletter contributions credited separately to Derek Welsby and Philippa Ryan (2014), financial-development article to Sufian Eltayeb Abdel-Gadir (2012), rural-women paper to Mohamed Ahamed Osman Ibnouf and Fatma Osman Ibnouf (2016), and Queen Amanirenas classroom biography to publisher Holt, Rinehart and Winston with individual author/date uncredited. Two unsupported African Archaeological Review: The Meroitic Kingdom cards removed from public catalog pending identification: matching local EPUB actually contains The Rodale Book of Composting; hosted EPUB byte identity remains unverified. Original OneDrive/Calibre files preserved; no PDF mirroring or article edits. Full removed records and before/after metadata preserved locally in deliverables/library-rest-audit-changes.json. 654 other records unchanged. This is a catalog-wide candidate scan and verified first repair batch, not certification of every historical byline. Further different-link/title candidates remain unresolved (see manifest); acquisitions remain paused. Independent bilingual production verification recorded locally after deployment.


## Flagged Library matches resolved — 1 January 2027

The user authorized verification and repair before adding sources. Catalog commit 65608f3d1647e86f6e00efa2ac044d470df7c5c0 reduces the catalog from 670 to 660 records; no new sources were added.

Ten duplicate pairs were merged: the e-agriculture strategy, Mahgoub agriculture report, Africa in Antiquity Volume II, City-making/Tuti paper, Beyond the Riverside, Khartoum Sky Trains, continental railway commentary, Horn–Gulf nexus, Darfur infrastructure report, and Unearthing project description. Former English and Arabic titles remain as aliases. Corrections distinguish authors, editors, institutions and principal investigators.

Verified repairs include:
- City-making: full Tuti Island title and December 2020 date.
- Sky Trains: all four authors from the publisher PDF.
- Unearthing: Piotr Osypiński as principal investigator; the Gaaserud attribution was unsupported. This is a project description, not a paper reporting completed findings.
- Darfur: 2016 report cover versus the official document page dated 22 May 2017. The February 2017 filename does not establish the page publication date.
- Sudan food-vulnerability report: the title page credits Ismail Elkhalifa Suleiman, Ali Abdel Azziz Salih, Abel Rauof Suleiman Bello and Kabbashi Medani Suleiman. The Arabic IFPRI attribution was removed. The 2009 imprint remains distinct from the 2008 cover.
- Africa in Antiquity: both records identify Volume II, not Volume I. A mislabeled local EPUB contains an unrelated John Knowles cybersecurity book. The surviving record now links to the HathiTrust holding.

Six records remain unresolved and visibly qualified in both languages: the two Ijtihad titles, two Ancient Egypt and Nubia titles, agricultural-technology item, and broader food-vulnerability record. Existing hosted URLs returned HTTP 401; access restrictions were not bypassed and authors were not guessed. The five personal credits are explicitly unverified attributions. The food-vulnerability candidate remains unmerged because its inaccessible EPUB and conflicting citation prevent identity confirmation. A local Wikipedia export and uncredited classroom slides do not establish hosted-file identity.

The EIR issue URL is embedded in the original PDF, but its availability could not be confirmed. The open JSTOR Horn–Gulf record confirms Faith Mabera, April 2020 and ten pages. These historical sources are not presented as current accounts of Sudan.

643 records remain exactly unchanged. No articles, original OneDrive/Calibre files or media were changed or uploaded. Full before/after records and evidence are in local deliverables/library-flagged-audit-changes.json, flagged-source-inspection.json, flagged-remote-inspection.json and library-flagged-audit-report.md. Independent bilingual production checks are saved in library-flagged-audit-live-receipt.json. Acquisitions remain paused while unresolved identities are checked.


## OneDrive follow-up on six unresolved records — 1 January 2027

Checked searchable filenames in C:/OneDrive/Sudan (1,349 files) and C:/OneDrive/PDFs (9,042 files), plus relevant existing Sudan Markdown extractions. Inspected metadata and up to the first five pages of eleven named PDF candidates; inspected the Ijtihad attribution page separately. This is not a full reading of all 10,391 files; hidden/ignored files and un-OCRed scans may escape these checks.

One existing record resolved: Challenges of agricultural technology transfer and productivity increase in the Sudan is by Allam Ahmed, published online 7 July 2004 in International Journal of Technology, Policy and Management 4(2), 136–150, DOI 10.1504/IJTPM.2004.004817. Inderscience's exact-title record and University of Sussex publications list agree. Replaced the unverified Jeff Carlson credit and inaccessible hosted source with the publisher abstract link; restored accurate English/Arabic summaries with explicit abstract-only and subscriber/institutional full-text limits. No matching original was located in the OneDrive checks, and the full article was not reviewed or archived. Publisher: https://www.inderscience.com/info/inarticle.php?artid=4817 ; institutional corroboration: https://www.sussex.ac.uk/profiles/174487/publications .

Five records remain unverified: both Ijtihad titles, both Ancient Egypt/Nubia titles, and the broader food-vulnerability record. Local Ijtihad.pdf is a Wikipedia export, not evidence of Alan Pearce authorship or a Sudan-specific law-reform book. Ancient Egypt & Nubia.pdf is a classroom slide file with internal title Warm-Up and metadata author Jamie Prout; this metadata does not establish the authorship or identity of either inaccessible hosted book, so neither was reattributed or merged. Both food-vulnerability PDFs identify the Sudan report already separately cataloged; they do not establish the identity of the inaccessible broader EPUB with a conflicting citation. No duplicate merge was made on these uncertain grounds.

Catalog commit 5054c841fcb20d5f83976c07e2a58b8189a0f53a is live and independently checked in English and Arabic: 660 records each, one existing record corrected, 659 unchanged, zero acquisitions, zero new PDFs and zero merges. Catalog deployment 6b3736a03e9f402fc71cb5b7 is ready. Originals and articles untouched. Local evidence: deliverables/six-onedrive-inspection.json, six-onedrive-correction.json, six-onedrive-live-receipt.json and six-onedrive-report.md. Acquisitions remain paused.


## Continued historical Library audit — 1 January 2027

User requested further checks while preserving the five unresolved flags. Catalog commit 8e240b463d3183908868f057f14e34b35a212c61 changes 660→659 records: one duplicate merge, five other corrections, 653 records exactly unchanged. The five unresolved records remain exactly unchanged. No acquisitions, article changes or new PDFs.

Merged the two Tim Niblock Sudan's Economic Nightmare cards (same MERIP article, 1 September 1985; URLs differ by www). Corrected Island of Meroe to ICOMOS's 2011 institutional evaluation; Victory in Nubia to the multi-author UNESCO Courier issue of February–March 1980 about archaeological rescue; and the Central Places report to Brigitta Schütt/Michael Meyer with named contributors, 2011. The last report includes Naga in Sudan but is not confined to the Nile Valley.

Reidentified two misleading book-titled local files as chapter offprints: Dietrich Klemm and Rosemarie Klemm, New Kingdom and early Kushite gold mining in Nubia (2017,259–270), and Adam Łajtar, A Survey of Christian Textual Finds from Gebel Adda in the Collections of the Royal Ontario Museum, Toronto (2014,951–959). Containing-volume editors are separately credited in the citations. Old labels are previous_catalog_titles rather than equivalent aliases. Linked institutional/distributor volume records do not promise complete-book or free-chapter access. Gebel Adda is explicitly identified as Egyptian Nubia, relevant through the wider Christian Nubian context.

Kept different IOM updates, dated IFPRI reports, Sudan & Nubia journal issues and distinct newsletter contributions separate. The sorghum pair still needs author/date and hosted-file identity verification despite apparently matching local drafts; no guessed author or merge. Full evidence, before/after snapshots and pending leads: local deliverables/library-next-audit-changes.json, library-next-source-inspection.json and library-next-audit-report.md. Bilingual production receipt follows deployment in library-next-audit-live-receipt.json, including checks of the five unchanged flagged cards. Originals untouched; no full reading of the long volumes claimed. Acquisitions remain paused.


## Historical Library audit — duplicate/byline batch 4, 1 January 2027

User requested continued checks while preserving the five unresolved flags and pausing acquisitions. Catalog commit cb0d3159e339e4fae0cd76af892c6b66e2fe10de changes 659→655: four verified duplicate pairs merged, two other existing records repaired, 649 records exactly unchanged. All five previously unresolved records remain exactly unchanged.

Merged:
- The October 2021 updated first NDC pair. Both identify the same update, not separate NDC editions. Original UNFCCC PDF linked; storage-folder date is not publication date.
- The Old Dongola mosque paper pair. Original publisher offprint and institutional archive confirm Artur Obłuski, Włodzimierz Godlewski, Wojciech Kołątaj, Stanisław Medeksza and Cristobal Calaforra-Rzepka, 2013, PAM22 (Research2010),248–272. Removed Richard A. Lobban Jr. attribution and unsupported cathedral shorthand; summary distinguishes proposed conservation from completed works.
- The Red Sea surface-temperature preprint pair: both arXiv1912.05657v3. Preserved 18October2020 posting versus 20October2020 manuscript date; not merged with later journal edition or first2019 version.
- Remaining Lost Nubia alias: same John A. Larson 2006 OIMP24 book and institutional PDF. Existing canonical identifiers retained.

Other repairs:
- Sudan transport map: United Nations Department of Field Support, Cartographic Section, Map4458Rev.2, March2012, replacing Alan Pearce. Historical boundary disclaimers retained; not presented as current transport-condition evidence.
- Kingdom of Kush/Fourth Cataract report: Geoff Emberling and Bruce Williams (PartI), Carol Meyer (PartII), Randy Shonkwiler (PartIII), published2010 on the2007 field season. Local bundle includes additional separately authored material, which is not attributed to these four. Removed Gaaserud attribution. External author-upload record may require sign-in; no reproduction rights inferred.

The two ERF Renaissance documents remain separate: PRR40 (seven authors,July2022) versus PolicyBrief99 (four authors,November2022). The two sorghum local PDFs have identical normalized text but lack an inspected author/title page; hosted-file identity remains unproven, so their catalog cards remain unmerged. The Royal Baths brochure is already correctly credited to SimoneWolf/Hans-UlrichOnasch/KéréArchitecture, January2016. Its colophon does not identify the separate pyramids card; that possible match was narrowed and left untouched before mutation.

No new sources, PDFs/images or articles; originals untouched. Local before/after manifest and evidence: deliverables/library-batch4-audit-changes.json, library-batch4-source-inspection.json, library-batch4-duplicate-evidence.json and library-batch4-audit-report.md. Independent bilingual production receipt follows deployment in library-batch4-audit-live-receipt.json, including all five preserved flagged cards. Long works were not fully reviewed. Acquisitions remain paused.


## Friday research review — 1 January 2027

The 30 December 2026 recurring brief directs qualifying catalogue acquisition as the normal workflow. The later 1 January audit records an owner-directed temporary acquisition pause. Preserve the five unresolved historical flags and hold the three verified publisher reports as ready-to-add candidates in [the source ledger](LIBRARY_SOURCES.md). Both live catalogue editions showed 655 records. This review records evidence and proposed wording; live article revision requires the applicable approval.

### B07 — Education and industrial development

Publication date to preserve: 28 December 2026. Current editions: [English](https://kandaka.com/development/sudan-education-superpower/) and [العربية](https://kandaka.com/ar/development/sudan-education-superpower/).

| Existing passage | Evidence and proposed treatment | Review state |
| --- | --- | --- |
| 2027–2036 delivery plan — December 2026 Transitional Education Plan financing and projected reach | The [UNESCO Cairo review](https://www.unesco.org/en/articles/successful-review-cairo-puts-sudans-transitional-education-plan-track-decisive-final-year?hub=701) already cited in B07 reports that partners supported 2.1 million learners in January–September 2026. That observed programme tally is distinct from projected 2027 reach of just over two million of 7.5 million. UNESCO reports US$580 million cost and a US$394 million shortfall. The accessible documents still do not show whether the US$38.25 million BRIDGES award is included in UNESCO’s financing total. The [December REALS screening plan](https://www.unicef.org/sudan/reports/reals-restoring-education-and-learning-sudan-1) is a safeguard document for proposed activity. | Retain existing figures and scope. BRIDGES correction gate remains unmet. REALS remains a lead. |
| Training availability and language — local-language bridge and technical English proposal | [UNICEF White Nile, 9 December 2026](https://www.unicef.org/sudan/stories/building-skills-shaping-futures-sudan) describes actual vocational training at Kosti, including welding, electrical installations and mechanics. It provides no verified instruction-language or open-seat breakdown. | Context for dated addendum. Local-language and technical English recommendations remain proposals. |
| Regional centres, industrial capacity and paid apprenticeship recommendations | [REACH employer brief, 22 December 2026](https://repository.impact-initiatives.org/document/impact/52b75240/Productive-Economic-Pathways-for-MSMEs-Dec2026.pdf), pp. 1–2, 11, gives an indicative basis for testing workshop and milling placements. 49% of surveyed firms in each of carpentry/metalwork and milling/pressing reported hiring in the previous 12 months. [REACH Kordofan snapshot, 30 December 2026](https://repository.impact-initiatives.org/document/impact/d1e289d6/Labour-Livelihood-and-Markets-Snapshot-Final-V2.pdf), pp. 1, 11, documents irregular work and regional constraints. These reports do not verify paid apprentice slots, available equipment or retained employment. They partly use the same labour assessment. White Nile examples are individual accounts, not cohort outcomes. | Addendum prepared for review. Keep the locality audit and six- and twelve-month graduate follow-up proposed in B07. |

**Proposed English addendum — evidence reviewed 1 January 2027**

Recent field evidence gives Sudanese colleges a starting point for testing paid placements. In a REACH brief covering nine states, 49 percent of surveyed firms in carpentry and metalwork and 49 percent in milling and pressing said they had hired in the previous 12 months. REACH’s North and South Kordofan snapshot describes dependence on irregular work. Colleges should confirm which workshops can offer safe paid placements and count working equipment before setting intake. UNICEF reports practical training in welding, electrical installations and mechanics in White Nile. Its programme account provides examples of skills and individual experiences. The available reports do not establish instruction languages, placement capacity or six- and twelve-month employment outcomes. [REACH employer brief](https://repository.impact-initiatives.org/document/impact/52b75240/Productive-Economic-Pathways-for-MSMEs-Dec2026.pdf) · [REACH Kordofan snapshot](https://repository.impact-initiatives.org/document/impact/d1e289d6/Labour-Livelihood-and-Markets-Snapshot-Final-V2.pdf) · [UNICEF White Nile](https://www.unicef.org/sudan/stories/building-skills-shaping-futures-sudan)

**ملحق عربي مقترح — روجعت الأدلة في 1 يناير 2027**

تقدم الأدلة الميدانية الحديثة نقطة انطلاق للكليات السودانية لاختبار فرص التلمذة المهنية المدفوعة. ففي موجز لمنظمة ريتش شمل تسع ولايات، أفادت 49٪ من المنشآت المستطلعة في النجارة والأعمال المعدنية و49٪ في الطحن والعصر بأنها وظّفت خلال الاثني عشر شهراً السابقة. وتصف لمحة ريتش عن شمال كردفان وجنوبها الاعتماد على العمل غير المنتظم. وقبل تحديد أعداد المقبولين، ينبغي للكليات التأكد من الورش القادرة على توفير تدريب عملي آمن ومدفوع وحصر المعدات العاملة. وتوثّق اليونيسف في ولاية النيل الأبيض تدريباً عملياً في اللحام والتركيبات الكهربائية والميكانيكا، وتعرض أمثلة على المهارات وتجارب بعض المشاركين. ولا تحدد التقارير المتاحة لغات التدريس أو عدد فرص التدريب العملي أو نتائج التوظيف بعد ستة أشهر واثني عشر شهراً. [موجز ريتش عن المنشآت](https://repository.impact-initiatives.org/document/impact/52b75240/Productive-Economic-Pathways-for-MSMEs-Dec2026.pdf) · [لمحة ريتش عن كردفان](https://repository.impact-initiatives.org/document/impact/d1e289d6/Labour-Livelihood-and-Markets-Snapshot-Final-V2.pdf) · [اليونيسف في النيل الأبيض](https://www.unicef.org/sudan/stories/building-skills-shaping-futures-sudan)

### Other published articles

- **Who Fixes Sudan’s Solar Pumps?** The [REACH drought assessment](https://repository.impact-initiatives.org/document/impact/d517fa05/IMPACT_SDN_Factsheet_El-Nino-relatedtoComposite-Drought-Index_Sudan_November_2026_A4.pdf) gives the maintenance and siting recommendations a regional safeguard: use drought maps to target site visits and verify dry-season water availability and withdrawals before committing to equipment. It supplies no well or pump performance data and does not change the White Nile project figures. Proposed wording for review — “Use the drought map to select sites for field checks. Verify dry-season water availability before sizing the pump or setting a withdrawal schedule.” / «استخدموا خريطة الجفاف لاختيار مواقع التحقق الميداني. وتحققوا من توافر المياه في موسم الجفاف قبل تحديد حجم المضخة أو وضع جدول للسحب.»
- **When Diesel Gets Dearer, Who Pays for Sudan’s Food?** The [REACH Kordofan snapshot](https://repository.impact-initiatives.org/document/impact/d1e289d6/Labour-Livelihood-and-Markets-Snapshot-Final-V2.pdf) gives a third-region comparison for the Gedaref/Atbara price analysis. It does not change either market’s estimates or establish diesel pass-through. Proposed wording for review — “In Kordofan’s monitored markets between July and October 2026, the minimum expenditure basket rose about 40 percent in the north and 46 percent in the south. Coverage changed, and the survey could not isolate the diesel contribution.” / «في أسواق كردفان المشمولة بالرصد، ارتفعت تكلفة سلة الحد الأدنى للإنفاق بين يوليو وأكتوبر 2026 بنحو 40٪ في الشمال و46٪ في الجنوب. وتغيّرت تغطية الرصد، ولم يتمكن المسح من عزل أثر الديزل.»

No revision was approved or sent live. On approval, add the localized revision date and verify both editions while retaining the original publication dates.


## Historical Library audit — batch 5, 1 January 2027

User requested continued Arabic/English duplicate and author checks, retaining the five unresolved flags and pausing acquisitions. Catalog commit d76ad1d8ee44d2f236444070011011e086cfa332 changes 655→651 records: four duplicate pairs merged, one other record corrected, 646 records exactly unchanged. All five original unresolved cards remain exactly unchanged.

Verified merges:
- Bloomberg's railway-planning story and Sudan Railways: identical three-page local captures and same Mohammed Alamin article, 16 July 2021. The capture is partial and publisher full text subscriber-only; it is not a general railway history or evidence of completion. A copyright footer is not a publication date.
- Khartoum 2030: matching 26-page journal copies name both Gamal M. Hamid and Ibrahim Z. Bahreldin. Running footers establish issue3–4–5/2014, pp.35–60; removed undated status and added the missing coauthor. Distinct related2013 report on the university profile was not substituted for this journal edition; 2030 is a planning horizon.
- Taha/Crisis: local21-page original and AfricaBib establish Abdullahi Ahmed An-Na'im, Journal of Ecumenical Studies25(1),Winter1988,1–21. Removed Jacqueline Winders attribution. Taha is the subject, not the author; external link is a bibliographic record, not guaranteed full text.
- The local Republican Thought same-sex-marriage translation file is actually the already-cataloged CMI Women’s Equal Rights paper, SWP2015:5. Identical 28-page text to correctly named copy, hash846c41e223ab389db831bfab86b5a2235c2509b118f2616c0daf16629eb71678. Publisher confirms Samia al-Nagar/Liv Tønnessen and introduction by Asma Mahmoud Muhammed Taha. Removed unrelated ResearchGate link and false subject label, recording the old name as previous_catalog_titles. Hassan El Menyawi's separate same-sex-marriage article is retained.

Additional repair: expanded Mohamed Ahmed to the printed full name Mohamed Abdalla Mohamed Ahmed for the2024 macroeconomic-policy article; added29September2024 publication date,6(3),1–18 and publisherPDF link.2025 upload-path year is not publication date. No new DOI inferred or PDF archived.

Retained pending edition reconciliation: Strangers Everywhere local version prints Greener Journal of Social Sciences3(8),391–398,October2013; repository version prints Greener Journal of Political and Social Sciences1(1),001–008,October2013. Direct comparison returned403, so no equivalence/merge asserted. Other Taha biographies with unverified bylines remain unmerged; local Arabic Second Message of Islam is not evidence for those separate biographies.

No new sources, PDFs, images, articles or original-file edits. Evidence and before/after snapshots in local deliverables/library-batch5-audit-changes.json, library-batch5-source-inspection.json and library-batch5-audit-report.md. Independent bilingual receipt after deployment is library-batch5-audit-live-receipt.json and includes checks of the five preserved flagged cards. Long-text hashing is not a claim of full reading; scopes recorded per file. Acquisitions remain paused.


## Historical Library audit — batch 6, 1 January 2027

User requested continued Arabic/English duplicate/byline checks, preserving five unresolved flags and pausing acquisitions. Catalog commit 3363c8a9cb1a1e242532e618ec5dfcf3752eb386 changes 651→650 records: one duplicate pair merged, four other repairs, 645 records exactly unchanged. All five original unresolved cards remain exactly unchanged.

Merged Living Outside the Wall variants. Both local PDFs and the EPUB-named file (actually PDF) have identical normalized text, hash6da7dd67001a0aeaab8b5f2a1d9ab57fa6cd36a25ab70f73b42f9f02c793af46. Actual paper: Maciej Wyżgoł and Agata Deptuła, Old Dongola wattle-and-daub housing of the Funj period, 2020, DOI10.1163/21915784-20200005. Removed Frank Ryan/colonial Khartoum identity. Institutional published PDF gives109–132; local early-online copy1–24 is separately noted. False old titles retained as previous_catalog_titles, not legitimate aliases.

Other corrections:
- Wind Energy in Sudan for Water Pumping in Rural Areas: Abdeen Mustafa Omer and Siddig Adam Omer, International Energy Journal8(2007),275–284. Removed Kathrina/Maria credit and mismatched ScienceDirect link. Nottingham institutional publication list corroborates citation; RERIC record unavailable during check. No free-full-text guarantee.
- Human Development Report2019: inspected document is the ten-page Sudan country note, institutionally credited to UNDP, not the full global report or a separately bylined Seockhwan Bryce Hwang paper. Parent-report link explicitly labeled as such; no exact-note download promised.
- Sudan Country Report: reidentified as FAO AQUASTAT Country Profile—Sudan, version2015, not a2011 business-risk report by Steven B. Kennedy. Existing FAO bitstream checked in memory and confirms22pages,2015 recommendedFAOcitation. NoPDFsaved.
- Skills/technology development item: Samia Mohamed Nour’s chapter2, pp15–74, DOI10.1007/978-3-642-32811-4_2. Publisher recommended citation2013; first-online17October2012 preserved separately. Record now links to chapter metadata/abstract rather than whole-book page; full access conditional.

No new sources, articles, PDFs/images or original-file changes. Pending uncertain pairs from earlier audits remain unmerged, including sorghum and Strangers Everywhere versions. Before/after snapshots, original five flags and source evidence: local deliverables/library-batch6-audit-changes.json, library-batch6-source-inspection.json and library-batch6-audit-report.md. Bilingual production receipt follows deployment in library-batch6-audit-live-receipt.json, including all five preserved flagged cards. Long-text hashing is not full reading or independent validation of scientific findings. Acquisitions remain paused.


## Library audit batch 7 — 1 January 2027
Existing records only; no new acquisitions, PDF uploads, article changes or original-file changes.
Catalog commit: 68eb4a0bd793686888e142a436d334079998a4b5.

- Merge the duplicate low-resolution Sudan Political Map browser print into UN Map 4458 Rev.2 (March 2012). The June 2021 browser timestamp is not a new map edition. Official UN record retained: https://digitallibrary.un.org/record/722494
- Identify Black Kings material as Krzysztof Grzymski's April 2008 AJA 112(2) book review, not a whole book by David A. Price. Book authors Bonnet and Valbelle remain distinct from reviewer. DOI 10.3764/ajaonline1122.Grzymski; https://ajaonline.org/book-review/553/
- Correct El-Khiday to the seven printed chapter authors: Sandro Salvatori, Donatella Usai, Mohamed Faroug Abdelrahman, Antonietta Di Matteo, Paola Iacumin, Veerle Linseele, Mongeda Khaleb Magzoub. Chapter in The Fourth Cataract and Beyond (2014), pp. 243–257; Anderson and Welsby are volume editors. Author-upload link may require an account: https://www.academia.edu/8007341/Archaeology_at_El_Khiday_new_insight_on_the_prehistory_and_history_of_Central_Sudan
- Correct B 500's location to Jebel Barkal. Remove unsupported Dean Buonomano credit. No visible byline/date verified; PDF metadata naming Timothy Kendall is insufficient to establish authorship. Hosted EPUB identity remains unverified. This additional explicit byline limitation is not a resolved attribution.
- Confirmed Joseph Lafayette Gaston's printed byline; left it unchanged. No matching original established for Advances on Remote Sensing; no speculative correction.
- English and Arabic descriptions revised together. Five pre-existing unresolved flagged objects preserved byte-for-byte under JSON serialization. 645 existing records unchanged; 650 -> 649 records through one duplicate merge.

Local evidence/manifest: deliverables/library-batch7-source-inspection.json and library-batch7-audit-changes.json. Production verification recorded separately in library-batch7-audit-live-receipt.json. Continue auditing remaining records; do not represent the full catalog as cleared. Keep acquisitions paused.


# Kandaka Library audit — batch 8

649 -> 648 records: one duplicate pair merged and four other existing records corrected. 643 records remain unchanged, including all five original unresolved flagged records. No acquisitions, uploads, articles or changes to original OneDrive/Calibre files.

- Merge Sahel Rail: Connecting the Sahel by Rail into existing West and East Africa Linked by OIC Rail Project. Local two-page PDF reproduces the title and news text of the Arab News report of 24 November 2017, updated 25 November. Newberg/Waldman credit removed. It reports a proposal, not a feasibility study or evidence of completion. https://www.arabnews.com/world/west-and-east-africa-linked-by-oic-rail-project-1198586
- 25th Dynasty: Jeremy Pope, UCLA Encyclopedia of Egyptology, 2019; version 1 December 2019, institutional publication date 27 December. Local byline and full institutional PDF agree. Replaces Jason Test. https://escholarship.org/content/qt69w5x557/qt69w5x557.pdf
- The Kingdom and Civilization of Kush in Northeast Africa: William Y. Adams, Civilizations of the Ancient Near East II, 1995, 775–789. Local printed byline verified visually; correct northeast-African scope and remove Mark Twain credit. University bibliography corroborates chapter identity; link is not full text. https://piccionep.people.charleston.edu/kush270/hist270biblio.html
- Master Architects of Ancient Nubia: Space-Saving Solutions in Middle Kingdom Fortresses: Carola Vogel, 2010, PAM Supplement Series 2.2/2, 421–430. Local printed byline and pagination verified visually, bibliography corroborates year; replaces James Watkins and generic pyramid/city scope. DOI identified in bibliographic citations, but resolver full-text access not confirmed: https://doi.org/10.31338/uw.9788323533429.pp.421-430
- Meroe: A Civilization of the Sudan: P. L. Shinnie, 1967, replaces Donna Kornhaber. The four-page local file is a download-promotion sheet with unrelated snippets, not a book or reliable excerpt. Entry explicitly bibliographic only; no full reading or exact local book edition claimed. 1967 Thames & Hudson and Praeger editions distinguished in citation. https://openlibrary.org/books/OL5588049M/Meroe_a_civilization_of_the_Sudan.

English and Arabic summaries, author credits and access limitations corrected together. Prior false titles retained as audit history, not independent works. Full before/after records in library-batch8-audit-changes.json; source inspection in library-batch8-source-inspection.json. First twelve pages/last page extracted where applicable; this is not a claim to have read all long documents.

Tarikh variants inspected but not merged: edition/scan reconciliation remains pending. No speculative author edits to these records. The five original unresolved flags remain unchanged; B500's separately documented byline limitation also remains unresolved. Wider audit continues; acquisitions paused.

Catalog correction commit: 3a5005c2a27d91c9cb8e1cb1986fb41a92fac538


# Kandaka Library audit — batch 9

648 -> 647 entries: one duplicate anthology record consolidated, three other records repaired. 643 original records unchanged, including exactly the five pre-existing unresolved flagged objects. No acquisitions, article work, PDF/image uploads or original OneDrive/Calibre edits.

Housing consolidation: The Politics and Architecture of Housing in Postcolonial Sudan local file is the full 110-page 2014 ARC PEACE anthology Architecture and Planning under Different Political Systems, not a separately bylined Sudan monograph by Abdalla Ahmed Abdalla. Its printed contents, titlepage and imprint match the work already cataloged; the other local/official website version is 120 pages with different layout/pagination and additional website production credits. Consolidated at work level, not claimed byte-identical or exhaustively text-equivalent. Full-text vocabulary overlap was 0.974642, a supporting similarity check only. Book editor Dick Urban Vestbro; website editor Oscar Margenet Nadal. Peter A. Makachia wrote the African-city housing chapter, Osman M. Elkheir the Omdurman/Khartoum chapter. Canonical year corrected from2015 to printed2014. Page-layout distinction retained.
Source: https://arcpeaceinternational.org/wp-content/uploads/2019/04/Architecture_and_planning_under_different_political_systems.pdf
Local evidence: library-batch9-housing-evidence.json and rendered title/colophon pages.

TexMeroe repair: author Elsa Yvanez, not Zander Brumbaugh. Publisher fulltext is ten pages, Sudan & Nubia24,282–291. Printed issue year2020 preserved, while the University of Copenhagen author record cites2021; neither difference nor upload URL is silently treated as an exact publication date. Summary now distinguishes selected project cases/elite-biased material from universal claims about Meroitic dress.
Sources: https://www.sudarchrs.org.uk/wp-content/uploads/2021/10/SARS_SN24_Yvanez.pdf
https://researchprofiles.ku.dk/en/publications/building-textile-archaeology-in-ancient-sudan-the-example-of-the-/

Tarikh records remain separate manifestations:
- Existing SIIASI link identifies selected English chapters translated by Muhammad Shareef of Abd al-Rahman al-Sa'di's chronicle. Translator role added; the page does not prove a separately announced complete translation is available.
- Existing miscredited Arabic record corrected to al-Sa'di; Arabic text edited by O. Houdas with Edm. Benoist, Paris Ernest Leroux1898. Visually verified local titlepages and CCFr record corroborate. Clarkson Potter removed. Scan lengths337/339/331 differ; no completeness claim, no scan merge, no wholesale reading claim.
Both summaries explicitly identify West Africa (Mali/Songhay/Timbuktu/Djenne), not a history of the modern Republic of Sudan or the Nile. Retained as existing contextual references; not newly acquired Sudan sources. Arabic edition bibliographic link distinguished from partial-English fulltext links.
Sources: https://siiasi.org/digital-archive/shaykh-muhammad-shareef/tarikh-as-sudan/
https://ccfr.bnf.fr/portailccfr/ark:/16871/0019461487

English and Arabic corrected together. Audit evidence: library-batch9-source-inspection.json (selected front/back matter only), library-batch9-housing-evidence.json and library-batch9-audit-changes.json. Expected production cards and subsequent bilingual receipt saved separately.
The five original unresolved entries remain exactly unchanged; B500's separately documented byline uncertainty remains. Other Taha/Statues cards lack identified originals and were not guessed from subject similarity. Acquisitions remain paused; catalog-wide clearance is not claimed.

Catalog correction commit: 794c9335d3d7727efe6419f43b5cc26bf2be6675


# Kandaka Library audit — batch 10

647 -> 646 entries. One duplicate pair merged; six other records repaired. 639 original records unchanged, including all five pre-existing unresolved flagged objects. No new acquisitions, files archived, article edits or original OneDrive/Calibre changes.

Verified duplicate: merge Kerma et Méroé: Cinq siècles de civilisation soudanaise (false Mark Twain credit) into existing Kerma et Méroé: Five Lectures on Sudanese Archaeology. Local 55-page PDF and mission-hosted original agree on actual French title Cinq conférences d’archéologie soudanaise, five authors, contents and January2006 colophon/legal deposit2005. False five-centuries title retained as prior catalog history, not a valid alternate publication title. Existing canonical credits and rights retained.
https://kerma.ch/documents/Publications_PDF/Cinq_conferences.pdf

Other repairs:
- Gold investment slide deck: printed Dr.M.AbuFatima, GRAS/Ministry of Minerals, not ElinaChow. Local28slide copies have matching normalized text; they do not create two catalog records. The existing2017 context is retained, exact presentation date unverified. Historical promotional statistics and legal statements are not current investment advice. Embassy source indexed but direct web retrieval failed.
https://www.sudanembassybj.com/PDF/Sudan%20Mineral%20Potential%20%20%20%20-Mar15_2017.pdf
- Formation of the Sudanese Mahdist State: actually HeatherJ.Sharkey's2012 book review of KimSearcy, Review of Middle East Studies46(1),143–145; not a whole book by MarshaCollier or Searcy. Local5page repository PDF includes2wrapper pages and parts of neighbouring reviews; Sharkey's printed signature confirmed at beginning of145. Publisher2016online date preserved separately from2012issue. Summary now reflects the review's qualifications rather than endorsing every claim of the reviewed book. No separate Searcy book acquired.
https://doi.org/10.1017/S2151348100003311
- The Nubian Exodus: HassanDafalla,1975,C.Hurst with Scandinavian Institute of African Studies. Printed title/copyright and contents verified; JamesW.Sire removed. Insider administrative perspective stated; catalog link not promised fulltext.
https://www.africabib.org/rec.php?RID=750196777
- Mahdist bibliography: AhmedIbrahimAbuShouk,1999,SudanicAfrica10,133–168; not Mark/MaryWillenbrink. AfricaBib and journalissue contents corroborate. Fullarticle not retrieved; summary limited to bibliographic abstract and metadata. OriginalJSTORstable25653329 retained as original_source.
https://www.africabib.org/rec.php?RID=21237219X

Near-title pair deliberately retained:
- The Anglo-Egyptian Sudan -> Gleichen-edited1905 compendium,Vol.I only. Local EPUB OPF identifies Gutenberg74584 and correctbooktitle/editor; Gutenberg title/imprint confirms1905. Ebookrelease15October2024 is not originalpublicationdate. Colonial officer-authoredcompilation, not BeatriceShorts.
https://www.gutenberg.org/ebooks/74584
- Anglo-Egyptian Sudan -> ForeignOfficeHistoricalSection handbook98,1920,HMSO; G.W.Prothero generaleditor. Local183page title/editorialnote andLibraryCongressscan identify differentwork. Neither book can be a retrospective history through1956. No merge inferred from similar titles. Previously hostedEPUB byteidentity not established; source links replaced with identified institutional originals.
https://www.loc.gov/resource/gdc.a22000955/?st=gallery

English and Arabic credits, summaries, dates and access limits corrected together. No unverified expansion of initials or personal names. Local PDF evidence in library-batch10-source-inspection.json, EPUB metadata in library-batch10-epub-evidence.json, before/after and five preserved flags in library-batch10-audit-changes.json. Long documents inspected through stated selected front/back matter, not full reading. Short-document text hashing is not full scholarly verification.

Ancient Nubia and Kush is a13page classroom slideshow with no verified visible author; no CarmineGallo correction guessed yet. Additional uncertain Taha/B500/Statues sources remain as previously documented. Preserve five original identity flags and pause acquisitions. This batch does not clear the entire catalog.

Catalog correction commit: 61e6646a5830f7e4941ba058cd260b9c992e7d10


# Kandaka Library audit — batch 11

646 -> 645 records. One duplicate pair merged, three other records repaired; 641 original records unchanged, including exactly the five pre-existing unresolved flagged objects. No acquisitions, new PDF/image archives, article changes or original OneDrive/Calibre edits.

Queens merge: Nubian Queens (false alsemo credit) is the identical nine-page text of Carolyn Fluehr-Lobban's Nubian Queens in the Nile Valley and Afro-Asiatic Cultural History, already cataloged. Two local full-text normalized hashes match:
7eeef66c35ed32b5862437a81e5d2f37d7fb694ddcbf062e142fad063dce92b5.
Title/byline and conferenceheading verified. Important date limitation: heading says Ninth International Conference,Boston,20–26August1998; bibliography and text cite2002. Removed unqualified publicationyear1998 and retained event_date1998 separately. Revision date and later proceedings identity unverified. Source is explicitly a third-party copy, not an institutional original or a redistribution licence:
https://africanhistory.yolasite.com/resources/Nubian%20Queens.pdf
Local evidence: library-batch11-queens-evidence.json.

Nile Bride repair: Ghada Abdel Hafeez, not ManfredB.Steger/RaviK.Roy. Local repository wrapper and printed byline verify2018,Dotawo5,167–191,Article1. Fairfield source corroborates. Summary now identifies feminist interpretation of two Nubian writers and distinguishes literary myth from proof of historical sacrifice; no new PDF archived.
https://digitalcommons.fairfield.edu/djns/vol5/iss1/1/

Cultivating repair: Sara Toth Stub, Archaeology71(3),May/June2018,26–31; not FredaMcManus/GillianButler. Local72page file is the full magazine issue; contents and feature byline verified visually. Actual subject Shivta/Negev in Israel, not ancient Sudan. Existing card retitled and geographic limitation made explicit as a comparative reference. No new non-Sudan source acquired. Publisher issue listing verifies topic, not full feature access.
https://archaeology.org/issues/may-june-2018/

Mammisi repair: local9page B561–B560 excerpt explicitly concerns Napata/JebelBarkal, notNaga. Remove unsupported BeatriceShorts credit; do not substitute TimothyKendall as verified author merely because PDF metadata names him. No visible byline/publicationdate verified; PDFcreation2016 is not publicationdate. Existing hosted EPUB identity remains unverified. This is an additional explicit byline limitation, not a resolved authorship claim, and is distinct from the five original identity flags.

Both languages corrected together. Evidence: library-batch11-source-inspection.json, rendered local title/byline pages, library-batch11-queens-evidence.json, complete before/after and preserved flags in library-batch11-audit-changes.json. Selected pages inspected; hashing short documents is not full scholarly validation. Magazine article body extraction has font-encoding defects, so byline/scope/extent were checked visually and against publisher contents rather than claims of exhaustive reading.
The five original unresolved entries remain exactly unchanged. Acquisitions paused; no catalog-wide completion claimed.

Catalog correction commit: 6d5a0021bae6eebe7fd41865da87c906223efce8


# Kandaka Library audit — batch 12

645 -> 644 records: one duplicate pair merged, three other repairs. 640 original records unchanged, including all five pre-existing unresolved flagged objects. No new sources, PDF/image archives, article work or original-file changes.

Verified merge: Sudan National GMO Policy is the same 15-slide Sudan country presentation already cataloged under FAO Technical Consultation on GMOs in Internationally Traded Food Crops. Local normalized full-text hash for both:
0e7bd5a834c36edda54382d4da10c33ac9ce755c706d37e307dfcb8d73b2fefe.
Printed byline Ula Abdelaziz Makkawi, Federal Ministry of Agriculture, matches the FAO original. Policy title is an internal slide heading, not an independent policy publication or complete statute. Historical presentation not a current-law claim.2014 consultation context retained; no exact presentation date inferred.
https://www.fao.org/fileadmin/user_upload/agns/topics/LLP/Presentations/13_Sudan_Final.pdf

Other verified repairs:
- Reconstructing the Meroitic Elite -> LászlóTörök, Kinship and Decorum:(Re-)constructing the Meroitic Élite, MittSAG13(2002),60–84; not Allan MacGregor. Local and publisherPDF agree on byline, issue and pages.The 2001 Hintze Lecture is distinct from the 2002 publication; the 2018 URL upload is not the publication year.The 28-page PDF includes 25 article pages plus journal matter; it is not the whole issue.
https://www.sag-online.de/wp-content/uploads/2018/06/Toeroek2002_KinshipAndDecorum-MeroiticElite_60-84_MittSAG13_small.pdf
- Imperial Extraction at Gebel elSilsila -> Maria Nilsson, Quarrying for Tiberius, conferenceabstract, ARCE 68th Annual Meeting, Kansas City, 21–23 April 2017,70–71; not Catherine Saxelby. The local 104-page file is the whole abstract booklet, not a 104-page paper. The primary cover and printed abstract byline were verified; the Lund institutional record corroborates the presenter and title. Local abstract pages 70–71 were inspected separately from the front matter. The existing Nubian labour/resource claim is unsupported by the abstract and was removed. The Egyptian site is explicit.
https://arce.org/wp-content/uploads/files-imported/documents/2017.pdf
https://portal.research.lu.se/sv/activities/imperial-extraction-at-gebel-el-silsila-quarrying-for-tiberius/
- Amenirdas -> Joslyn Art Museum institutional teaching resource, not DK. The four-page local poster bears copyright 2011; no individual text author is credited. The unknown ancient sculptor is distinct from the modern text author. The museum's official learning resources page lists the Amenirdas Teaching Poster; linked PDF retrieval failed, so the current download's exact identity is not claimed.2011 is the printed copyright context, not a new excavation date.
https://joslyn.org/learn/school-teachers-programs/learning-resources/

English and Arabic author roles, scope and source/access limits corrected together. Local evidence in library-batch12-source-inspection.json and rendered byline/credit pages. Before/after records and the original five flags in library-batch12-audit-changes.json. Selected front/back matter and Nilsson's abstract were inspected; no full reading is claimed for the long abstract booklet. Short-document hashes compare text, not rights or scholarly validity.
Romans and Nubia has no identified corresponding original in the searchedfolder; no author guessed. Prior uncertainties remain. The five original flags are preserved exactly; acquisitions are paused and catalog-wide clearance is not claimed.

Production verification passed: deploy 6b384d02f53f3c3e589be0d1 ready. Public English and Arabic each show 644 cards. All nine expected changed/flagged cards passed title, author, summary and applicable source-link checks; removed duplicate absent. Repository matches catalog commit 389716f9c576ecb3b0667fcec2efe508bf00c98a, with five original flags exactly preserved and 640 original records unchanged. Receipt: library-batch12-audit-live-receipt.json.

Catalog correction commit: 389716f9c576ecb3b0667fcec2efe508bf00c98a

## 2 January 2027 — Suakin editorial queue approval

The owner approved the Suakin article for the Kandaka editorial queue, after Atbara and before Bayuda, with at least 24 hours between these releases. The owner directed a Codex source check and a separate Muse check, correction of any findings, and presentation of a cover for specific owner approval. Publish the approved article and cover together in both languages in the confirmed slot, then verify both editions on production. Use the January 2 entry in `SHARED-WORK.md` to identify the approved manuscript and confirm the queue, and calculate spacing from the actual Atbara production release.

**Status:** Owner approved the article for this queue, subject to the stated checks and cover approval. The January 2 coordination entry and exact manuscript were not available in this workspace at intake. Review, cover approval and the release time remain pending. Two existing Suakin features, `suakin-craftsmen` and `from-suakin-to-the-archive`, are already live and do not establish the identity of this queue entry.

**العربية:** اعتمد صاحب الموقع إدراج مقال سواكن بعد عطبرة وقبل صحراء بيوضة، بفاصل لا يقل عن ٢٤ ساعة بين الإصدارات. يُراجع النص ومصادره بصورة مستقلة، وتُصحّح الملاحظات، ثم يُعرض الغلاف للاعتماد قبل نشر النسختين. يُحدّد النص المعتمد بالرجوع إلى قيد ٢ يناير في سجل العمل المشترك.


# Kandaka Library audit — batch 13

644 records before and after this batch. Four existing records repaired; no duplicate merge verified. 640 original records unchanged, including all five pre-existing unresolved flagged objects. No new sources, Library PDF/image archives, article changes or edits to original OneDrive/Calibre files.

1. The Sudan of the Three Niles was identified as Heather J. Sharkey's May 2000 book review, not a translation by Abdalla Ahmed Abdalla. The local four-page Penn repository file prints her byline and citation: International Journal of Middle East Studies 32(2), 288–290, DOI 10.1017/S0020743800002361. P. M. Holt is translator-editor of the reviewed 1999 book, not the author of this review. The chronicle itself is a different work again. Publisher issue contents and repository search indexing corroborate; direct DOI/Penn retrieval failed in this audit, so free full-text availability is not promised.
https://doi.org/10.1017/S0020743800002361
https://repository.upenn.edu/bitstreams/4c5f7bb3-a6f5-4060-a922-232d7acc421f/download

2. Crops and Wildlife in Sudan matches CBD's first-plan Part II, not a separately authored work by Alan Pearce. The institutional source is Government of Sudan / HCENR; no individual chapter byline verified. Local and CBD files have 23 pages, printed 13–35, with matching opening and closing text; the file begins and ends within discussions. Parent Part I title page gives May 2000 and institutional credits. PDF creation in 2005 is not the plan's publication year. Historical Sudan includes territories later in South Sudan; this is explicitly explained. Keep separate from the later revised NBSAP already cataloged at sd-nbsap-v2-en.pdf. No merge and no claim to have the complete first plan in this file.
https://www.cbd.int/doc/world/sd/sd-nbsap-01-p2-en.pdf
https://www.cbd.int/doc/world/sd/sd-nbsap-01-p1-en.pdf

3. Hydrology of the Nile: existing Springer link is the 2009 chapter The Hydrology of the Nile Basin, by John V. Sutcliffe, in Henri J. Dumont (ed.), The Nile, Monographiae Biologicae 89, 335–364; DOI 10.1007/978-1-4020-9726-3_17. Corrected this linked record, not reidentified it as the different local 1999 book. The 192-page local book The Hydrology of the Nile is by J. V. Sutcliffe and Y. P. Parks, IAHS Special Publication 5, February 1999; Kundzewicz appears as a series editor, not author. Both local title/imprint and publisher chapter metadata verified. Chapter full text not reviewed; summary limited to publisher metadata/summary and access remains conditional. No new record for the 1999 book and no merge.
https://link.springer.com/chapter/10.1007/978-1-4020-9726-3_17
Local comparison: library-batch13-hydrology-evidence.json.

4. Munich report: local file is a four-page event report about Sudanese antiquities, Egyptian art museums and Sudan–Germany archaeological cooperation, not an ethnology-museum exhibition catalogue. No visible author byline or publication date verified. Removed unsupported Donna Kornhaber credit and qualified authorship: PDF metadata names Khalid Muas, while Khalid Musa is named in the narrative as a speaker; neither alone establishes the report's writer. PDF creation in 2012 is not a verified publication date. Existing hosted EPUB identity remains unverified. This added explicit authorship limitation is separate from the five original identity flags.

Checks without mutation:
- David N. Edwards's printed byline on The Archaeology of Sudan and Nubia is genuine: Annual Review of Anthropology 36 (2007), 211–228, first online 6 June 2007. Left attribution unchanged.
- Nubia: Lost Kingdoms of the Nile is a 36-page slide deck with kbrannon in PDF metadata; no verified visible author identified. Do not infer personal authorship from a username or substitute an unrelated book.
- No title/author similarity alone was used to merge records.

Both languages corrected together. Evidence: library-batch13-source-inspection.json, library-batch13-hydrology-evidence.json and rendered title/byline pages; full before/after and five preserved flags in library-batch13-audit-changes.json. Long documents inspected through stated selected pages, not full reading. Five original flags remain exactly unchanged; prior uncertainties remain unresolved. Acquisitions paused and wider audit remains open.

Catalog correction commit: 56e04974deff3af3670f566f359a59cfa53a0ae4


Batch 13 production verification: Production verification passed: deploy 6b393f0323a88dceb45ed6dd ready. Public English and Arabic each show 644 cards. All nine expected changed/flagged cards passed title, author, summary and applicable source-link checks. No duplicate merged in this batch. Repository matches catalog commit 56e04974deff3af3670f566f359a59cfa53a0ae4; five original flagged objects exactly preserved and 640 original records unchanged. Receipt: library-batch13-audit-live-receipt.json.
