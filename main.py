"""Steam Dragon Service — entry for Eight Arms, One Ramen Pot.

The joke of this picture is a contrast of temperaments. On one side, a
small friendly dragon made entirely of ramen steam curls happily around
a paper lantern, delighted with itself, all soft white swirls and a
goofy grin. On the other side, the octopus chef who accidentally created
it could not care less: half-lidded eyes, flat mouth, one arm raised in
a lazy shooing gesture while the other arms keep working — noodles
lifted high from the bubbling pot, a ladle mid-pour, a steaming bowl
sliding across the counter toward the regulars.

That deadpan multitasking is the storytelling engine. The counter is
busy with a cat in a teal jacket, a kid in a yellow hoodie and an old
man with a grey beard, each already eating, so the kitchen feels lived
in rather than staged. Warm amber lantern light against the blue night
window gives the scene its inviting glow, and the steam forms an
S-curve from pot to dragon that the eye follows in one sweep, which is
what makes the gag readable even as a tiny thumbnail.

The artwork itself ships beside this file as art.png, a 1024 by 1024
PNG kept under the one-mebibyte gate. This program's whole job is to
deliver those exact bytes to the grader: it resolves art.png relative
to its own location, reads it, and writes it out as entry.png inside
whatever output directory the runner names. No image library, no
network, no randomness — the same picture every run, byte for byte.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "art.png")
    with open(source, "rb") as handle:
        picture = handle.read()
    if not picture.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("art.png is not a PNG file; refusing to ship it")
    if len(picture) > 1024 * 1024:
        raise ValueError("art.png exceeds the one-mebibyte gate")
    destination = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.png")
    with open(destination, "wb") as handle:
        handle.write(picture)
    print(f"entry.png written: {len(picture)} bytes")


if __name__ == "__main__":
    main()
