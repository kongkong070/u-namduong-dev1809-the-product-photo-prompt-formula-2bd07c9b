import os
import shutil

ENTRY = """Formula: Studio e-commerce photo of [product, material, colour, one true detail], centred, filling 70% of square frame, label legible if present, [angle: three-quarter, eye level], [lens: 85mm, f/8, tack-sharp], [light: softbox left, white fill right, rim light behind], seamless [background colour] backdrop, on [surface], soft shadow beneath, true shape and colours, premium catalogue style; swap only bracketed slots; no hands, props, added text, glare, distortion, extra objects.
Example: Studio photo of a matte terracotta stoneware teapot, speckled glaze, bamboo handle, centred, three-quarter eye-level, 85mm f/8, softbox left, fill right, rim behind, seamless warm-ivory backdrop, pale oak surface, soft shadow, premium catalogue style, no props or text.
"""


def main():
    output_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
