# Contribution Garden 🌷

I wanted my GitHub profile to feel a little more like me.

So I made a small pixel-art garden where contributions bloom into flowers, cats wander around, and the seasons change. Inspired by my love for cozy farming games.

## Seasons

| Season | Sunset | Twilight |
|---|---|---|
| 🌸 Spring | ![Spring](docs/demo-garden-spring-light.svg) | ![Spring night](docs/demo-garden-spring-dark.svg) |
| ☀️ Summer | ![Summer](docs/demo-garden-summer-light.svg) | ![Summer night](docs/demo-garden-summer-dark.svg) |
| 🍂 Autumn | ![Autumn](docs/demo-garden-autumn-light.svg) | ![Autumn night](docs/demo-garden-autumn-dark.svg) |
| ❄️ Winter | ![Winter](docs/demo-garden-winter-light.svg) | ![Winter night](docs/demo-garden-winter-dark.svg) |

*Previews use sample contribution data.*

## Make it yours

1. Use this repository as a template, or copy `scripts/`, `tests/`, `assets/` and `.github/workflows/garden.yml` into your existing profile repository.
2. Add the images from [PROFILE.md](PROFILE.md) to your profile README.
3. Open **Actions → Update Contribution Garden → Run workflow**.

Your garden updates daily using GitHub Actions, with no extra dependencies or personal access token required for public contributions.

## Customize

Set optional repository variables in **Settings → Secrets and variables → Actions**.

| Variable | Default |
|---|---|
| `GARDEN_USERNAME` | Repository owner |
| `GARDEN_DISPLAY_NAME` | GitHub username |
| `GARDEN_TAGLINE` | Empty |
| `GARDEN_TIMEZONE` | UTC |
| `GARDEN_SEASON` | `auto` |

Choose `spring`, `summer`, `autumn` or `winter` to keep your favorite season.

Want a fixed theme? Use `assets/garden-light.svg` for sunset or `assets/garden-dark.svg` for twilight, without theme fragments. Otherwise, the garden follows your GitHub appearance.

### Private contributions (optional)

To include private contributions in your garden:

1. Create a classic GitHub personal access token with only
   the `read:user` scope.
2. Add it to your repository's Actions secrets as
   `GARDEN_READ_USER_TOKEN`.
3. Run the garden workflow.

Only daily contribution counts are displayed.
No private repository names or contents are exposed.
Never commit your token to the repository.

## License

MIT. Feel free to use it, make it yours, and share it.

Happy growing! 🌱
