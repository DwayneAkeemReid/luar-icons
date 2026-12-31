<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.png">
    <img src="docs/banner-light.png" alt="Luar Icons" width="100%">
  </picture>
</p>

<p align="center">
  <a href="../../releases/latest"><b>Download</b></a> ·
  <a href="docs/preview.png"><b>See every icon</b></a> ·
  <a href="PROGRESS.csv"><b>Icon list</b></a>
</p>

Luar Icons is the icon set for the Luar IDE. It covers files, editing, running and debugging, interface controls, devices, people, weather, shopping, transport and more. There are 1,325 drawings under 1,992 names, each in seven sets.

## Styles

| Set | Sample | Use on |
|---|---|---|
| `colour` | <img src="docs/style-colour.png" width="400" alt="Colour samples"> | Light |
| `glossy` | <img src="docs/style-glossy.png" width="400" alt="Glossy samples"> | Light or dark |
| `tinted-light` | <img src="docs/style-tinted-light.png" width="400" alt="Tinted light samples"> | Light |
| `tinted-dark` | <img src="docs/style-tinted-dark.png" width="400" alt="Tinted dark samples"> | Dark |
| `black` | <img src="docs/style-black.png" width="400" alt="Black samples"> | Light |
| `white` | <img src="docs/style-white.png" width="400" alt="White samples"> | Dark |
| `black-white` | <img src="docs/style-black-white.png" width="400" alt="Two-tone samples"> | Any, at 24 px or larger |

## Formats

The [latest release](../../releases/latest) has one zip with every format. This repository holds the SVG files and the scripts that make the rest.

| Format | Sizes |
|---|---|
| SVG | Scales to any size |
| PNG | 16, 24, 32, 48, 64, 128 and 256 px |
| ICO | All seven sizes in one file |

File names match [Bootstrap Icons](https://icons.getbootstrap.com). Where Bootstrap has an outline and a filled version, such as `folder` and `folder-fill`, the shaded sets use one picture for both.

## Finding an icon

- [docs/preview.png](docs/preview.png) shows every icon with its name, sorted by category.
- `preview.html` is a searchable page with all seven sets. Download the files and open it in a browser. It works offline.
- [PROGRESS.csv](PROGRESS.csv) lists every name and category. Company logos are left out.

<details>
<summary><b>Rebuild the icons</b></summary>

<br>

You need Python 3, Node.js, `rsvg-convert` and Google Chrome.

```bash
pip install svgelements pillow playwright
npm pack bootstrap-icons@1.13.2
tar xzf bootstrap-icons-1.13.2.tgz
python3 build/build.py package/icons .
python3 build/preview.py .
python3 build/page_images.py .
python3 build/pack.py 1.0.0      # the pack for Luar, with a new number each time
```

</details>

## Use them, and give credit

You may use, change and share these icons, also in programs that you sell. In return, **name them and link to this page** where people can find it, such as an About window, a readme or your website:

> Icons: Luar Icons by Reforged Studios Limited, https://github.com/DwayneAkeemReid/luar-icons, CC BY 4.0

If you changed an icon, say so. In [Luar](https://github.com/DwayneAkeemReid/luar-ide), the icon maker writes this into `CREDITS.txt` of your project.

| What | Licence |
|---|---|
| The sets `colour`, `glossy`, `tinted-light`, `tinted-dark` and `black-white` | [Creative Commons Attribution 4.0](LICENSE), copyright © 2026 Dwayne Akeem Reid, Reforged Studios Limited |
| The sets `black` and `white`, and the shapes of Bootstrap Icons 1.13.2 inside the others | [MIT licence of Bootstrap Icons](LICENSE-bootstrap-icons.txt). Keep that file with the icons when you share them |

- The `colour` icons are new drawings, apart from a few complex shapes that recolour Bootstrap outlines: the detailed globes, hands, ear, lungs, fingerprint, telephone, piggy bank, plugin, recycle, hypnotize, hurricane, tropical storm, club, diamond, spade and adjustable wrench.
- The colouring was inspired by Blueberry Basic by Icojam, which is listed as public domain.
- Company logos are left out. The licence gives no right to anybody's trademarks, the name Luar among them.
- Found a sign that should not be here? Write to reforgedstudiosjm(at)gmail.com, and it will be looked at.

Copyright © 2026 **Dwayne Akeem Reid**, **Reforged Studios Limited**, Kingston, Jamaica.
