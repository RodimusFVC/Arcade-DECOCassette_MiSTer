<p align="center">
  <img src="Useful Information/AnglerDangler.png" width="260">
  <img src="Useful Information/AstroFantasia.png" width="260">
  <img src="Useful Information/BoulderDash.png" width="260">
  <img src="Useful Information/BurgerTime.png" width="260">
  <img src="Useful Information/BurninRubber.png" width="260">
  <img src="Useful Information/ClusterBuster.png" width="260">
  <img src="Useful Information/DECODarksoftMultigame.png" width="260">
  <img src="Useful Information/DECOTestTape.png" width="260">
  <img src="Useful Information/DECOWidelMultigame.png" width="260">
  <img src="Useful Information/DSTelejan.png" width="260">
  <img src="Useful Information/Explorer.png" width="260">
  <img src="Useful Information/FightingIceHockey.png" width="260">
  <img src="Useful Information/FlashBoy.png" width="260">
  <img src="Useful Information/FlyingBall.png" width="260">
  <img src="Useful Information/HighwayChase.png" width="260">
  <img src="Useful Information/LocknChase.png" width="260">
  <img src="Useful Information/LuckyPoker.png" width="260">
  <img src="Useful Information/Manhattan.png" width="260">
  <img src="Useful Information/MissionX.png" width="260">
  <img src="Useful Information/Nebula.png" width="260">
  <img src="Useful Information/NightStar.png" width="260">
  <img src="Useful Information/OceanToOcean.png" width="260">
  <img src="Useful Information/OozumouGrandSumo.png" width="260">
  <img src="Useful Information/PeterPeppersIceCreamFactory.png" width="260">
  <img src="Useful Information/ProBowling.png" width="260">
  <img src="Useful Information/ProSoccer.png" width="260">
  <img src="Useful Information/ProTennis.png" width="260">
  <img src="Useful Information/RootinTootin.png" width="260">
  <img src="Useful Information/ScrumTry.png" width="260">
  <img src="Useful Information/Skater.png" width="260">
  <img src="Useful Information/SuperAstroFighter.png" width="260">
  <img src="Useful Information/SuperDoublesTennis.png" width="260">
  <img src="Useful Information/SweetHeart.png" width="260">
  <img src="Useful Information/Terranean.png" width="260">
  <img src="Useful Information/TheTower.png" width="260">
  <img src="Useful Information/Tornado.png" width="260">
  <img src="Useful Information/TournamentProGolf.png" width="260">
  <img src="Useful Information/TreasureIsland.png" width="260">
  <img src="Useful Information/Zeroize.png" width="260">
</p>

<h1 align="center">DECO Cassette FPGA Core</h1>

<p align="center">
  Arcade hardware implementation for MiSTer FPGA
</p>

---

## Overview

FPGA implementation of the **DECO Cassette System (1980–1985)** by Data East: one cabinet whose BIOS loads each game
from a cassette tape, with a security dongle per game. The core runs the whole library, plus the DECO test tape and the
Darksoft and Widel multigames. The `.mra` you launch selects the tape, the BIOS and the dongle.

This core targets MiSTer FPGA and aims for accurate gameplay behavior, video timing, and sound reproduction.

---

## Core Information

| Field        | Value |
|--------------|--------|
| Core Name    | DECO Cassette |
| Developer    | Data East |
| Players      | 1–2 alternating |

## Games

36 games, 2 multigames and the DECO Test Tape, plus 22 other versions in `_alternatives`:

