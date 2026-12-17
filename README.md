# Reihan's Atlas

World, continent and zone connection maps for **EverQuest Legends**, shown inside the game's own map window.

![World map](previews/world-map.png)

Named for Reihan Wilhemson, the cartographer of Erudin, who guarantees the accuracy of his maps but only ever has bags for sale.

## What you get

Nine maps, each its own entry in the map window's drop-down:

| Map | Shows |
|---|---|
| `World Map` | Antonica, Faydwer, Kunark and Odus at their true relative sizes, with sea routes |
| `World Map - Antonica`, `- Faydwer`, `- Kunark`, `- Odus` | One continent each: zones, walled cities, dungeons and zone lines |
| `Zone Connections - Antonica`, `- Faydwer`, `- Kunark`, `- Odus` | A clean chart of which zones connect |

- A **red box** marks the zone you are in. It moves when you zone.
- Every map opens from any of the 106 zones, so you can look up Kunark while standing in Qeynos.
- The game's own map files are never changed.

## Install

1. Download `Reihans-Atlas-0.9.0.zip` from the [latest release](../../releases).
2. Extract it into the `maps` folder inside your EverQuest Legends folder, usually:
   ```
   C:\Users\Public\Daybreak Game Company\Installed Games\EverQuest Legends\maps
   ```
   The nine map folders should sit directly inside `maps`, not inside another folder.
3. In game, press **M** and pick a map from the drop-down at the upper left.

The full set takes about 650 MB once extracted.

**To remove it,** delete those nine folders.

## Good to know

- **Ignore the game's arrow on these maps.** It follows your position inside the zone, not on the chart.
- **Zoom in for small names.** The game limits how far you can zoom out, so the world map is dense at full view.
- **This is a beta.** Not every zone has been checked in game. If a map is slow, faded or wrong, please open an issue with the map name, the zone and a screenshot.

## Previews

| Antonica | Faydwer |
|---|---|
| ![Antonica](previews/antonica.png) | ![Faydwer](previews/faydwer.png) |

| Kunark | Odus |
|---|---|
| ![Kunark](previews/kunark.png) | ![Odus](previews/odus.png) |

![Antonica zone connections](previews/antonica-connections.png)

## How the maps are made

The maps are drawn by the Python scripts in `src`. Zone links and exit positions are read from the game's own map files. Coastlines and the rough placement of zones follow the published EverQuest continent maps, redrawn as simple lines. No files from other map packs are included.

To build them yourself you need Python 3 with `numpy`, `scipy` and `opencv-python`, and an EverQuest Legends install:

```
set EQL_MAPS=C:\path\to\EverQuest Legends\maps
python src/pack.py
```

The zip is written to the current folder.

## License

The maps and the code are free to use, change and share under the [MIT License](LICENSE). It covers this project's own work, not EverQuest itself, whose names and world belong to Daybreak Game Company.

## Credits

Unofficial fan project, not affiliated with or endorsed by Daybreak Game Company. EverQuest is a trademark of Daybreak Game Company LLC.
