# Contributing to OpenAtlas Linux

The distribution is in development and there is no public download yet, so the easiest places to help are the toolkits, the documentation and the artwork.

## Your first contribution

1. Pick a task marked [good first issue](https://github.com/freedomwarriorx86/openatlas-linux/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) and comment that you are taking it.
2. Fork the repository, make a branch, and keep the change small: one task, one pull request.
3. Say in the pull request what you changed and how you checked it. A screenshot helps for anything visible.

Stuck, or unsure whether an idea fits? Ask in the issue. Unfinished work is fine: open a draft pull request.
You can write in English or Turkish.

## Where things are

- Toolkits: `packages/openatlas-toolkits/toolkits/*.toolkit`. After a change, run `packages/openatlas-calamares/gen-toolkit-pages.py`.
- Artwork: `branding/render.py`, which writes `branding/out/`.
- Packages: one folder with a `.spec` each under `packages/`.

**Build only inside the Fedora build VM** (`build/vm.sh`, see the README), never on your own system. You can improve
toolkits, text and artwork without building anything; say in the pull request that it is untested.

Proprietary software is always opt-in and clearly labelled. Free software only stays the default.

## Being here

Be kind and patient; many of us are students and some are doing this for the first time. Criticise the work, not the person.
A nickname is fine. Don't post phone numbers, addresses, school names or other private details, yours or anyone else's.

Only send work you made or are allowed to share, and say where images, data and code come from. If an AI tool helped,
say so and check the result yourself. Contributions are published under this repository's licence (MIT; bundled art, fonts and themes keep their own licences).
