"""Compares a part with the average of good parts and marks what is different."""

from dataclasses import dataclass

import cv2
import numpy as np


@dataclass
class Result:
    is_good: bool
    boxes: list[tuple[int, int, int, int]]  # x, y, width, height of every defect


class Inspector:
    def __init__(self, good_images: list[np.ndarray], threshold: int = 25, min_area: int = 40):
        """threshold: brightness difference that counts. min_area: smallest defect in pixels."""
        prepared = [self._prepare(image) for image in good_images]
        self.reference = np.mean(prepared, axis=0)  # averaging removes the noise
        self.threshold = threshold
        self.min_area = min_area

    @staticmethod
    def _prepare(image: np.ndarray) -> np.ndarray:
        """Less noise, and the same middle brightness for every picture."""
        smooth = cv2.medianBlur(image, 5).astype(np.float32)
        return smooth - np.median(smooth)

    def difference(self, image: np.ndarray) -> np.ndarray:
        """A black and white picture: white where the part differs from a good one."""
        difference = np.abs(self._prepare(image) - self.reference)
        mask = (difference > self.threshold).astype(np.uint8) * 255
        # "Opening" removes single white dots and thin lines along the edge of the part.
        return cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))

    def inspect(self, image: np.ndarray) -> Result:
        count, _, stats, _ = cv2.connectedComponentsWithStats(self.difference(image))
        # Entry 0 is the background, so the defects start at 1.
        boxes = [tuple(int(v) for v in stats[i][:4]) for i in range(1, count)
                 if stats[i][cv2.CC_STAT_AREA] >= self.min_area]
        return Result(is_good=not boxes, boxes=boxes)


def draw_result(image: np.ndarray, result: Result) -> np.ndarray:
    picture = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
    color = (80, 200, 80) if result.is_good else (60, 60, 230)
    for x, y, width, height in result.boxes:
        cv2.rectangle(picture, (x - 5, y - 5), (x + width + 5, y + height + 5), color, 2)
    text = "GOOD" if result.is_good else "DEFECT"
    cv2.putText(picture, text, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
    return picture
