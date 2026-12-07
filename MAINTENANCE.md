# Profile maintenance

This repository powers the public [Castafiorest profile](https://github.com/Castafiorest). Keep changes small and reviewable.

## Edit the profile

- `README.md` controls the sections and featured links.
- `assets/banner.svg` is the self-contained terminal banner. Keep its title and description meaningful and preserve reduced-motion support.
- Only link public repositories; verify visibility before featuring projects. Credit upstream maintainers when showcasing forks or explorations.
- Preview changes on the feature branch before merging into `main`.

## Contribution animation

The [Update contribution snake workflow](https://github.com/Castafiorest/Castafiorest/actions/workflows/contributions.yml) produces both light and dark SVGs. It runs daily, when its workflow file changes on main, or when manually dispatched.

To refresh manually:

1. Open the workflow in Actions and select **Run workflow**.
2. Select `main`.
3. After the run succeeds, check both SVG files and the profile in light and dark mode.

Generated snake files should not be edited manually. If a run fails, inspect its logs before retrying. Check repository Actions permissions if the publish step reports a write denial. A successful generation with no SVG changes does not need a new commit.

## Contribution workflow

Create a feature branch, make a focused change, inspect the diff, and open a pull request. For documentation-only changes, check rendered Markdown and links. For workflow changes, validate YAML and inspect the first Actions run after merging. Do not publish private project details or credentials.

## Rollback

Revert the offending commit rather than force-pushing main. For a broken animation, revert the generator changes and manually dispatch the last working workflow.
