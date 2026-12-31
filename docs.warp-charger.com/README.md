# Website

The WARP documentation is built using [Docusaurus](https://docusaurus.io/), a modern static website generator.

### Installation

```sh
$ npm ci
```

### Local Development

```sh
$ npm run start
```

This command starts a local development server and opens up a browser window. Most changes are reflected live without having to restart the server.

### Build

```sh
$ npm run build
```

This command generates static content into the `build` directory and can be served using any static contents hosting service.

### Screenshots

The screenshots of the web interface are made with emulated devices, for German and English and for light and dark mode.
This needs [uv](https://docs.astral.sh/uv/) and a checkout of `esp32-firmware` next to the `warp-charger` repository, with a built WARP4 and WEM2 firmware.

```sh
$ screenshots/make.py                     # All screenshots
$ screenshots/make.py 'users/*'           # Only some of them
$ screenshots/make.py users/add --language de --theme light
$ screenshots/make.py --check             # Checks that documentation, configuration and images match
```

`screenshots/config.py` describes how each screenshot is taken, `screenshots/devices.py` contains the settings and values of the devices.
Images are only rewritten if they look different, so `git diff --stat` shows what has changed after an update of the web interface.

To use a screenshot in a page:

```md
<Screenshot id="users/add" alt="Adding a user" />
```

### Translations

```sh
$ npm run write-translations --locale en
```

When source files change, re-run write-translations to update (it appends new translations without overriding existing ones)
We use this for the menu.

This also generates some docusaurus internal translations (code.json, etc).
We just keep them as is and update them when docusaurus updates.
