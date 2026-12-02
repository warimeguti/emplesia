# Emplesia website and brand: project log

Summary of the planning conversation with Claude, 26–27 November 2026, updated 2 December 2026. It records what was decided, what was made and what is still open.

## Source material

- **Emplesia Inc. Profile 2026**: organisation details, mission, vision, values, work components, funding partners (saved in this project as text).
- **Guidance for Website Development**: the requested pages: About, Our Work, Our Stories, Publications (blog and amateur video), Connect (saved in this project as text).
- **Photos** (29, in folders): Climate Change Literacy, Emplesia Beginnings, Environment Content Creation, Media Literacy, Organisation Support, Plastic Pollution, Youth Development.
- **Rosa's website content (1 Dec 2026)**: Emplesia_Website01.docx with impact figures, team, board, Our Work text, story captions and contacts, plus a folder of photos (Founding team, Board, On Air, Plastics, THON). This is now the source for page text, with light proofreading.
- **Emplesia blog** (https://emplesia.blogspot.com): 28 posts, Jan 2024 to Sep 2026, archived word for word and imported into WordPress (see below).

## Website decisions

| Question | Decision |
|---|---|
| Audience | **Donors first, then young people** (decided with Rosa, 30 Nov 2026). Replaces the earlier plan that put young people first. The homepage speaks to donors and partners first (credibility, impact, registration, partners, "Partner with us"); young people are the second audience (stories, "Join us" as a member). |
| Who updates the site | Rosa and the young team (content). The developer looks after the code. |
| Platform | **WordPress** on Hostinger (chosen 30 Nov 2026 so the team can post stories themselves). Staging at https://emplesia.jguti.net; move to **emplesia.org.pg** at launch (search-and-replace of the address, new SSL, turn search engines back on). |
| Look | The WordPress site keeps the **same design as the static draft Rosa saw** (colours, fonts, sections, photos). |
| Developer workflow | Custom block theme ("Emplesia") plus a small plugin ("Emplesia Core"). Code is kept in the GitHub repo `warimeguti/emplesia` (see "GitHub" below). Hostinger's Git auto-deploy was set up for the old static draft and must be checked before anything is merged to `main`. Content (posts, pages, photos) stays in WordPress. Functions in the plugin, looks in the theme. |
| Facebook | New blog stories are shared automatically to the Emplesia Facebook page. Quick updates stay on Facebook and can show in a box on the homepage. |
| Design priorities | Phone-first, fast and light on data (PNG data costs), real photos only, no stock images. Fonts are hosted in the theme (no Google Fonts); YouTube videos load only when tapped. |
| Blog content | Copied **word for word** (not rewritten) from the Blogger blog. **Activity posts go to Our Stories; all other posts go to Publications > Blog**; the Madang Lagoon video goes to Video (decided 30 Nov 2026, following Rosa's outline). **Imported into WordPress on 30 Nov 2026.** |
| Search | Site-wide search (decided 30 Nov 2026): search icon in the header (opens a search bar), a search box inside the phone menu, and one on the Stories page. Results show as story cards. |

### What the donor-first audience changes

- **Main action** becomes "Partner with us" / "Support our work"; "Join us" becomes the second action.
- **Homepage order**: hero photo with a line for donors, impact numbers, who we are, our work (three areas), climate feature, latest stories, partners and registration (IPA), youth membership band, footer.
- **Trust signals** move up: IPA registration, board, funding partners, and (if available) annual reports in Publications.
- **Impact numbers** become essential, not optional.
- **Connect** leads with partnering, then membership.

### Banner (home page hero), revised 30 Nov 2026

- Overlay changed from a solid purple panel to a fade (clear at the top, purple behind the text), so the young people's faces stay visible.
- Banner height fits the screen (between 460 and 600 px).
- Eyebrow line "Port Moresby · Madang · Since 2016" (30 Nov), changed to "Port Moresby · Madang · East Sepik" on 1 Dec. On computers it has a dark outline so it stands out on the photo.
- Buttons: on computers "See our impact" (jumps to the impact numbers) + "Join us", because "Partner with us" is already in the header; on phones "Partner with us" + "Join us", because the header button is inside the menu.
- Still to do: replace the line under "This is home." with a proof line once Rosa's numbers are in (e.g. "Since 2016, [000] young people trained in Port Moresby and Madang"); a sharper original of the hero photo if Rosa has it.

## WordPress build (30 Nov 2026)

Live at **https://emplesia.jguti.net** (WordPress 7.1.5, staging). The static draft that was there before is saved in Downloads\Emplesia Website Draft (static) on the coordinator's computer.

**Set-up done**
- Site title "Emplesia", tagline "Em ples ya · This is home", timezone Port Moresby, permalinks "Post name".
- "Discourage search engines" is ON while staging. Turn OFF at launch.
- Sample post and comment trashed. Hostinger AI and Hostinger Reach plugins deactivated (Hub and Tools kept on). Hostinger AI theme can be removed later.

**Theme "Emplesia" (v0.1.1) and plugin "Emplesia Core" (v0.2.0; v0.3.0 from 2 Dec)**, both active. Files: Downloads\Emplesia WordPress\emplesia.zip and emplesia-core.zip (match the live site, checked 1 Dec).
- Theme: block theme built from the draft's CSS; header (with search) and footer; templates for pages, posts, archives, search results (with search box), 404 and a "Text page" template. Light YouTube embed, story filter, phone menu. Single posts show the post's own photos (no duplicate header image).
- Plugin: **Component** (Literacy > Media literacy / Environment literacy > Plastic pollution / Climate change literacy; Youth mentoring and development; Organisational support > Karkar Solwara Warriors / Iringa Reforestation Project / The Healthy Oceans Network) and **Location** (Port Moresby, Madang, East Sepik) for posts; for posts from the old blog, card summaries that skip photo captions and "By NAME" (the "First published on the Emplesia blog" link was removed on 2 Dec). The one-time import tool used on 30 Nov has been removed.
- Small fixes are made in Appearance > Theme File Editor / Plugin File Editor and mirrored in the zips.

**Content**
- Pages: Home (front page), About, Our Work, Stories, Publications, Connect. All blocks valid in the editor; yellow [placeholders] kept where Rosa's details are missing.
- Categories: **Stories** (17 imported + 8 from Rosa's captions, 1 Dec), **Blog** (10, the default category), **Video** (1).
- **28 blog posts imported word for word** (text checked character for character against the archive), with original dates (Port Moresby time), 23 photos in the Media Library (featured image = first photo), component and location. Posts without a photo: Madang Lagoon video, slit-mangrove planting, UPNG cyber laws, online violence, reported cases of cyberbullying.
- Bylines stay as written in the post text; the WordPress author on imported posts is "ClaudeAi" (author names not shown on the site).
- 17 draft photos also in the Media Library (WebP, with alt text).

**Next** (as of 30 Nov; see "Still to do" for the current list)
1. ~~Fill the social media links~~ (done 2 Dec).
2. ~~Put the theme and plugin code in GitHub~~ (done 2 Dec, on a branch); connect Hostinger's Git deploy for the theme and plugin only.
3. Facebook auto-sharing; organisation email; then launch on emplesia.org.pg.
4. Ask Rosa and team to check the sorting of the imported posts.

## Rosa's content added (1 Dec 2026)

Decisions with the coordinator: use Rosa's document as the content; say **4 years** since registration in 2023 (2023, 2024, 2025, 2026; briefly shown as 3 on 1 Dec, corrected the same day); keep both "working with young people since 2016" and "registered in 2023"; Rosa's bio written as **Founder** (drafted from the 2026 profile, for her to check); social links are placeholders for now; light proofreading allowed; list the four funders as supporters.

- **Home**: impact figures 256 young people reached · 16 trainings · 4 communities · 3 community groups established · 3 provinces (NCD, Madang, East Sepik) · 4 years since registration in 2023 (no placeholders left). East Sepik added; Morata Youth for Clean City added to the Organisational Support card; the climate feature now names the Madang Lagoon islands (Sinub Island).
- **About**: team (Rosa Koian, Founder; Melvin Pieng, Co-founder and team lead) with round photos; board photo and names (Walter Kamori, Chairperson; Joseph Tommy Varkolono, Deputy Chairperson; Maryqueenie Waiker, Treasurer); contact details.
- **Our Work**: Rosa's text for all three areas; Saturday mentoring and week-long leadership programme with a "Join our mentoring" button; four community groups (Morata Youth for Clean City, Karkar Solwara Warriors, Iringa Reforestation Project, The Healthy Oceans Network), three with photos.
- **Connect and footer**: Level 2, ADF Haus, Musgrave Street, Downtown, Port Moresby; phones +675 7058 7975 / +675 7621 6631; WhatsApp +675 8263 3544; one.emplesia@gmail.com. Join and partner buttons now use the new WhatsApp and email. Old Rainbow Estate address and PO Box removed. Social links were placeholders until 2 Dec (now filled).
- **Publications**: Reports section hidden until Rosa has reports.
- **Stories**: 8 of Rosa's captions added as short Stories posts (On air at Radio Maria; Learning about plastics; Islands disappearing in the Madang Lagoon; Field visit: climate change on Sinub Island; Making sense of social media; Young people find their voice; Filming our waters; Youth gathering), each with a matching photo. The Feb 2026 clean-up caption was not added: it is the same event as the imported post "Community clean-up kick starts school year". Dates use the 15th of the month Rosa gave; "Filming our waters" and "Youth gathering" had no date and are filed under Dec 2023.
- **Location** "East Sepik" added.
- **Photos**: 8 new photos (cropped, date stamps removed, WebP) in the Media Library: rosa-koian, melvin-pieng, board, morata-youth, thon, peter-usouri, radio-maria, cleanup-2025. The two uncropped originals uploaded by mistake ("photo-5", "20251101_162147") can be deleted. The 2025 clean-up photo is a candidate for the home banner.
- Layout changes the same day: phone banner and header (brand name on phones, less sky), less spacing on phones, desktop banner crop, text outline on the banner, Home added to the menu, menu fits on smaller laptops.

**For Rosa to check**: her founder bio; story dates; the photo matched to each caption.

### Blog content (archived 30 Nov 2026)

**Emplesia Blog Archive** (Downloads\Emplesia Blog Archive; zip delivered in chat): 28 posts word for word, 23 full-size photos, 1 YouTube video (https://www.youtube.com/watch?v=_NL3XFXBts0). One folder per post plus **index.csv** with suggested section, component, location and notes.

Sorting used for the import: **17 Stories, 10 Blog, 1 Video**.

- Stories: 2, 3, 4, 5, 7, 8, 9, 11, 12, 13, 14, 18, 20, 22, 24, 25, 26
- Blog: 1, 10, 15, 16, 17, 19, 21, 23, 27, 28 (27 and 28 explain the name and purpose; their text can be reused on the About page)
- Video: 6 (Madang Lagoon, 3rd prize)

Notes:
- Only 9 posts name a writer (Rebecca Waiker, Jill Sazekombo, Lorraine Kluki, Siliwen Namora); 19 are from the "Emplesia" account.
- Attendance numbers in the posts (for impact figures): 30+ and 40 at Morata clean-ups, 11 changemakers trained, 31 trainee teachers, 20 at leadership training, 20 at plastic storytelling. Some people may be counted twice.
- To check with Rosa: post 9 (is the Turubu reforestation the Iringa project? currently filed under Organisational support, no location), post 11 (training location), post 16 (is it Karkar Solwara Warriors?), post 17 (does Selemaiah's video exist?).

### Static draft website (HTML), superseded by WordPress

**Emplesia-Draft-Website.zip** (delivered in chat) and a full copy saved from the live site on 30 Nov (Downloads\Emplesia Website Draft (static)\emplesia-static-draft.zip). Rosa has seen this version. It is the design reference for the WordPress theme.

Issues noted on the draft: Facebook link is "#" (placeholder; the WordPress site has the real links since 2 Dec); the partnering and joining email now goes to one.emplesia@gmail.com (1 Dec).

### Prototype (design canvas)

Earlier youth-first homepage prototype: https://claude.ai/artifact/1eB41aXit7mYCwdd35fMiJ (superseded).

### Open improvements

1. Break up the run of purple sections with lighter ones.
2. Fill placeholders: reports when ready. (Impact numbers, team, board and Organisational Support filled on 1 Dec; social links on 2 Dec.)

## Logo refresh

The original logo (purple square, 3D gold kundu drum and conch shell, sound waves, small bevelled "EMPLESIA" on an arc) was cleaned up step by step:

1. Lettering replaced with a clear, bold typeface (Montserrat Black), larger and evenly spaced.
2. 3D effects removed; flat colours only.
3. Kundu, conch and sound waves redrawn as clean vector artwork.
4. The arc no longer touches the kundu or the conch.
5. A small gap now separates the kundu (bottom) from the conch (top).
6. Colour rules: on purple, white name and white waves; on white, purple name, purple waves and a thin black outline.

Meaning: the kundu drum and the conch shell, the voices that have always gathered our communities, sending their message out as sound waves.

The full colour and usage rules are in **Emplesia logo and brand guide** in this project. The logo files themselves are in the logo package (see below).

### Presentations for management

- Full logo refresh deck (8 slides): https://claude.ai/artifact/NEwqPPnK3F4F2uPRK5nktw
- Short version (cover and before/after only): https://claude.ai/artifact/XioJKJGoGBYEr6VJzkz6ra

## Social media (1–2 Dec 2026)

One handle everywhere: **@emplesiapng** ("emplesia" was already taken on Facebook and Instagram). Accounts were created with **emplesia.socialmedia@gmail.com** in the coordinator's Chrome profile; the coordinator entered all passwords and verification codes.

| Platform | Address | Notes |
|---|---|---|
| Facebook | https://www.facebook.com/emplesiapng | Page (non-profit). Instagram and YouTube added as social links; LinkedIn and the website added as Page links. Linked to Instagram. |
| Instagram | https://www.instagram.com/emplesiapng | Business account (Non-profit), linked to the Facebook Page. Contact details would not save on the web (Instagram error); website, YouTube and LinkedIn links to be added in the phone app. |
| YouTube | https://www.youtube.com/@emplesiapng | Links: website, WhatsApp, Facebook, Instagram, LinkedIn. |
| LinkedIn | https://www.linkedin.com/company/emplesia | Company page "Emplesia Inc."; About ends with "Follow us: Facebook, Instagram and YouTube @emplesiapng". |
| TikTok | (skipped for now) | |

- **Profile images and banners**: logo avatars for each platform; banners use the **group-by-the-sea photo with a purple band** ("B – website banner image", chosen by the coordinator so faces are visible). Live banners: emplesia-*-cover-v3 / emplesia-youtube-banner-v3 (without the handle).
- **Banner with the handle (pending approval)**: a version showing "@emplesiapng · Facebook · Instagram · YouTube · LinkedIn" on the band (emplesia-banner-mockup-socials.jpg). **Not uploaded**: the coordinator asked to approve banners before they go up.
- **Rosa as LinkedIn admin**: she must follow the Emplesia page and be a 1st–3rd degree connection; then she can be added as an admin.
- **Rosa's LinkedIn newsletter** "Emplesia" (https://www.linkedin.com/newsletters/emplesia-7039423448732876800/): 11 editions, about 658 subscribers. It is a personal newsletter, so it cannot get other admins or move to the company page. None of its 11 articles overlap the 28 blog posts; copying them to the website needs Rosa's permission.
- Files on the coordinator's computer: Downloads\Emplesia Social Media\{YouTube, Facebook, LinkedIn, Reel, Tiles}.

### Promo reel (first post, 1 Dec 2026)

- 40-second silent reel (no voiceover), 1080×1920: hook "Our islands are disappearing. / Young people are telling the story.", "This is home.", an animated map of Papua New Guinea with pins for Port Moresby (NCD), Madang and East Sepik, a six-tile "What we do" collage (Media literacy, Clean-ups, Mentoring, On air, Climate stories, Community groups), impact count-up (256 young people, 16 trainings, 4 communities, 3 provinces since 2016), end card "Follow us @emplesiapng".
- Music and sound effects were generated in code (marimba-style music, kundu drums, whooshes, ticks); no outside audio.
- **Posted on Facebook, Instagram, YouTube (Short: https://www.youtube.com/shorts/xaa3dsOmN4A) and LinkedIn** with the caption "Our islands are disappearing. Young people are telling the story. 🌊" plus a short paragraph and hashtags (no emojis on LinkedIn).
- Files: emplesia-reel.mp4 (full quality) and emplesia-reel-upload.mp4 (smaller copy for upload). The scripts that build it are in GitHub under `media/reel/`.

### Social media tiles (1–2 Dec 2026)

Four 1080×1350 tiles (portrait, fits Facebook, Instagram and LinkedIn feeds), purple and gold, Montserrat, logo, @emplesiapng and **emplesia.org.pg**:
1. Our impact (256 young people reached; 16 trainings · 4 communities · 3 provinces)
2. Our islands are disappearing (matches the reel hook)
3. What we do (six-photo grid)
4. Partner with us (one.emplesia@gmail.com)

Design canvas: https://claude.ai/artifact/UNgdg1kb3xHuXxG6ZTnWKu. JPGs in Downloads\Emplesia Social Media\Tiles. **Not posted yet.** Note: emplesia.org.pg does not work until the domain is registered, so either wait for the domain or swap in the current address before posting.

## Website updates (2 Dec 2026)

- **Social links with icons**: footer on every page (Facebook, Instagram, YouTube, LinkedIn, with icons; YouTube was missing before) and four purple buttons on the Connect page (replacing "[links to come]").
- **Partner logos**, each linking to the partner's website:
  - Brot für die Welt → https://www.brot-fuer-die-welt.de/
  - missio München → https://www.missio.com/english
  - French Embassy, Port Moresby (République Française block) → https://pg.diplomatie.gouv.fr/en
  - Global Greengrants Fund → https://www.greengrants.org/
  - **Home**, "Our partners": logos in white cards, two by two.
  - **About**, "Partners": one row per partner with logo and years.
  - **Connect**, "Partner with us": a slim "Supported by" row above "Email us about partnering".
- Logo files were captured from each partner's site as PNGs (Downloads\Emplesia Partner Logos); Media Library IDs 142–145. The Greengrants logo is long and thin and looks small; a compact version would help. **Permission to show the logos still to be confirmed by Rosa**, especially the French Embassy (rules on the government emblem).
- **"Hello world" problem (fixed)**: Rosa saw the default "Hello world" blog page. Hostinger's CDN had cached the home page from the day WordPress was installed (kept up to 7 days), so logged-out visitors got the old copy. Fixed with **Hostinger → Tools → Clear cache**; all six pages checked as a logged-out visitor. **Clear the cache after every website change.**
- Theme files changed: assets/css/site.css (partner logos, social icons) and parts/footer.html; the copy in GitHub matches the live site (2 Dec).
- **Share buttons on every story and blog post** (plugin Emplesia Core v0.3.0, styles in the theme): a compact row of round icons under the date in the purple header, and a labelled "Share this story" row at the end of the post. Buttons: **Facebook, LinkedIn, WhatsApp, Copy link**. Plain links, no Facebook or LinkedIn scripts (fast, no tracking). New posts get them automatically.
- **Link previews** (the card Facebook, LinkedIn and WhatsApp show): each post sends its own title, first lines and featured photo. Posts without a photo, and the home page, use a default picture (the group-by-the-sea photo, 1200×630, Media Library "emplesia-share-default"). The 8 stories from Rosa's captions have WebP photos, which LinkedIn may not show, so each has a JPG copy named "<photo>-share" that is used for the preview. If an SEO plugin (Yoast, Rank Math) is added later, it takes over the previews.
- **Blogspot link removed**: the "First published on the Emplesia blog" line no longer shows on the 28 imported posts (original dates kept; the old blog itself is still online).
- Checked on all 36 posts as a logged-out visitor (both share rows, preview photo on every post, no Blogspot line). The site is still a draft: test shares should be "Only me" or deleted; when the site moves, the buttons share the new address automatically.

## Domain and hosting plan (2 Dec 2026)

- **New Hostinger account for Emplesia**: the coordinator will open a new account in Emplesia's name (use an Emplesia email, not a personal one) and pay for hosting there. The site then moves from emplesia.jguti.net to the new account (theme, plugin, pages, posts, photos, settings).
- **emplesia.org (optional, quick start)**: can be bought at Hostinger with the hosting (not yet checked whether it is free). Plan: launch on emplesia.org if needed, add emplesia.org.pg later; one address is the main one and the other forwards to it. Recommended long-term main address: **emplesia.org.pg**. emplesia.org would also allow emails such as info@emplesia.org.
- **emplesia.org.pg** is registered only through **PNG University of Technology (DNS, dns@pnguot.ac.pg)**, not Hostinger. Form DNS1.1 filled in as a Word file with the .PG letterhead (Emplesia_DNS_Application_emplesia.org.pg.docx, in Downloads): new domain, .org.pg, Emplesia Inc., IPA 5-112161, ADF Haus address, administrative contact Rosa Koian.
  - Name servers on the form: **ns1.dns-parking.com (162.159.24.201)** and **ns2.dns-parking.com (162.159.25.42)**, from Hostinger's guide. **Check them in the new account's hPanel** after adding the domain; UNITECH only processes the form once the domain answers on those name servers.
  - Still to fill: technical contact (coordinator's name, phone, email); confirm the postal address (the 2026 profile has PO Box 118, Brian Bell Plaza, Gordons).
  - Fee: **K100 registration** and **K100 every two years** (renewal invoiced by UNITECH, not Hostinger). Pay to PNG UNITECH TRUST FUND, Kina Bank, account 11188172, BSB 028-311, writing "emplesia.org.pg registration" on the deposit. Rosa signs and seals page 3; email pages 2–3 and the receipt to dns@pnguot.ac.pg.
- **Who manages what**: UNITECH holds the registration, renewals and the name-server delegation (moving away from Hostinger later needs a re-delegation form). **Hostinger manages all DNS records** (website, email, subdomains, verification records, SSL) in hPanel.
- **Order**: 1) open account and pay hosting; 2) add emplesia.org.pg in hPanel ("use an existing domain"); 3) check name servers against the form; 4) Rosa signs, pay K100, email the form; 5) move the site while UNITECH processes it; 6) switch to the new address (search-and-replace, SSL, turn search engines back on, clear cache).

## GitHub

Repo: **https://github.com/warimeguti/emplesia** (public; earlier notes said "emplesya", which was a typo).
- `main` holds the **static HTML draft** (30 Nov). Its README says pushes to `main` deploy to emplesia.jguti.net through Hostinger's Git auto-deploy. That deploy was for the static draft; **check in hPanel → Advanced → Git whether it is still on before merging anything to `main`**, or it may overwrite the WordPress site.
- Branch **`wordpress-site`** (2 Dec) adds the WordPress theme (`wordpress/themes/emplesia`), the plugin (`wordpress/plugins/emplesia-core`), this project log and the brand guide (`docs/`), the social media tiles and banners (`media/`) and the reel scripts. Opened as a pull request; nothing deployed.
- Not in GitHub on purpose: the DNS form (filled form with signatures to come), WordPress logins, and large video files.

## Files produced (not stored in this project)

These are binary files and were delivered in the chat. Upload them to the project in claude.ai if the team needs them here.

- **emplesia.zip / emplesia-core.zip**: the WordPress theme and plugin (Downloads\Emplesia WordPress).
- **Emplesia-Blog-Archive.zip**: all 28 blog posts, photos and the index.
- **Emplesia-Draft-Website.zip** / **emplesia-static-draft.zip**: the static HTML draft.
- **Emplesia-Logo-Package.zip**: SVG, PDF, PNG (2000 px), JPG (3000 px), GIF (1200 px) in three versions (on purple, on white, icon), plus the letterhead and the guide.
- **Emplesia-Letterhead-Template.docx**: A4 Word template.
- **Social media**: profile images, banners, reel and tiles (Downloads\Emplesia Social Media).
- **Partner logos** (Downloads\Emplesia Partner Logos).
- **Emplesia_DNS_Application_emplesia.org.pg.docx**: filled UNITECH domain form (Downloads).

## WhatsApp note sent to Rosa

> Hi Rosa, here's the refreshed Emplesia logo: same kundu and conch, just cleaner so it prints well. I've attached the before/after slides, the logo files and a new letterhead. Are you happy for us to start using it? 🙏

## Still to do

**Coordinator**
- Approve (or not) the banners with @emplesiapng before they are uploaded.
- Add website, YouTube and LinkedIn links on Instagram (phone app).
- Open the new Hostinger account, add emplesia.org.pg (and emplesia.org if wanted), check the name servers, fill the technical contact on the DNS form, pay K100 and send the form.
- Check hPanel → Git: turn off auto-deploy from `main` (or point it at the theme folder) before merging the GitHub pull request.
- Post the four tiles (after the domain works, or with the current address).
- Lower the "ClaudeAi" WordPress user to Editor when the build is finished.

**From Rosa**
- Partners' permission to show their logos (especially the French Embassy).
- Follow the Emplesia LinkedIn page so she can be added as an admin.
- Approval of the refreshed logo; her founder bio and title (Founder or Program Coordinator); story dates and photo matches.
- Consent for photos of young people under 18; the location of the coastline erosion photo.
- Permission to copy her 11 LinkedIn newsletter articles to the website.
- Postal address for the DNS form (PO Box still in use?).
- Whether Emplesia can accept donations online; any annual report or financial summary to publish.
- Check the sorting of the imported posts, answer the four post questions, name the writers of the 19 unsigned posts.
- The meaning or local name of the conch and kundu for the About page.

**Build**
- Move the site to the new Hostinger account and launch on the new address; update all "website" links on the social accounts from emplesia.jguti.net to the new address.
- Merchandise mockups with the final logo.
- Large-format printing and embroidery: a print shop may ask for AI or EPS; they can convert the SVG or PDF files.

## Decision history

- 26–27 Nov 2026: audience set as young people first, funders second.
- 30 Nov 2026: after consulting Rosa, changed to donors first, young people second.
- 30 Nov 2026: full draft website built in HTML, donor-first; put online at emplesia.jguti.net and shown to Rosa.
- 30 Nov 2026: blog archived word for word; activity posts go to Our Stories, all other posts to Publications > Blog.
- 30 Nov 2026: WordPress chosen; installed on emplesia.jguti.net (replacing the static draft); custom theme and plugin built to match the draft; six pages created.
- 30 Nov 2026: all 28 blog posts imported into WordPress word for word, with photos, dates and sorting.
- 30 Nov 2026: banner revised (lighter fade, no duplicate button, new eyebrow line) and site search added.
- 1 Dec 2026: phone and desktop layout fixes; Home added to the menu.
- 1 Dec 2026: Rosa's content and photos added (impact figures, team, board, Our Work, contacts, 8 short stories); East Sepik added.
- 1 Dec 2026: social media accounts created with one handle, @emplesiapng (Facebook, Instagram, YouTube, LinkedIn; TikTok skipped); banners use the website banner photo.
- 1 Dec 2026: 40-second silent promo reel posted on all four platforms.
- 1 Dec 2026: four social media tiles designed (not posted).
- 2 Dec 2026: social links with icons and partner logos (linked) added to the website; Hostinger cache cleared to fix the "Hello world" page.
- 2 Dec 2026: DNS form for emplesia.org.pg filled in; decided to open a new Hostinger account for Emplesia, with emplesia.org as an optional quick start.
- 2 Dec 2026: theme, plugin, docs and media put in GitHub (branch `wordpress-site`).
- 2 Dec 2026: share buttons (Facebook, LinkedIn, WhatsApp, Copy link) and link previews added to all stories and blog posts; Blogspot "First published" link removed.