| Game | Year | Genre | MAME set | Other versions (`_alternatives`) |
|------|------|-------|----------|----------------------------------|
| Angler Dangler | 1982 | Sports | `cadanglr` | Fishing (Japan) |
| Astro Fantasia | 1981 | Shooter | `castfant` | – |
| Boulder Dash | 1985 | Maze | `cbdash` | – |
| Burger Time | 1982 | Platformer | `cbtime` | Hamburger (Japan) |
| Burnin Rubber | 1982 | Driving | `cburnrub` | Bump 'n' Jump, Burnin Rubber (Japan), Burnin Rubber (Set 2) |
| Cluster Buster | 1983 | Action | `cgraplop` | Graplop (Japan), Graplop (Prototype) |
| DECO Darksoft Multigame | 2022 | Multigame | `decodark` | DECO Darksoft Multigame (v15), DECO Darksoft Multigame (v16) |
| DECO Test Tape | 1981 | Utility | `ctsttape` | – |
| DECO Widel Multigame | 2008 | Multigame | `decomult` | – |
| DS Telejan | 1981 | Mahjong | `cdsteljn` | – |
| Explorer | 1982 | Action | `cexplore` | – |
| Fighting Ice Hockey | 1984 | Sports | `cfghtice` | – |
| Flash Boy | 1981 | Action | `cfboy0a1` | – |
| Flying Ball | 1985 | Action | `cflyball` | – |
| Highway Chase | 1980 | Driving | `chwy` | – |
| Lock'n'Chase | 1981 | Maze | `clocknch` | Lock'n'Chase (Japan) |
| Lucky Poker | 1981 | Casino | `cluckypo` | – |
| Manhattan (Japan) | 1981 | Action | `cmanhat` | – |
| Mission-X | 1982 | Shooter | `cmissnx` | – |
| Nebula | 1981 | Shooter | `cnebula` | – |
| Night Star | 1983 | Shooter | `cnightst` | Night Star (Set 2) |
| Ocean To Ocean | 1981 | Action | `cocean6b` | Ocean To Ocean (Japan) |
| Oozumou - Grand Sumo | 1984 | Sports | `coozumou` | – |
| Peter Pepper's Ice Cream Factory | 1984 | Platformer | `cppicf` | Peter Pepper's Ice Cream Factory (Set 2) |
| Pro Bowling | 1983 | Sports | `cprobowl` | – |
| Pro Soccer | 1983 | Sports | `cpsoccer` | Pro Soccer (Japan) |
| Pro Tennis | 1982 | Sports | `cptennis` | Pro Tennis (Japan) |
| Rootin' Tootin' | 1983 | Action | `clapapa2` | La-Pa-Pa |
| Scrum Try | 1984 | Sports | `cscrtry` | Scrum Try (Set 2) |
| Skater | 1983 | Action | `cskater` | – |
| Super Astro Fighter | 1981 | Shooter | `csuperas` | – |
| Super Doubles Tennis | 1983 | Sports | `csdtenis` | – |
| Sweet Heart | 1982 | Action | `csweetht` | Disco No.1 |
| Terranean | 1981 | Shooter | `cterrani` | – |
| The Tower | 1981 | Climbing | `ctower` | – |
| Tornado | 1982 | Shooter | `ctornado` | – |
| Tournament Pro Golf | 1981 | Sports | `cprogolf` | 18 Challenge Pro Golf, Tournament Pro Golf (Japan) |
| Treasure Island | 1981 | Action | `ctisland` | Treasure Island (Europe), Treasure Island (Set 2) |
| Zeroize | 1983 | Shooter | `czeroize` | – |

---

## Controls

Default MiSTer gamepad mapping:

| Games | D-Pad / Joystick | A | B | X | Y | Select | Start | Right Shoulder | Left Shoulder |
|-------|------------------|---|---|---|---|--------|-------|----------------|---------------|
| All games except The Tower and DS Telejan | Move | Button 1 | Button 2 | – | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |
| The Tower | Move | Right stick Right | Right stick Down | Right stick Up | Right stick Left | Insert Coin | 1 Player Start | 2 Player Start | Pause |
| DS Telejan | – | – | – | – | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |

The Tower's right stick also works on the pad's right analog stick.

DS Telejan's mahjong panel is on the keyboard: tiles **A–N** on the letter keys, **Chi** = Space, **Pon** = left Alt,
**Kan** = left Ctrl, **Reach** = left Shift, **Ron** = Z.

Every game also takes coins and starts from the keyboard: **5** / **6** = Insert Coin, **1** / **2** = 1 / 2 Player Start.

---

## Features

- Arcade-accurate CPU timing
- Games load from their cassette images through the original BIOS and tape path, with each game's security dongle
- Fast Load option: tape loading at 2x, 4x, 8x, 16x or PLAID speed
- Sprite priority and layer handling
- High score saving support on 20 games and their other versions: Angler Dangler, Astro Fantasia, Boulder Dash,
  Burger Time, Burnin Rubber, Cluster Buster, Fighting Ice Hockey, Flash Boy, Lock'n'Chase, Mission-X, Night Star,
  Pro Bowling, Pro Soccer, Pro Tennis, Rootin' Tootin', Scrum Try, Super Astro Fighter, Sweet Heart, Terranean, Tornado
- Flip Screen option: the whole picture turned 180° in the core (HDMI and analog)
- Pause options: pause while the OSD is open, dim the video after 10 s
- MiSTer-compatible .mra provided
- Verified ROM definitions with checksums

---

## ROM Requirements

ROM files are **not included**.

To use this arcade core, you must provide legally obtained ROM files.

To simplify setup:

- `.mra` files are provided in the **Releases** section.
- The `.mra` specifies all required ROM files along with checksums.
- The ROM `.zip` filename corresponds to the naming convention used by the MAME project.

For setup instructions and environment configuration, refer to:

MiSTer Arcade ROM guide:  
https://github.com/MiSTer-devel/Main_MiSTer/wiki/Arcade-Roms

---

## Installation

1. Copy the core `.rbf` file to your MiSTer `/_Arcade/cores` folder.
2. Copy the `.mra` files to your MiSTer `/_Arcade` folder, including the `_alternatives` folder (other versions of
   the games).
3. Place the appropriate ROM `.zip` files in your `/games/mame` directory.
4. Launch the core from the MiSTer Arcade menu.

---

## Legal Notice

This project contains **no copyrighted game data**.

Users are responsible for obtaining and using ROM files in accordance with applicable laws.

Do not request ROM files in issues or discussions.

---

## Credits

FPGA core development: RodimusFVC  
Original arcade games © Data East
