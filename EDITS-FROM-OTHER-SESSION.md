# Edits made directly to the published HTML (5–6 Dec 2026) — port these into the book source

These changes were made in the built site. If the site is rebuilt from source, carry them into the source first or they will be lost again.

1. **Chapter 161, Joint Contractures (v1.3)**
   - Byline: Shamsul Hoda · Leonid N. Solomin; cite line "Hoda S, Solomin LN."; JSON-LD author adds Solomin (ORCID 0000-0003-3705-3280).
   - New Section 161.2A "The Orthopaedic Hexapod for Knee Stiffness and Dislocation" (TOC entry, Tables 161.5–161.7, pearls box).
   - Fig 161.3 caption: remove "20 cm above / 12–13 cm below"; refer to Section 161.2A and Table 161.5.
   - Ref 14 → Solomin L, Rokhoev S. Orthopedic hexapod in knee joint stiffness and dislocations treatment. In: Solomin LN, ed. The Basic Principles of External Skeletal Fixation… 3rd ed. Springer Nature; 2026. Ch 136. doi:10.1007/978-3-031-91018-0_136
   - Ref 17 added: Rokhoev SA, Chugaev DV, Solomin LN. Travmatologiya i ortopediya Rossii. 2022;28(2):7-19. doi:10.17816/2311-2905-1756
   - MCQs 11–12, key message, evidence update line, source note.
2. **Privacy page** privacy.html, and a footer line "Privacy & cookies · Licence · Medical notice" on every page (index: extra footer span). Needed for Google AdSense.
3. **Acknowledgements**: expanded Dr Mangal Parihar; added Prof. (Dr) Jayant Sharma (Unique Hospital, Annapurna Nagar, Indore) and Dr Amar B. Soni.

4. Acknowledgements: Prof. Ghassan Salameh affiliation → "Head, Salamehfix Limb Lengthening & Reconstruction Center, Tartous, Syria, and Frankfurt, Germany".

5. Animated author avatar with varied outfits (Dec 2026): 48 outfit variants in avatar/v/hoda_{mood}_{0-7}.png (6 moods x 8 colourways: 0 original, 1 maroon/charcoal, 2 olive/khaki, 3 teal/navy, 4 mustard/brown, 5 sky/grey, 6 white/black, 7 purple/stone; scrubs for pitfall). In every chapter, img.av src -> avatar/v/hoda_<mood>_<(chapterIndex*5+n)%8>.png with style="--d:<negative delay>s". book.css: appended "animated author avatar" block (avbob idle bob, avwave on hover, reduced-motion and print off). Please port into the build templates.

6. Avatar actions (v1.5): img.av gets one of class act-wave / act-walk / act-jump (or none = idle bob), chosen as acts[(chapterIndex + n*3) % 4]; book.css avatar block replaced (avwave, avwalk, avjump keyframes; aside.box overflow visible + flow-root). All HTML now links book.css?v=1.5 for cache-busting.

7. Avatar sounds (v1.6): new avatar/sfx.js (Web Audio, no audio files) loaded with <script defer src="../../avatar/sfx.js"> before </body> on every chapter that has avatars. Click/tap/Enter on an avatar plays a quirky sound by action (jump boing, wave chirp, walk tip-taps, pitfall uh-oh, pearl ding, idle hmm-hm) plus a squash "boop"; double-click toggles mute (localStorage avSfxMuted). book.css: img.av cursor pointer, .av-boop keyframes, focus outline; links now book.css?v=1.6.

8. IMPORTANT, supersedes 5-7 (avatar v2.0): the whole avatar system now lives in ONE file, avatar/avatar.js (outfits, idle bob, flip-book wave/walk/jump from avatar/act/, click sounds, mute). The build only needs to add this before </body> on every page that has img.av:
   <script defer src="{root}avatar/avatar.js?v=2.1"></script>
   Keep avatar/v/ (48 outfit PNGs) and avatar/act/ (flip-book frames). If a rebuild drops it, run: python3 tools/apply-avatar.py

## Merged into the book source (6 Dec 2026)
Items 1–4 and 8 are now in the build, so rebuilds no longer undo them:
- Ch161 co-author (Leonid N. Solomin), section 161.2A and the 2026 references: content/ch161.json v1.5 plus co-author support in gen_reader.py, chapter.py and design.py.
- Acknowledgements (Parihar, Sharma, Soni, Salameh): tools/front_matter.py.
- Privacy footer line and avatar.js on every page with img.av: tools/live_patches.py, run by deploy.sh after every deploy.
privacy.html and avatar/ (avatar.js, v/, act/) stay repo-only; deploy.sh lays the build over the live repo, so they are kept.

