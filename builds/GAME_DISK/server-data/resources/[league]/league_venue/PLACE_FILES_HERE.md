# league_venue — where the Rooftop Eclipse Tower files go

The venue is the **Rooftop Eclipse Tower MLO** already on disk:
`downloads/MLO_Rooftop_Eclipse_Tower.zip` (classified in
`builds/gta_batch_1/PACK_README.md`, item 25).

FiveM plays the **LEGACY** edition of GTA V, so use the **LEGACY** pair
from the zip (rooftop + garage), not the ENHANCED pair.

## Steps

1. Unzip `MLO_Rooftop_Eclipse_Tower.zip` somewhere scratch.
2. Open the LEGACY **rooftop** `dlc.rpf` in OpenIV (or CodeWalker) and
   extract its full contents.
3. Put the extracted map files (`.ymap`, `.ytyp`, `.ydr`, `.ytd`, and the
   interior files) into this resource like this:

   ```
   league_venue/
     fxmanifest.lua        (already here)
     stream/               <- all extracted map files go in here,
                              keeping any subfolder layout the rpf used
   ```

4. Do the same for the LEGACY **garage** `dlc.rpf` — either a second
   folder in `stream/`, or a copy of this resource named `league_garage`.
5. In `fxmanifest.lua`, uncomment the `this_is_a_map` / `files` /
   `data_file` block. If the extracted pack ships its own
   `DLC_ITYP_REQUEST` list or an `fxmanifest` of its own, use theirs —
   it knows its own file names.
6. In `server.cfg`, uncomment `ensure league_venue`.
7. Restart the server. Fly to the tower roof (the league_core teleport
   already puts players at the roof spot from the pack's own Menyoo
   file: **-754.63, 341.14, 245.0**).

Until these files are placed, the league still runs — players teleport
to the stock game's Eclipse Tower roof, which has no court on it yet.
The court appears the day this resource is filled in.
