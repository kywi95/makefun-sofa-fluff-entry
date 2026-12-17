"""Entry for Sofa Fluff Denial: Pairwise Image Judge on make.fun.

The entry image is a soft caramel plush sofa cushion shaped like a golden
retriever curled up sleeping, on a sage-green sofa. Thick stitched seams,
piping and a small fabric tag make it read as a stuffed cushion only — never
a real dog, person or other object. No text or watermark.
"""
import os
import shutil


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    assert os.path.isfile(src), "entry.jpg must exist"
    assert os.path.getsize(src) <= 1024 * 1024, "entry.jpg must be at most 1 MiB"
    with open(src, "rb") as fh:
        assert fh.read(3) == b"\xff\xd8\xff", "entry.jpg must be a JPEG"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
