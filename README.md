[![CI](https://img.shields.io/github/actions/workflow/status/javidahmed64592/valheim-equipmentinwater/ci.yml?branch=main&style=flat-square&label=CI&logo=github)](https://github.com/javidahmed64592/valheim-equipmentinwater/actions/workflows/ci.yml)
[![Package](https://img.shields.io/github/actions/workflow/status/javidahmed64592/valheim-equipmentinwater/package.yml?branch=main&style=flat-square&label=Package&logo=github)](https://github.com/javidahmed64592/valheim-equipmentinwater/actions/workflows/package.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

# EquipmentInWater

Use your equipment while in the water.

While swimming you can equip weapons, tools and shields, keep them in your hands, and take them back out with the hide/show weapons key.
Using them still costs stamina as usual, and stamina doesn't regenerate while swimming, so keep an eye on it in deep water.

![Game Screenshot](https://github.com/javidahmed64592/Valheim-EquipmentInWater/raw/main/images/game_screenshot_1.png)

## Configuration

The settings are in `BepInEx/config/javidahmed64592.equipmentinwater.cfg`.
The only one, `DisabledFeatures` under `[Debug]`, is for testing: it turns parts of the mod off by name. Leave it empty to play normally. It takes effect when the game restarts.

## Compatibility

- Other mods that change swimming, or what the player can do in water, may conflict with this mod.
- If a game update breaks part of the mod, that part turns off on its own and the log says which one; the rest keeps working.
- This mod has not been tested with a gamepad, only with keyboard and mouse.

## Uninstalling

Nothing is saved to your world or character, so the mod can be removed at any time.

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/javidahmed64592/Valheim-EquipmentInWater/blob/main/LICENSE) file for details.
