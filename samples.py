"""Draws pictures of round metal parts, good ones and damaged ones."""

import cv2
import numpy as np

SIZE = 300
CENTRE = (SIZE // 2, SIZE // 2)
KINDS = ("good", "scratch", "hole", "dent")


def draw_part(kind: str, seed: int) -> np.ndarray:
    random = np.random.default_rng(seed)
    image = np.full((SIZE, SIZE), 40, np.uint8)
    cv2.circle(image, CENTRE, 120, 170, -1)  # the part
    cv2.circle(image, CENTRE, 35, 40, -1)    # the hole every part has in the middle

    angle = random.uniform(0, 2 * np.pi)
    x = int(CENTRE[0] + 78 * np.cos(angle))
    y = int(CENTRE[1] + 78 * np.sin(angle))
    if kind == "scratch":
        turn = random.uniform(0, np.pi)
        dx, dy = int(22 * np.cos(turn)), int(22 * np.sin(turn))
        cv2.line(image, (x - dx, y - dy), (x + dx, y + dy), int(random.integers(90, 125)), 3)
    elif kind == "hole":
        cv2.circle(image, (x, y), int(random.integers(6, 12)), 45, -1)
    elif kind == "dent":
        cv2.circle(image, (x, y), int(random.integers(9, 15)), int(random.integers(115, 135)), -1)

    # Real pictures differ a little in brightness and always have noise.
    brightness = random.uniform(-10, 10)
    noisy = cv2.GaussianBlur(image, (3, 3), 0) + brightness + random.normal(0, 6, image.shape)
    return np.clip(noisy, 0, 255).astype(np.uint8)
