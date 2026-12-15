# SoleTasker marketing website — mandatory maintenance rules

**Applies to every human and AI contributor, including Claude, ChatGPT and coding agents. Read this before editing anything.**
Baseline: merged main after PR #32 (c54fab26), 2 December 2026. This is a maintenance contract, not a redesign brief.

Production marketing domain: https://soletasker.com.au
Repository: `osullivancal-collab/soletasker-landing`
Application: `osullivancal-collab/soletasker-app` (separate repository and release).

## 1. Authority, scope and collaboration

- MUST read this README, inspect current main and relevant open pull requests before work. Current user-approved instructions override this document only for the explicitly authorised scope. Update this README when an approved decision changes a permanent rule.
- Current approved main is the implementation baseline, not an old screenshot, chat, preview or branch. `REDESIGN_DIRECTION.md` and `SEO_PRESERVATION.md` are historical design/SEO references; this README takes precedence where they conflict. Their dated product claims, redesign permissions, old colours, trial assumptions and technical audit findings must not be restored without verification.
- Change only the requested area. A subtext change is not permission to rewrite headings, alter layout, change a CTA, change prices or redesign a page. No speculative improvements or unrelated cleanup. If a linked component must also change to preserve consistency, disclose it.
- Use a branch and a narrowly scoped PR. Read the latest main, check for concurrent Claude/ChatGPT work, compare the exact diff and re-check mergeability and head commit before merge. Never overwrite another developer's work. Merge only with explicit approval for that PR/change. No direct production pushes, force pushes, unrelated project creation or unapproved deployment/rollback.
- Never edit the app, database, Stripe, email automation or DNS as collateral work for this website. Verify product truth with the app read-only or with the owner. Coordinate changes that cross repositories; one owner per repository.
- Never run historical `scripts/patch_*.py`, `scripts/apply_*.py` or the Lovable update workflow against current main without reviewing their entire effect and explicit approval. They were written for earlier versions and may undo newer decisions.
- Record changed files, exact user-visible changes, affected routes, test evidence, known limitations and release status in the PR. Do not claim work is verified without evidence.

## 2. Locked visual identity

The approved homepage (`index.html`) is the reference, with `trade-page.css` and `blog.css` providing established page-family styles and `site-navigation.css` controlling shared navigation. Reuse existing components and tokens. Do not import the application's separate design palette or invent a new website theme.

### Typography

| Purpose | Approved font |
| --- | --- |
| Display headings / hero / section titles | Bebas Neue, Arial Narrow, Arial, sans-serif (`--fh`) |
| Body, subtext, buttons and navigation | Nunito Sans, system-ui, sans-serif (`--fb`) |

Existing homepage Nunito Sans weights: 300, 400, 600, 700, 800, 900. Match the equivalent existing section's font size, weight, line height, letter spacing and responsive sizing. Preserve the established uppercase display headings and small uppercase teal eyebrow style. Do not introduce another font, substitute a generic heading font, change casing or alter headline sizes/spacing during a copy-only change. Confirm loaded/computed fonts, not just CSS declarations.

### Colours — marketing website, not app tokens

| Token / role | Value |
| --- | --- |
| Sole brand blue / light-section display headings | #1B2B6B |
| Deep navy / dark sections and footer | #1C2B3A |
| Teal / primary CTA and existing accents | #2CB99D |
| Dark teal / hover and applicable accents | #1E9C83 |
| Light teal | #E6F7F4 |
| Existing secondary blue | #2D5BE3 |
| White | #FFFFFF |
| Light background | #F7F8FA |
| Alternate neutral | #F0F2F5 |
| Primary text | #111827 |
| Mid text | #374151 |
| Secondary text | #6B7280 |
| Muted text | #9CA3AF |
| Border | #E5E7EB |
| Light border | #F3F4F6 |
| Existing status red / light red / amber | #EF4444 / #FEF2F2 / #F59E0B |

