# Emplesia Inc. website

Website of **Emplesia Inc.** ("Em ples ya · This is home"), a registered not-for-profit in Papua New Guinea working with young people on media literacy, the environment and climate change.

- Staging: https://emplesia.jguti.net (WordPress on Hostinger)
- Planned address: **emplesia.org.pg** (registration with PNG UNITECH in progress; see `docs/project-log.md`)

## What is in this repo

| Folder | What it is |
|---|---|
| `wordpress/themes/emplesia/` | The **Emplesia** block theme (looks: templates, header and footer, CSS, fonts, JS). This is what runs on the live WordPress site. |
| `wordpress/plugins/emplesia-core/` | The **Emplesia Core** plugin (functions: Component and Location for posts, blog-archive helpers). |
| `docs/project-log.md` | Everything decided, built and still open: website, social media, domain and hosting. |
| `docs/brand-guide.md` | Logo, colours and social media rules. |
| `media/social/` | Social media profile images, banners and post tiles. |
| `media/reel/` | Scripts that build the 40-second promo reel (Python + ffmpeg; music and sound generated in code). |
| `media/partner-logos/` | Partner logos used on the website. |
| Root `*.html`, `css/`, `img/` | The original **static HTML draft** (30 Nov 2026), kept as the design reference. Superseded by WordPress. |

Content (pages, posts, photos) lives in WordPress, not in this repo.

## Deployment – read before merging to `main`

The static draft was deployed with Hostinger's Git auto-deploy (hPanel → Advanced → Git): **a push to `main` deploys to emplesia.jguti.net**. The site there is now WordPress, so a deploy of this repo into the site folder could overwrite it.

Before merging anything to `main`:
1. In hPanel → Advanced → Git, check whether auto-deploy is still connected for emplesia.jguti.net. Turn it off, or
2. Point the deployment at `wp-content/themes/emplesia` and deploy only `wordpress/themes/emplesia` (and the plugin separately).

Until then, theme and plugin changes are made in **Appearance → Theme File Editor / Plugin File Editor** and copied here, so this repo matches the live site.

After any change on the live site, clear the cache: **Hostinger → Tools → Clear cache**.

## Updating the theme or plugin by hand

Zip `wordpress/themes/emplesia` (the zip must contain the `emplesia` folder) and upload it in **Appearance → Themes → Add New → Upload Theme**, choosing "Replace current with uploaded". Do the same for the plugin in **Plugins → Add New → Upload Plugin**.
