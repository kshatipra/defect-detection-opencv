"""Inspects 400 parts, prints how often the answer is right and saves some examples."""

import cv2
import numpy as np

from inspector import Inspector, draw_result
from samples import KINDS, draw_part


def main():
    # Seeds below 1000 are for learning, seeds from 1000 on are for testing.
    inspector = Inspector([draw_part("good", seed) for seed in range(20)])

    examples = []
    for kind in KINDS:
        parts = [draw_part(kind, seed) for seed in range(1000, 1100)]
        results = [inspector.inspect(part) for part in parts]
        right = sum(result.is_good == (kind == "good") for result in results)
        print(f"{kind:8} {right} of {len(parts)} judged correctly")
        examples.append(draw_result(parts[0], results[0]))

    cv2.imwrite("docs/result.png", np.hstack(examples))
    print("Saved docs/result.png")


if __name__ == "__main__":
    main()