Light-section titles use Sole brand blue, with established teal accents. Dark navy sections use white main titles and teal accents. Do not let global heading CSS override dark-section contrast or change the approved blue to grey-blue. Preserve contrast, focus visibility and readability; raise any existing accessibility defect rather than silently rebranding. No arbitrary new blues, gradients, CTA colours or page-specific palettes. Existing intentional product mock colours are not an invitation to recolour marketing UI.

### Layout, components and assets

- Preserve the existing page flow, editorial sections, spacing and established wave/section transitions where present. No unrequested card grids, boxed containers, glass effects, generic SaaS redesigns or decorative gradients. Existing approved cards and product demos may remain.
- Reference content width 1100px; homepage wrapper 32px horizontal padding; fixed header 64px; existing radius tokens 8/14/20/28px. Reuse page-specific responsive overrides rather than imposing a new grid.
- Primary CTA remains teal with established Nunito Sans weight and shape. Preserve CTA placement, hierarchy and destination. Do not add duplicate CTAs without approval.
- Use `/logo.png` as the canonical wordmark; retain original proportions, full opacity and appropriate alt text. Keep favicon and OG assets intact. Do not recreate the logo or use a stale embedded variant.
- Match the approved website's real product screens and existing demo visual language. No fictional interfaces, fake buttons, invented features, stock/AI people or unrelated illustrations. Use actual app screenshots where possible; faithful HTML demonstrations may remain when verified. Use believable Australian trade examples; do not restore rejected C-curve breaker jargon or RCD-test example in the homepage demo (the approved example includes sending an invoice).
- Hero device theme toggle, where present, affects the device mock only, not the entire website. Preserve waveform, demo and review interactions. No new autoplay noise, unnecessary motion or expensive assets. Respect reduced-motion preferences in new/changed motion.
- Compare before/after screenshots for affected sections on mobile and desktop. Check wrapping, colour, actual font, alignment, spacing, logos, tap targets and overflow. Do not call a static mock or code inspection a visual test.

## 3. Navigation — one site, one contract

All 18 public pages must have equivalent working header navigation, including desktop and mobile variants and Privacy and Terms. All 18 public pages MUST have the same full footer, including Privacy and Terms. The homepage footer is canonical. Standalone email signature templates are not public marketing pages.

### Header

