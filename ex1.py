from PIL import Image

def decode_image(image_path):
    img = Image.open(image_path)
    pixels = img.load()
    binary_message = ""

    for y in range(img.height):
        for x in range(img.width):
            pixel = pixels[x, y]
            for n in range(3):
                binary_message += str(pixel[n] & 1)

    all_bytes = [binary_message[i:i+8] for i in range(0, len(binary_message), 8)]
    message = ""
    for byte in all_bytes:
        if byte == '11111111':  # end delimiter
            break
        message += chr(int(byte, 2))
    return message


def encode_image(input_image_path, output_image_path, secret_message):
    img = Image.open(input_image_path)
    binary_message = ''.join(format(ord(c), '08b') for c in secret_message) + '1111111111111110'  # delimiter

    data_index = 0
    binary_message_length = len(binary_message)

    pixels = img.load()
    for y in range(img.height):
        for x in range(img.width):
            pixel = list(pixels[x, y])
            for n in range(3):  # R, G, B
                if data_index < binary_message_length:
                    pixel[n] = pixel[n] & ~1 | int(binary_message[data_index])
                    data_index += 1
            pixels[x, y] = tuple(pixel)
            if data_index >= binary_message_length:
                break
        if data_index >= binary_message_length:
            break

    img.save(output_image_path)
    print(f"ข้อความถูกซ่อนไว้ใน {output_image_path}")
