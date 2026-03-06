import argparse
import random
from enum import StrEnum
from os import PathLike

from PIL import Image
import numpy as np


class Techniques(StrEnum):
    STRIP = 'strip'
    COLOR_OFFSET = 'color_offset'
    PIXEL_BLOCK = 'pixel_block'

ALL_TECHNIQUES = (Techniques.STRIP, Techniques.COLOR_OFFSET, Techniques.PIXEL_BLOCK)


def create_glitch_art(img_array, num_glitches, techniques):
    height, width, channels = img_array.shape

    for _ in range(num_glitches):
        technique = random.choice(techniques)

        match technique:
            case Techniques.STRIP:
                if random.randint(0, 1):
                    y = random.randint(0, height - 1)
                    strip_height = random.randint(1, min(10, height - y))  # Strip height limit
                    img_array[y:y + strip_height] = np.random.randint(0, 256, (strip_height, width, channels))
                else:
                    x = random.randint(0, width - 1)
                    strip_width = random.randint(1, min(10, width - x))  # Strip width limit
                    img_array[:, x:x + strip_width] = np.random.randint(0, 256, (height, strip_width, channels))

            case Techniques.COLOR_OFFSET:
                channel_offsets = [random.randint(0, 50) for _ in range(channels)]
                for ch in range(channels):
                    img_array[:, :, ch] = np.clip(img_array[:, :, ch] + channel_offsets[ch], 0, 255)

            case Techniques.PIXEL_BLOCK:
                x1 = random.randint(0, width - 1)
                y1 = random.randint(0, height - 1)
                x2 = random.randint(x1, width)
                y2 = random.randint(y1, height)
                img_array[y1:y2, x1:x2] = img_array[random.randint(0, height - 1), random.randint(0, width - 1)]

    return img_array


def main(file_path: PathLike, num_glitch, techniques) -> None:
    img = Image.open(file_path)
    img_arr = np.array(img)

    new_img_arr = create_glitch_art(img_arr, num_glitch, techniques)
    Image.fromarray(new_img_arr).save('671_%s' % file_path)


if __name__ == '__main__':
    argparse = argparse.ArgumentParser()
    argparse.add_argument('file')
    argparse.add_argument("-n", "--number", default=5)
    argparse.add_argument("-t", "--techniques", nargs='+', default=ALL_TECHNIQUES, choices=ALL_TECHNIQUES)
    args = argparse.parse_args()
    main(args.file, args.number, args.techniques)