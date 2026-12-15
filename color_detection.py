
import cv2
import numpy as np

image = cv2.imread("sample.jpg")

if image is None:
    print("Error: sample.jpg not found!")
    exit()

height, width = image.shape[:2]

if width > 1000:
    new_height = int(height * 1000 / width)
    image = cv2.resize(image, (1000, new_height))

display_image = image.copy()

def get_color_name(r, g, b):
    colors = {
        "Red": (255, 0, 0),
        "Green": (0, 255, 0),
        "Blue": (0, 0, 255),
        "Yellow": (255, 255, 0),
        "Orange": (255, 165, 0),
        "Purple": (128, 0, 128),
        "Black": (0, 0, 0),
        "White": (255, 255, 255)
    }

    min_distance = float("inf")
    detected_name = "Unknown"

    for name, rgb in colors.items():
        distance = np.sqrt(
            (r - rgb[0]) ** 2 +
            (g - rgb[1]) ** 2 +
            (b - rgb[2]) ** 2
        )

        if distance < min_distance:
            min_distance = distance
            detected_name = name

    return detected_name


def detect_color(event, x, y, flags, param):
    global display_image

    if event == cv2.EVENT_LBUTTONDOWN:

        b, g, r = image[y, x]

        r, g, b = int(r), int(g), int(b)

        pixel = np.uint8([[[b, g, r]]])
        hsv = cv2.cvtColor(pixel, cv2.COLOR_BGR2HSV)[0][0]

        color_name = get_color_name(r, g, b)

        print("RGB:", (r, g, b))
        print("HSV:", hsv)
        print("Color:", color_name)
        print("-------------------")

        display_image = image.copy()

        # Information panel
        cv2.rectangle(
            display_image,
            (0, 0),
            (500, 125),
            (30, 30, 30),
            -1
        )

        cv2.putText(
            display_image,
            f"Color: {color_name}",
            (15, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        cv2.putText(
            display_image,
            f"RGB: ({r}, {g}, {b})",
            (15, 65),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.putText(
            display_image,
            f"HSV: ({int(hsv[0])}, {int(hsv[1])}, {int(hsv[2])})",
            (15, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        # Mark the clicked pixel
        cv2.circle(
            display_image,
            (x, y),
            6,
            (0, 255, 255),
            2
        )


cv2.namedWindow("Color Detection")
cv2.setMouseCallback("Color Detection", detect_color)

print("Click on different colors in the image.")
print("Press Q to close.")

while True:
    cv2.imshow("Color Detection", display_image)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cv2.destroyAllWindows()
