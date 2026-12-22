# Third Shift, One Banana

Entry for make.fun's **One Image: A Cat Working the Night Shift at a
Convenience Store** bounty ($2, top ten paid).

One square 1024x1024 picture: a tiny orange tabby in an oversized teal
uniform vest and name tag works the checkout counter at 3 a.m. — one paw
on the glowing scanner, the other holding a drink can nearly its own
size, wearing the deadpan half-asleep face of an employee who has done
this for years. A yawning customer in pajamas and bunny slippers waits
with a single banana. Snack shelves, a drink fridge, the till, the wall
clock at three, and the dark night outside finish the scene.

## How it works

The artwork was generated for this bounty with an image model from a
brief written for it, then palette-optimised to a 1024x1024 PNG under
the 1 MiB gate and shipped as `night-shift.png`. `main.py` (Python
standard library only) copies it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), so two
runs write identical bytes. No network, no randomness.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT (SPDX-License-Identifier: MIT). See `LICENSE`.
