# Four-servo dog

<img src="images/walking.gif" width="720" alt="A robot dog with an open yellow frame, black servos and a blue battery walks across a pale blue floor">

A robot dog you drive from your phone. One servo swings each leg, and the frame is only as much plastic as it takes to hold the parts. It makes its own Wi-Fi network, so there's no app to install. A CyberBrick remote works in place of the phone.

**Nobody has printed it or run it on real parts yet.** In simulation it walks about 45 mm a second. Have someone qualified check the design and wiring before you rely on it.

**[Build it](BUILD.md)**: 13 steps with pictures, about 25 g of filament.

<img src="images/exploded-view.png" width="620" alt="Exploded view with numbered parts. From the top: shield, core and switch, frame, servos, horns and legs, battery and strap.">

## What you need

It is built from Bambu Lab's CyberBrick parts: a core, a receiver shield, four PG001 servos, a power switch, a 7.4 V battery and its charger. They came to about $50 in December 2026. The [build guide](BUILD.md#lay-out-the-parts) has every part with its link, and [compares the kits](BUILD.md#for-a-remote-buy-the-beginner-kit-and-three-more-servos).

Use PG001, the 180° servo. PG002 looks the same but spins freely, and it won't work here.

## Print

| File | What's in it |
|---|---|
| [1-test-leg.3mf](print/1-test-leg.3mf) | One leg. Print this first to check that the servo's horn fits. |
| [2-robot-dog.3mf](print/2-robot-dog.3mf) | The frame, the battery strap and four legs |

## The programs

Both are MicroPython, and they run on the software already on the board.

| Folder | Drives it from |
|---|---|
| [firmware](firmware) | Your phone. Load this one first, because you trim the legs with it. |
| [firmware/remote](firmware/remote) | A CyberBrick remote |

**Change the Wi-Fi password** near the top of `main.py` before you load it. The one in the file is public.

**Don't install or update MicroPython on the board.** Bambu says outside tools can ruin it for good.

## Battery care

The battery is lithium. Charge it outside the dog, stay with it, and take it out when you store the dog. [Read this first](BUILD.md#charge-the-battery-outside-the-dog).

## The design files

`design/` holds the source of every part as plain text: the sizes, shapes and how they fit together. The parts were designed with Claude in its 3D Builds tool, and the text is written for that tool. To print, you only need the files in `print/`.

## License

[MIT](LICENSE). Build it, change it, share it.
