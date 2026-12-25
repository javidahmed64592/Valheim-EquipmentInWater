"""Weapons in hand while swimming.

    devharness --profile Dev check game-checks/swimming.py --use bin/Release/EquipmentInWater.dll
"""

import math
import time

MODS = ["EquipmentInWater"]

# Deep water in the test world.
SITE = (100, 40)
WATER = 30


def before_each(game):
    """Start in deep water at noon, unnoticed, with a sword in hand and an axe in the bags."""
    game.console("tod 0.5")
    game.console("env Clear")
    game.cheat("god", True)
    game.cheat("ghost", True)
    if math.dist(game.state()["position"][::2], SITE) > 50:
        game.console(f"goto {SITE[0]} {SITE[1]}")
    game.wait_until(lambda: swims(game) and game.state()["takesInput"], "the character to swim", timeout=60)
    if not item(game, "SwordIron"):
        game.give("SwordIron")
        game.give("AxeIron")


def swims(game):
    """Whether the character floats at the site, in water it can't stand in."""
    before = game.state()["position"]
    time.sleep(0.5)
    after = game.state()["position"]
    return math.dist(after[::2], SITE) < 20 and WATER - 3 < after[1] < WATER and abs(before[1] - after[1]) < 0.3


def item(game, prefab):
    """The item in the inventory, or None."""
    return next((item for item in game.state()["inventory"] if item["prefab"] == prefab), None)


def press_slot(game, prefab):
    """Press the hotbar key of an item."""
    game.press(str(item(game, prefab)["slot"][0] + 1))


def check_equip_and_keep(game):
    """A weapon can be taken in hand while swimming, stays there, and can be changed for another."""
    for prefab in ("SwordIron", "AxeIron"):
        press_slot(game, prefab)
        game.wait_until(lambda prefab=prefab: item(game, prefab)["equipped"], f"{prefab} to be in hand")
        time.sleep(2)
        game.expect(swims(game), "the character to still swim")
        game.expect(item(game, prefab)["equipped"], f"{prefab} to stay in hand")


def check_hide_and_show(game):
    """R puts the weapon away while swimming, and takes it back out."""
    if not item(game, "SwordIron")["equipped"]:
        press_slot(game, "SwordIron")
    for shown in (False, True):
        time.sleep(1)
        game.press("R")
        game.wait_until(
            lambda shown=shown: item(game, "SwordIron")["equipped"] == shown,
            f"the sword to be {'back in hand' if shown else 'away'}",
        )
    game.expect(swims(game), "the character to still swim")
