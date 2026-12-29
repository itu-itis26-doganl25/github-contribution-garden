# Contribution Garden 🌷

I wanted my GitHub profile to feel a little more like me.

So I made a small pixel-art garden where contributions bloom into flowers, cats wander around, and you can choose between seasonal and indie landscapes. Inspired by my love for cozy farming games.

Built with Python, animated SVGs, and GitHub Actions.

## Indie landscapes

**Sunset Cottage** — `cottage`

![Sunset Cottage banner](docs/demo-banner-cottage.svg)
![Sunset Cottage garden](docs/demo-garden-cottage.svg)

**Willow Meadow** — `willow`

![Willow Meadow banner](docs/demo-banner-willow.svg)
![Willow Meadow garden](docs/demo-garden-willow.svg)

Both are fixed, season-independent landscapes with a matching banner,
daily randomized cat movements and a tiny `by LD` signature.
Choose `paired` for Willow Meadow in light mode and Sunset Cottage in dark mode.

## Classic seasons

| Season | Sunset | Twilight |
|---|---|---|
| 🌸 Spring | ![Spring](docs/demo-garden-spring-light.svg) | ![Spring night](docs/demo-garden-spring-dark.svg) |
| ☀️ Summer | ![Summer](docs/demo-garden-summer-light.svg) | ![Summer night](docs/demo-garden-summer-dark.svg) |
| 🍂 Autumn | ![Autumn](docs/demo-garden-autumn-light.svg) | ![Autumn night](docs/demo-garden-autumn-dark.svg) |
| ❄️ Winter | ![Winter](docs/demo-garden-winter-light.svg) | ![Winter night](docs/demo-garden-winter-dark.svg) |

*Previews use sample contribution data.*

## Make it yours

1. If you don't have a GitHub profile repository, use this
   repository as a template and create a public repository
   with the same name as your GitHub username.
   If you already have one, copy `scripts/`, `tests/`,
   `assets/` and `.github/workflows/garden.yml` into it.
2. Copy the image snippets from [PROFILE.md](PROFILE.md)
   into your profile README.
3. Open **Actions → Update Contribution Garden → Run workflow**.
   Enable Actions if prompted.

Your garden grows automatically every day.
No external dependencies or personal access token
required for public contributions.

## Customize

Set optional repository variables in
**Settings → Secrets and variables → Actions → Variables**.

| Variable | Default | Purpose |
| --- | --- | --- |
| `GARDEN_USERNAME` | Repository owner | GitHub contributions to display |
| `GARDEN_DISPLAY_NAME` | GitHub username | Banner name |
| `GARDEN_TAGLINE` | Empty | Personal banner tagline |
| `GARDEN_TIMEZONE` | UTC | Time zone |
| `GARDEN_SCENE` | `classic` | `classic`, `cottage`, `willow`, or `paired` |
| `GARDEN_SEASON` | `auto` | Season selection (classic only) |

With `classic`, choose `spring`, `summer`, `autumn` or `winter`
to keep your favorite season.

The classic garden follows your GitHub appearance by default.
The `cottage` and `willow` choices keep the same landscape in both
appearance modes. Use `paired` to switch between them.

### Private contributions (optional)

Want your private contributions to bloom too?

1. Create a classic personal access token with only the
   `read:user` scope.
2. Add it under **Settings → Secrets and variables →
   Actions → Secrets** as `GARDEN_READ_USER_TOKEN`.
3. Run the garden workflow.

Only daily contribution counts are included in the
generated images. Private repository names and contents
are not displayed. Never commit your token to the repository.

## License

[MIT](LICENSE). Feel free to use it, make it yours,
and share it.

Happy growing! 🌱