Homepage order: How it works, Use Cases, Trades, Resources, Pricing, FAQ, Contact us; logo returns home, Log in opens the app. Resources contains Blog (/#blog-preview) and Compare job management apps (/compare/tradify-servicem8-alternative/). Job intake remains in the footer, not the header. Keep equivalent destinations on marketing pages and preserve keyboard access and burger/dropdown behaviour.

- `site-navigation.css` is the shared navigation override, loaded after page-specific CSS on the marketing pages. Desktop Trades must align with neighbouring links; mobile Trades must expand to a vertical list, not an inline row. Preserve 1050px/1051px shared breakpoint, scrolling mobile menu, 64px header, accessible expanded states, focus and dismissal.
- Test every dropdown option and the last item on short mobile screens. Do not replace links with spans, inert labels, empty hrefs, JavaScript-only destinations or placeholder anchors.
- All eight trade destinations in order: Electricians `/electricians`, Plumbers `/plumbers`, Builders `/builders`, HVAC technicians `/hvac`, Solar installers `/solar-installers`, Carpenters `/carpenters`, Landscapers `/landscapers`, Painters `/painters`. No non-clickable All tradies/All trades placeholder. Add or remove a trade only through an approved site-wide update.

### Footer (same labels, order, links and styling everywhere)

| Column | Exact label | Destination |
| --- | --- | --- |
| Navigate | Use Cases | /use-cases |
| Navigate | Compare job management apps | /compare/tradify-servicem8-alternative/ |
| Navigate | How it works | /#workflow |
| Navigate | Job intake | /#intake |
| Navigate | FAQ | /#faq-page |
| Navigate | Contact us | /contact/ |
| Navigate | Pricing | /pricing |
| Navigate | Blog | /#blog-preview |
| Built for | Electricians | /electricians |
| Built for | Plumbers | /plumbers |
| Built for | Builders | /builders |
| Built for | HVAC technicians | /hvac |
| Built for | Solar installers | /solar-installers |
| Built for | Carpenters | /carpenters |
| Built for | Landscapers | /landscapers |
| Built for | Painters | /painters |
| Legal | Privacy Policy | /privacy |
| Legal | Terms of Service | /terms |
| Legal | Contact Us | /contact/ |
| Legal | FAQ | /#faq-page |
| Sign Up | Get Started | https://app.soletasker.com.au/signup |
| Footer branding | View our Google Business Profile | https://maps.app.goo.gl/6GWXY6aW7zGetMuu5?g_st=ic |

Keep Sign Up commercial text and copyright/tagline identical across pages. The duplicate Contact/FAQ entries are intentional in the approved footer. Do not remove, rename or reorder options without approval. Current footer has 22 link instances per page (396 across 18 pages); update the expected counts when authorised changes add pages/links. The Google Business Profile link appears beneath the copyright line with the decorative official Google G and existing footer link typography; retain the exact owner-supplied public Maps URL. Do not use the review form link in the public footer.

**Known architectural debt:** footer markup is currently duplicated in 18 HTML files. An identical snapshot does not eliminate drift. Until a shared static build-time template is implemented, any footer edit MUST update every public page and compare all footer blocks for equality. Any header edit MUST review all header variants and shared stylesheet. Preferred future improvement: one shared build-time header/footer source with static crawlable anchors and an automated parity check, as a separate approved change. Do not hide important links behind client-side injection or introduce a framework/build migration casually.

### Functional destinations and blog

- Logo/home -> `/`; login -> `https://app.soletasker.com.au`; signup-intent buttons -> `https://app.soletasker.com.au/signup`. Do not send signup traffic to login.
- Homepage deep links: `#workflow`, `#intake`, `#faq-page`, `#blog-preview`. Test from homepage and other pages, including directly loading the URL, repeated clicks, scrolling past the fixed header and browser back/forward. Keep valid section identifiers in the URL; never erase the hash after scrolling. Shared interaction logic lives in site-navigation.js. FAQ is initially hidden and must be revealed when linked.
- Footer Blog always opens the homepage three-story carousel, **not** the first article at `/blog`. Preserve the existing story URLs: `/blog`, `/blog/voice-first-entry/`, `/blog/choosing-job-management-software/`. Test previous/next, count, touch swipe, keyboard access, all story links and return navigation. When a blog is added, update the carousel, sitemap and relevant internal links; test first and last cards. Do not change the first article's indexed URL into a new blog index without an approved SEO migration.
- Verify every real destination, not just the presence of an href. Check clean paths, nested page relative paths, redirects, anchor visibility, click handlers and mobile scroll. For external app links verify arrival at the intended entry page without creating accounts or making purchases unless authorised.

## 4. Page inventory and routing

Source of truth for public marketing URLs: `sitemap.xml`, `vercel.json`, current files and actual deployment. Current 18 pages:

| URL | HTML |
| --- | --- |
| / | index.html |
| /use-cases | use-cases.html |
| /pricing | pricing.html |
| /contact/ | contact/index.html |
| /compare/tradify-servicem8-alternative/ | compare/tradify-servicem8-alternative/index.html |
| /blog | blog.html |
| /blog/voice-first-entry/ | blog/voice-first-entry/index.html |
| /blog/choosing-job-management-software/ | blog/choosing-job-management-software/index.html |
| /electricians | electricians.html |
| /plumbers | plumbers.html |
| /builders | builders.html |
| /hvac | hvac.html |
| /solar-installers | solar-installers.html |
| /carpenters | carpenters.html |
| /landscapers | landscapers.html |
| /painters | painters.html |
| /privacy | privacy.html |
| /terms | terms.html |

Preserve legacy permanent redirects for /air-conditioning and /air-conditioning.html to /hvac. Preserve clean URLs and their existing canonical forms. `email-signature.html` and `assets/soletasker-zoho-email-signature.html` are separate signature templates, not website navigation targets.

## 5. Product truth, copy and terminology

- SoleTasker is voice-first **job and task management software for Australian tradies, sole traders and small trade teams**. Voice capture is the differentiator; task and job management are the core. Reminders are supporting, not the product category. Not a voice notebook or follow-up app.
- Feature-led, factual, concise Australian English. No generic sales filler, vague slogans, pain-heavy copy, forced slang, startup framing or unsupported savings claims. Do not invent a workflow, control, integration or performance promise.
- Preserve established headings and SEO titles unless specifically authorised. Subtext complements its own heading, never repeats it. Hero describes product capabilities; How it works explains the actual voice-first workflow; later feature sections explain individual features. Do not repeat the hero's list in How it works or make Wrap Up the definition of the entire app. No unapproved hero/How it works copy changes.
- Use current accurate product terminology: Home (not Dashboard), Jobs, My Day, voice capture, task assignment, site visits, job intake, Wrap Up, quotes, invoices, SWMS, Xero. Use the app's exact current screen labels when describing UI.
- Voice capture creates structured items for review and save where supported. A job note is not automatically a task. Do not imply automated customer follow-ups; SoleTasker does not offer that as a feature. Do not conflate reminders with task completion.
- Quotes and itemised invoices can be prepared in app; quotes can be sent for acceptance; invoices can be reviewed and sent or invoice drafts pushed to Xero. Verify specific behaviour in current app before changing claims. Do not imply a full accounting system, automatic invoicing, official certificate issuance, route optimisation or enterprise dispatch. Certificate details and SWMS preparation/export must be described accurately; do not promise storage, compliance or signatures without verification.
- Site visits/calendar and My Day task organisation are real features; describe accurately. Do not reinstate old negative marketing about scheduling, dispatch or invoicing or “lightweight” positioning. Necessary factual/legal limitations remain; do not remove them merely to avoid negative words.
- SoleTasker is a web app/PWA, not a native iOS/Android app. No app-store claims. Voice capture and usage/retention claims must match app limits and privacy policy. Do not invent exact quotas or data retention from memory.
- Current repository advertises $29 AUD/month ex GST and a 14-day free trial, no card required. This is the **website baseline**, aligned with the owner-confirmed live 14-day app trial on 14 December 2026. Future trial changes must be explicitly coordinated and verified against the backend, checkout, existing trial users, email funnel and legal terms. Update every visible CTA/FAQ/footer, metadata, schema, terms, marketing material and affected email/app text together when approved. No partial pricing or trial updates.

## 6. SEO and AI-search preservation

- Read `SEO_PRESERVATION.md` as historical search-intent guidance. Current main and approved product truth take precedence over its dated examples. Never restore old titles, outdated “lightweight” copy or old unsupported claims to satisfy a keyword.
- Protect existing page URLs, title tags, H1s, meta descriptions, canonicals, Open Graph/Twitter tags, crawlable text, breadcrumbs, internal links, sitemap and robots unless the task explicitly requires changing them. Homepage title at baseline: SoleTasker — Voice to Task App for Tradies Australia.
- Preserve the existing intent around voice to task, voice-first, Australian tradies, jobs, tasks, sole traders and small teams; naturally describe broader job management, quoting, invoicing, site visits and Xero. No keyword stuffing or fabricated statistics. Maintain meaningful crawlable text on desktop and mobile, not only screenshots or animations.
- Every edited FAQ must match the corresponding visible answers in JSON-LD. Validate JSON syntax, schema claims, application category/platform, prices, URLs and breadcrumbs when affected. Never advertise unsupported capabilities in hidden schema. Do not imply FAQ rich results or ranking guarantees.
- Keep valid robots.txt, sitemap.xml, favicon and og-image.png. Verify all new public pages are internally linked, indexed intentionally, and listed correctly. No accidental noindex/nofollow or robots blocking. Do not claim indexing just because a sitemap entry exists.
- Before any significant approved SEO change, capture Google Search Console baseline if accessible; after release monitor impressions, clicks, queries, indexed pages and average position over 2–4 weeks or longer. Report unavailable GSC access honestly; don't invent rankings or repeatedly rewrite pages in response to daily fluctuations.

## 7. Mandatory verification and definition of done

A successful edit, commit, build, PR or merge does **not** prove the website works. Every contributor must complete the checks applicable to the change and state what was actually tested. For shared navigation/design changes, all public pages are in scope, not just the page in the original screenshot.

### Before editing
- [ ] Read this README, current main, relevant historical guidance and open PRs; identify scope and dependency/duplicate components.
- [ ] Identify approved source of truth, current routes, feature claims, CSS tokens and affected pages. Capture before screenshots for visual work if a browser is available.
- [ ] Record the intended changes and what must stay unchanged.

### Before merge
- [ ] Inspect full diff; no unrequested headings, font, colour, layout, metadata, pricing, app, legal or routing changes.
- [ ] For navigation: enumerate all public pages, verify footer equality, menu labels/order/targets, both header variants, all hrefs, real destinations and anchor IDs. Run automated link/parity checks or an equivalent deterministic check; check page assets and existing redirects. Update inventory when adding pages.
- [ ] For visual changes: verify computed typography, colours, spacing, button styling, contrast, logo and responsive layout against baseline.
- [ ] Test in real browser/preview at representative mobile (~390px), tablet (~768px), desktop (~1440px) and navigation breakpoint (1050/1051px). For navigation changes test every page's menu and every distinct destination, including mobile Safari/iPhone where available. Test scrolling, touch, keyboard, focus, sticky header, overflow and console errors. A screenshot alone is not a click test.
- [ ] Exercise affected interactive demos and adjacent critical flows: FAQ accordion, blog carousel, burger/Trades, logo, Login, signup CTAs, pricing, contact navigation, intake demonstration, Wrap Up/voice demos and other changed interactions. No live form submission, payment, email or customer-data changes without permission.
- [ ] Validate affected HTML/CSS/JS, JSON-LD and build/preview status. For SEO changes check canonical, title, H1, links, robots and sitemap against the baseline. For billing copy confirm production business rules with the responsible app developer.
- [ ] Report results per check (PASS / FAIL / NOT RUN / NOT APPLICABLE) with branch/commit, URLs, browser/viewport and evidence. Fix failures within scope; report unrelated issues separately. No fabricated screenshots, test results or guarantees.
- [ ] Confirm latest base/head, clean diff and explicit merge approval. If a required test is unavailable, do not silently waive it: identify the blocker and obtain explicit acceptance before releasing a functional change. Documentation-only changes do not require UI tests if site files are unchanged.

### After merge
- [ ] Verify the production deployment serves the exact intended commit or equivalent verified release; confirm domain, deployment status and no errors. Do not assume main automatically equals live. If deployment access is unavailable, report merged / production unverified.
- [ ] Repeat a production smoke test of affected routes and key links, mobile and desktop, including the actual destination pages. Confirm new content and no regression. Record evidence and any issue; use an approved targeted fix or rollback if required.
- [ ] Do not label a functional change DONE, LIVE, ALL FIXED or FULLY TESTED until the corresponding evidence exists. Distinguish implemented, static-checked, browser-tested, merged, deployed and production-verified.

## 8. Prevent recurrence — required direction, not existing automation

Prioritise shared build-time header/footer templates, automated footer/header parity and broken-link checks, browser navigation regression tests and production smoke tests. Keep static HTML crawlable and avoid changing public routes. For app work, critical workflow regression tests belong in the app repository under its own approved contract. These checks should eventually be enforced in CI before merge; a README alone cannot enforce them. Until implemented, run and document equivalent checks manually or via tooling. Do not claim CI coverage, browser tests or branch protections exist unless actually verified.

Every future approved design/system change must update this contract and affected shared components in the same PR. Preserve what has already been approved. Do not rely on the owner to discover regressions months later.
