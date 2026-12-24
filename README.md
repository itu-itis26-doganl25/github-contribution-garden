# Contribution Garden 🌷🐈‍⬛

Turn your GitHub contribution calendar into a little animated pixel-art garden. Every day with contributions blooms into a flower, and four cats explore, groom, sleep, and chase butterflies around the field.

![Demo banner](docs/demo-banner-light.svg#gh-light-mode-only)
![Demo banner](docs/demo-banner-dark.svg#gh-dark-mode-only)

## All four seasons

Every season is available in both sunset and twilight. These demos use synthetic contribution data to illustrate the artwork; your profile will use your own GitHub contribution calendar.

| Season | Sunset (light) | Twilight (dark) |
| --- | --- | --- |
| 🌸 Spring | ![Spring sunset](docs/demo-garden-spring-light.svg) | ![Spring twilight](docs/demo-garden-spring-dark.svg) |
| ☀️ Summer | ![Summer sunset](docs/demo-garden-summer-light.svg) | ![Summer twilight](docs/demo-garden-summer-dark.svg) |
| 🍂 Autumn | ![Autumn sunset](docs/demo-garden-autumn-light.svg) | ![Autumn twilight](docs/demo-garden-autumn-dark.svg) |
| ❄️ Winter | ![Winter sunset](docs/demo-garden-winter-light.svg) | ![Winter twilight](docs/demo-garden-winter-dark.svg) |

The previews above intentionally show both themes regardless of your GitHub appearance setting.

## Features

- Flowers bloom on active days; color reflects contribution intensity.
- Four original pixel cats and animated seasonal scenery.
- Sunset and twilight themes, with automatic season changes.
- Optional personalized banner, tagline, and time zone.
- Daily refresh via GitHub Actions using the repository's built-in token.
- Python standard library only; no external image services or extra dependencies.
- Reduced-motion support.

## Set up your own profile

### If you do not have a profile repository

1. Use this repository as a GitHub template (or copy its files into a new public repository).
2. Name your new repository exactly the same as your GitHub username.
3. Replace the generated repository's README with the contents of `PROFILE.md`, keeping or adding your own bio.
4. Open **Actions → Update Contribution Garden → Run workflow**. Enable Actions if prompted.
5. Once the run is green, visit your GitHub profile.

### If you already have a profile repository

Copy the following into your existing repository, preserving your current README:

- `scripts/generate_garden.py`
- `tests/test_garden.py`
- `.github/workflows/garden.yml`
- The four SVG files in `assets/`

Append the image Markdown from `PROFILE.md` to your README. Commit the files, then manually run **Update Contribution Garden** in the Actions tab.

Your garden will now refresh automatically. The starting assets are intentionally blank; the first successful run fetches your accessible contribution calendar. Private activity may be omitted if the workflow token cannot access it.

## Customize

Open **Settings → Secrets and variables → Actions → Variables** in the repository where the workflow runs. All variables are optional.

| Variable | Example | Default |
| --- | --- | --- |
| `GARDEN_USERNAME` | `your-username` | Repository owner's username |
| `GARDEN_DISPLAY_NAME` | `Alex` | Chosen GitHub username |
| `GARDEN_TAGLINE` | `AI · Cloud · Software Engineering` | Empty |
| `GARDEN_TIMEZONE` | `Europe/Istanbul` | `UTC` |
| `GARDEN_SEASON` | `autumn` | `auto` |

### Choose automatic or fixed appearance

Seasons and themes are independent. Select any combination:

| Season preference | Theme preference | How |
| --- | --- | --- |
| Automatic | Follow GitHub appearance | Leave `GARDEN_SEASON=auto`; use both theme-specific images from `PROFILE.md`. |
| Fixed | Follow GitHub appearance | Set `GARDEN_SEASON` to your favorite season; use both images. |
| Automatic | Fixed sunset or twilight | Leave `GARDEN_SEASON=auto`; use just one matching SVG without a theme fragment. |
| Fixed | Fixed sunset or twilight | Set `GARDEN_SEASON` to your favorite season and use just one matching SVG without a theme fragment. |

Automatic seasons use Northern Hemisphere calendar months in the selected time zone. To lock the season, add or change the repository Actions variable `GARDEN_SEASON` to one of `spring`, `summer`, `autumn`, or `winter`. Run the workflow again to apply it.

**Follow GitHub appearance (default):**

```markdown
![My garden](assets/garden-light.svg#gh-light-mode-only)
![My garden](assets/garden-dark.svg#gh-dark-mode-only)
```

**Always show sunset:**

```markdown
![My garden](assets/garden-light.svg)
```

**Always show twilight:**

```markdown
![My garden](assets/garden-dark.svg)
```

For a matching fixed banner use `assets/banner-light.svg` or `assets/banner-dark.svg` without a theme fragment. Both variants are still refreshed daily, including when you choose to display just one. The fixed season applies to both variants.

No personal access token is required for normal public contributions. The built-in workflow token has repository-limited write permissions for committing generated assets. If a repository's organization restricts token permissions, its owner may have to allow the workflow to write contents.

## Local development

Python 3.10+ recommended.

```bash
python3 scripts/generate_garden.py --preview --season autumn --display-name "Developer"
python3 -m unittest discover -s tests -v
```

Preview mode is offline and displays an empty contribution calendar. To render live data locally, use a GitHub token with appropriate access in the `GITHUB_TOKEN` environment variable and pass `--login YOUR_USERNAME`. Do not commit your token.

### How it works

The renderer queries GitHub's GraphQL contribution calendar and maps the returned days to a 53-week field. It generates two self-contained SVG garden images and two optional SVG greeting banners. CSS animations run within the image. GitHub theme fragments choose which variant appears; rendering depends on the visitor's GitHub theme and browser. The scheduled workflow rebuilds these files once per day, subject to GitHub Actions scheduling and repository settings.

## License

MIT (see `LICENSE`).
