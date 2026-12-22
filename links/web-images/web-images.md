# Images from the web

This document's images are on the web, not in the file. Use it to test an app's offer to download them into the `.mdz` (MDZip Studio's **File → Download Web Images…**, the VS Code extension's **MDZip: Download Web Images...**, and the offer when converting, packing or saving as `.mdz`).

Convert this `.md`, or open `web-images.mdz` and download its web images. The app should count **8 images from the web** and **1 status badge**, without contacting any website. After the download, **4 are added** under `images/` and **4 fail** with the reasons below. The failed ones and the badge keep their web links. With **Note where each one came from** ticked, `manifest.json` gets an `assetSources` entry for each added image.

All the working images belong to the MDZip project and are pinned to a commit, so they don't change.

Before downloading, an app should still show the images from the web, or say why it doesn't. The VS Code extension blocks them until the `mdzip.remoteImages` setting is on, and a bar at the top of the editor says how many it didn't load, with **Show Images**, **Always Show** and a link to the setting.

## Downloaded

### 1. A Markdown image

![MDZip Studio 1.10.0 tile](https://raw.githubusercontent.com/mdzip-project/.github/34cacdbb69298f9cfa3e3ddc4b471597026a062e/announcements/2026-12-21-itsfoss/tile.png)

### 2. The same image again

It's downloaded once, and both uses point at the one copy.

![The same tile, used twice](https://raw.githubusercontent.com/mdzip-project/.github/34cacdbb69298f9cfa3e3ddc4b471597026a062e/announcements/2026-12-21-itsfoss/tile.png "Same address as image 1")

### 3. An HTML image with a size

The `width` and `alt` stay; only the address changes.

<img src="https://raw.githubusercontent.com/mdzip-project/.github/34cacdbb69298f9cfa3e3ddc4b471597026a062e/announcements/2026-12-21-itsfoss/convert-dialog.png" alt="The Convert to MDZip dialog" width="420">

### 4. A reference-style SVG image

![MDZip icon][icon]

[icon]: https://raw.githubusercontent.com/mdzip-project/mdzip-vscode/6e12c26c679ef9d9fe39d38c4a9b0f63213a2247/media/icons/mdzip-explorer-icon.svg

### 5. An image inside a link, reached through a redirect

GitHub redirects this address to its avatar server. The image is downloaded and the link around it stays as it is.

[![The MDZip project's GitHub avatar](https://github.com/mdzip-project.png)](https://github.com/mdzip-project)

## Not downloaded

### 6. A status badge

Badges show the latest status, so they stay links and aren't offered.

![MDZip spec version](https://img.shields.io/badge/MDZip-1.2.0-blue)

### 7. Not found

Expected: not found (404).

![Missing image](https://raw.githubusercontent.com/mdzip-project/.github/34cacdbb69298f9cfa3e3ddc4b471597026a062e/announcements/2026-12-21-itsfoss/no-such-image.png)

### 8. A web page, not an image

Expected: what came back isn't an image.

![The MDZip home page](https://mdzip.org/)

### 9. Plain http

Expected: not a secure (https) address, so it wasn't downloaded. Nothing is fetched.

![Insecure image](http://example.com/image.png)

### 10. An address on this computer

Expected: on this computer or your local network. Nothing is fetched.

![Local image](https://localhost/image.png)

## Ignored

Image syntax in code isn't an image, so these aren't counted or changed: `![inline code](https://example.com/inline.png)`

```markdown
![code block](https://example.com/code-block.png)
<img src="https://example.com/code-block-html.png">
```
