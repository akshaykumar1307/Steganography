from PIL import Image

def encode_image(image_path, message, output_path):
    img = Image.open(image_path)
    message += "#####"
    binary = ''.join(format(ord(c), '08b') for c in message)

    pixels = img.load()
    index = 0

    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j]

            if index < len(binary):
                r = int(bin(r)[2:9] + binary[index], 2)
                index += 1

            pixels[i, j] = (r, g, b)

    img.save(output_path)


def decode_image(image_path):
    img = Image.open(image_path)
    pixels = img.load()

    binary = ""

    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j]
            binary += bin(r)[-1]

    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    message = ""

    for c in chars:
        message += chr(int(c, 2))
        if message.endswith("#####"):
            break

    return message.replace("#####", "")
