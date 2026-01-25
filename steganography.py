from PIL import Image

# Convert image to grayscale
def convert_to_grayscale(image):
    return image.convert("L")

# Encode message
def encode(image, message):
    message += "#####"
    binary = ''.join([format(ord(i), "08b") for i in message])

    pixels = list(image.getdata())
    new_pixels = []

    data_index = 0

    for pixel in pixels:
        if data_index < len(binary):
            new_pixel = (pixel & ~1) | int(binary[data_index])
            data_index += 1
        else:
            new_pixel = pixel
        new_pixels.append(new_pixel)

    image.putdata(new_pixels)
    return image

# Decode message
def decode(image):
    pixels = list(image.getdata())
    binary = ""

    for pixel in pixels:
        binary += str(pixel & 1)

    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    message = ""

    for char in chars:
        message += chr(int(char, 2))
        if message.endswith("#####"):
            break

    return message.replace("#####", "")
