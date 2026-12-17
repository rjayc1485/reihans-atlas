# Reihan's Atlas

World, continent and zone connection maps for **EverQuest Legends**, shown inside the game's own map window.

**[Download](../../releases/latest)** · [Maps](#the-maps) · [Install](#install) · [Who is Reihan?](#who-is-reihan)

![Reihan's Atlas: the world map beside close-ups of the red box, a zone connection chart and the Faydwer, Kunark and Odus maps](previews/showcase.png)

## Who is Reihan?

In the marble city of Erudin, next door to BlueHawk's, there is a small cartography shop called Reihan's Travel Shop. Its owner, **Reihan Wilhemson**, is known as a master artist whose maps are beautiful and much in demand. He says he has walked every place he has drawn, and he guarantees that his maps are accurate.

There is just one problem. He doesn't sell any.

Step up to his counter and you will find backpacks, belt pouches, boxes, bottles, a quiver and a cask. Everything a traveler could want for the road, except a map of where it goes. The finest cartographer in Norrath has spent all these years selling bags.

He is in the right city for the job. Erudin was founded by Erud, who called knowledge "the greatest quest of all," and its people are scholars first and everything else second. If anyone was going to chart the whole world and insist on getting it right, it would be someone from Erudin.

So this project picks up where his shop leaves off. **Reihan's Atlas is the set of maps he always said he had.**

**Visit him:** he is in Erudin, around `-906, -88`. Buy a bag. He has waited a long time for this.

<sub>The shop, its owner and his guarantee come from EverQuest's own guide, <a href="https://www.everquest.com/news/imported-eq-enus-51010">On the Town of: Erudin</a>. His location and stock are from the <a href="https://eqlwiki.com/Reihan_Wilhemson">EverQuest Legends Wiki</a>. The idea that these are his missing maps is ours.</sub>

## The maps

Nine maps, each its own entry in the map window's drop-down. Click any picture to see it full size.

The previews are the same drawings as the map files, shown on a paper background. In game they appear on your map window's own background.

### The world

`World Map` shows all four continents at their true relative sizes, with the translocator routes between them.

![World map showing Antonica, Odus, Faydwer and Kunark with the translocator routes between them](previews/world-map.png)

### Always know where you are

A **red box** marks the zone you are in, and it moves when you zone. Here it follows a walk from West Freeport through East Commonlands and North Ro to New Sebilis:

![Four close-ups of the Antonica map with the red box moving from West Freeport to East Commonlands, North Ro and New Sebilis](previews/red-box.png)

Every map opens from any of the 106 zones, so you can look up Kunark while standing in Qeynos.

### Continents

Zones, walled cities, dungeons, planes and zone lines for each continent.

| `World Map - Antonica` | `World Map - Faydwer` |
|---|---|
| ![Map of Antonica](previews/antonica.png) | ![Map of Faydwer](previews/faydwer.png) |

| `World Map - Kunark` | `World Map - Odus` |
|---|---|
| ![Map of Kunark](previews/kunark.png) | ![Map of Odus](previews/odus.png) |

### Zone connections

Clean charts for planning a route: which zone leads to which, and where you need a translocator, portal or click. In game, the zones next to yours are outlined in red too.

**`Zone Connections - Antonica`**

![Chart of how Antonica's zones connect](previews/antonica-connections.png)

**`Zone Connections - Kunark`**

![Chart of how Kunark's zones connect](previews/kunark-connections.png)

| `Zone Connections - Faydwer` | `Zone Connections - Odus` |
|---|---|
| ![Chart of how Faydwer's zones connect](previews/faydwer-connections.png) | ![Chart of how Odus's zones connect](previews/odus-connections.png) |

### Teleports, translocators and loadouts

![What's new in 0.10.0: teleport marks, loadout shields, Miragul's Highway and translocator routes](previews/whats-new.png)

The continent and zone connection maps mark where you can teleport:

| Mark | Means |
|---|---|
| Blue star | Wizard spell, including evacuations |
| Green ring | Druid spell, including evacuations |
| Orange flask | Alchemy potion |
| Purple portal | Miragul's Highway |

A **teal shield** means you can swap loadouts in that zone. It is on every map, including the World Map: at the top left of the zone connection cards, and beside the zone or city elsewhere. These are the starting cities, the newbie areas next to them, and the Arena.

**Translocators** stand at the docks and have taken over from the old ships. Their routes are the blue dashed lines. Butcherblock has two: the northern one goes to Ocean of Tears and the southern one to Timorous Deep. Field of Bone's can drop you with the elves or the ogres in Timorous Deep.

**Miragul's Highway** is a hidden room of one-way portals under southwest Timorous Deep, with exits to twelve cities and zones. The Kunark maps show its layout, and the zone connection maps mark every place it leads to.

## Install

1. Download `Reihans-Atlas-0.10.0.zip` from the [latest release](../../releases/latest).
2. Extract it into the `maps` folder inside your EverQuest Legends folder, usually:
   ```
   C:\Users\Public\Daybreak Game Company\Installed Games\EverQuest Legends\maps
   ```
   The nine map folders should sit directly inside `maps`, not inside another folder.
3. In game, press **M** and pick a map from the drop-down at the upper left.

The full set takes about 740 MB once extracted. The game's own map files are never changed. To remove the atlas, delete its nine folders.

## Good to know

- **Ignore the game's arrow on these maps.** It follows your position inside the zone, not on the chart.
- **Zoom in for small names.** The game limits how far you can zoom out, so the world map is dense at full view.
- **This is a beta.** Not every zone has been checked in game. Reihan guarantees his maps, so if one is slow, faded or wrong, please [open an issue](../../issues) with the map name, the zone and a screenshot.

## How the maps are made

The maps are drawn by the Python scripts in `src`. Zone links and exit positions are read from the game's own map files. Teleport destinations come mainly from the [EverQuest Legends Wiki](https://eqlwiki.com). Coastlines and the rough placement of zones follow the published EverQuest continent maps, redrawn as simple lines. No files from other map packs are included.

To build them yourself you need Python 3 with `numpy`, `scipy` and `opencv-python`, and an EverQuest Legends install:

```
set EQL_MAPS=C:\path\to\EverQuest Legends\maps
python src/pack.py
```

The zip is written to the current folder. `python src/previews.py previews` redraws the pictures on this page.

## License

The maps and the code are free to use, change and share under the [MIT License](LICENSE). It covers this project's own work, not EverQuest itself, whose names and world belong to Daybreak Game Company.

## Credits

Unofficial fan project, not affiliated with or endorsed by Daybreak Game Company. EverQuest is a trademark of Daybreak Game Company LLC.
