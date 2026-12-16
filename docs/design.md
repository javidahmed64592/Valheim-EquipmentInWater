# Equipment In Water: Design

## Aim

Use weapons, tools and shields while swimming. Swimming itself stays as it is.

## How It Works

The game empties the player's hands in water in three places. Each one asks `IsSwimming()`, and each patch makes that one question answer "no", inside that one method:

| Method | What the game does in water | Part of the mod |
|---|---|---|
| `Humanoid.UpdateEquipment` | Puts away what is in the hands, every frame | Core |
| `Humanoid.EquipItem` | Refuses to equip anything | Core |
| `Player.Update` | Doesn't take items back out with the hide/show weapons key | "Show weapons key while swimming" |

Everything else, such as movement and stamina, still sees that the player is swimming.

## Decisions

- **Stamina and swimming are left alone.** Attacks cost stamina as usual, and it doesn't come back while swimming. The README says so, and that's enough.