## Ch 70A merged into the book source (8 Dec 2026)
The live-only content of Ch 70A (section "Exercises by Frame Segment", the clinic video figures in 70A.3, 70A.4 and 70A.7, and the patient-education animations) is now in content/ch70A.json as "rawfig" blocks, and Ch 70A is off tools/live_owned.txt. Please edit Ch 70A in the book source from now on, not on this page, or the next deploy will overwrite the change.

9. Chapter 69A, Section 69A.4 (10 Dec 2026): Prof. Alexander V. Gubin's answers added. "Section in preparation" box replaced by a contributor box with his photo (img/people/contrib_gubin.jpg, ORCID 0000-0003-3234-8936); 69A.3 imaging sentence now MRI C0–L5 in every patient before the first lengthening; kyphosis paragraph (flexion–extension films, reclination brace, >50°, correction after 16–18 y); new paragraph on Prudnikova/Gubin 2018 sagittal balance; new gold box "Prof. Gubin's spine rules for the limb surgeon"; spine checklist imaging bullet updated; ref 74 Prudnikova OG et al. Hir Pozvonoc 2018;15(4):7-14 (74 references). Port into content/ch069a.json.
10. Chapter 69A, Section 69A.4 (10 Dec 2026): three figures from Prof. Gubin's lecture slides, after the kyphosis paragraph: Figure 69A.S1 (C0–C3 stenosis, CT+MRI, img/fig/gubin_cervical_stenosis.jpg), 69A.S2 (thoracolumbar kyphosis with cord compression, img/fig/gubin_tl_kyphosis.jpg), 69A.S3 (16-year-old, four-level laminectomy with correction and fixation, X-rays and clinical photos before/after, img/fig/gubin_case_decompression.jpg). Patient labels masked and faces blurred. Port into content/ch069a.json; renumber if the S-numbers are folded into the main sequence.

11. foreword.html (10 Dec 2026, late): commit 699cb5b (n142 frames) regenerated foreword.html from an old source and WIPED items 9–10 (bold/italic Shevtsov translation, photo with author, notranslate on Russian). Restored from b3f2a4d and added: Shevtsov portrait (img/people/shevtsov_portrait.jpg), his "word for this book" (EN+RU), full title (ex-Director NMRC TO named after Ilizarov, Honored Scientist RF, Corr. Member RAS, MD, Prof, AAOS), full Kotelnikov reference (Yekaterinburg 2026, pp.5–6), Bari portrait (img/people/bari_portrait.jpg). PLEASE port these into the foreword SOURCE before any rebuild, or take foreword.html out of the build.

9. **New chapter 143A, Atlas L — Clinical Cases from the Bari-Ilizarov Orthopaedic Centre, Dhaka (13 Dec 2026)**: chapters/143a-atlas-l-bari-ilizarov-case-collection/ (index.html + img/bari*.jpg, 82 de-identified images, courtesy Prof. Emeritus Md. Mofakhkharul Bari). Added to index.html quick index and release list, sitemap.xml, and a "Clinical cases · Prof. M.M. Bari" box before the footer in Ch 66, 69, 77, 84, 85, 101, 116, 117, 160, 162 and Atlases B, E, F, H. Port into the build source.

## 2026-12-15 — New section: Orthopaedic Oncology & Limb Reconstruction (live HTML, no content JSON)
- New pages: chapters/087s (section hub + topics open for faculty), 087a–087f (six chapters, 16 original SVG figures, PubMed-verified refs), 087m (Atlas M case format).
- Ch 87: teal box linking to the section; next link → 87S. Ch 88: prev link → Atlas M.
- index.html quick index, chapters/index.html and sitemap.xml updated.
- Generator: /home/claude/onco/*.py (lib.py + ch_a_b, ch_c_d, ch_e_f, hub_atlas). If content JSON is later created, port these pages.

## 2026-12-18 — Home page, "Our contributing faculty" cards
- index.html #contributors-highlight: photos added (files already in img/people/) for Gubin, Rozbruch, Elsheikh, Abdelaziz, Khanfour, Salameh, Qin Sihe and Zhang Yonghong; initials circles for Rölfing (JDR) and Krkovic (MK) until they send photos. Port into the build source.
- Same section: cards added for Prof. G.S. Kulkarni (Patron, first card) and Dr Ruta Kulkarni (after Dr Soni), both marked "in preparation"; new img/people/p_gskulkarni.jpg (crop of asami_gskulkarni.jpg), also used for the Patron entry in contributors.html.

## 2026-12-18 — Edition notice and "Also contributing"
- index.html: new #about-this-edition box after the masthead (AI-assisted framework, being replaced by named authors; working-draft warning; contributors responsible only for their own sections). Keep in any rebuild.
- index.html #contributors-highlight: new "Also contributing" group of 29 cards; "eighteen countries".
- contributors.html: added Mokhovikov (photo img/people/p_mokhovikov.jpg, supplied by him 18 Dec), Lutfi Rashid, Gril & Benulic, Alshehri, Kashoob, Hammouda, Mahajan, Mandal, Madhura Kulkarni.
- Same day: Prof. Jayant Sharma and Dr Amar B. Soni marked "in preparation" (index, contributors); Dr Soni is now AUTHOR (not co-author) of Ch 13 on index, contributors and the Ch 13 author box. The present Ch 13 text is stated to be a working draft, not his writing.

## 2026-12-23 — Genij Ortopedii evidence added to 58 chapters (live HTML, branch genij-ortopedii-evidence)
- Each chapter's "Evidence Update" section has a new sub-heading "Evidence from the Kurgan journal Genij Ortopedii" (id="go-kurgan"): findings in the author's own words, an optional teal box, and a "Change, 23 December 2026" line. Ch 161 had no Evidence Update section, so one was added before References.
- New references appended to each chapter's list (Vancouver; DOIs checked against the journal's own article pages; pre-2015 papers cited by journal URL, "[in Russian]"). The "Vancouver style. N references." count line was updated.
- Data and idempotent inserter: tools/genij/go_content.py (text per chapter), tools/genij/go_refs.py (references), tools/genij/go_apply.py (skips chapters already carrying id="go-kurgan"; set ROOT before running). PORT INTO THE BOOK SOURCE before any rebuild, or re-run go_apply.py after it.
- Prof. Solomin's and Prof. Kirienko's papers were left out on purpose.
- Same day: ten original SVG diagrams (id="go-fig", one per chapter) added after the Genij Ortopedii bullets in Ch 11, 66, 79, 81A, 82C, 85, 101, 106, 155, 162. Generator: tools/genij/figlib.py + figs.py; inserter tools/genij/insert_figs.py (idempotent). Port with the rest.

## Genij Ortopedii port (23 Dec 2026) — status and how to carry it into the book source
- Live content (commits 2d66ffc, 25e786b, cdcb0be): 58 chapters carry `<h3 id="go-kurgan">Evidence from the Kurgan journal Genij Ortopedii</h3>` inside Evidence Update (Ch 161 got a new Evidence Update before References); 184 Vancouver references appended; 10 original SVG figures `<figure id="go-fig">` (Figs 11.9, 66.31, 79.10, 81A.5, 82C.6, 85.16, 101.47, 106.11, 155.6, 162.7).
- Added today: each go-fig now has an anchor `<a id="fig-X-Y">`, and all 10 are in list-of-figures.html (1,966 figures).
- **Rebuild-proof**: after ANY rebuild or deploy run `tools/genij/reapply.sh` (go_apply.py → insert_figs.py → lof_patch.py; all idempotent; prints 58 and 10). Add it to deploy.sh after tools/live_patches.py.
- Porting into content/chNNN.json: per chapter, take the text from tools/genij/go_content.py (keyed by chapter folder) and the refs from go_refs.py; add an "Evidence Update" sub-block with tools/addsec.py, append the refs, add the SVGs from tools/genij/figs.py as figures; then chapter.py + register.py, build_site.py, deploy.sh, and confirm reapply.sh reports "skip" for all (= already in source).
- CAUTION: the latest book-source backup on Drive is book_source_2026-12-08 (folder 1u7rHxxOQDRRq95zkxzYDhRQwQXLitG4r). About 200 commits of live-HTML edits since then (hinge/strut re-renders, faculty videos, Ch 161, contributors…) are NOT in that source. Do not run build_site.py/deploy.sh from it until those are ported, or they will be wiped — the live repo is currently the master copy.
- Later: redo the 10 SVGs as anatomical 3D renders to the house standard (atlas bones, safe-zone wires, real post hinges/U-hinges), same content and citations.
