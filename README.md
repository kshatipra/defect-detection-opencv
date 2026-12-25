# Defect detection with OpenCV

Checks pictures of round metal parts for scratches, holes and dents, and marks where the damage is.

![One good part and three damaged ones](docs/result.png)

## Run it

```
pip install -r requirements.txt
python3 main.py
```

## How it works

The program learns what a good part looks like by averaging 20 pictures of good parts. A new part is compared with this average:

1. Remove noise with a median filter and even out the brightness.
2. Subtract the average picture. Whatever is left is different from a good part.
3. Keep only clear differences and remove tiny dots.
4. Every remaining spot of at least 40 pixels is a defect.

It never needs pictures of defects, which is practical, because factories have many good parts and few bad ones.

## Results

All 400 test parts are judged correctly, 100 of each kind. Don't read too much into that: the pictures are drawn by `samples.py` and are much easier than real ones. The parts always lie in exactly the same place, for example. If a part is moved or rotated, it has to be lined up first, and that isn't built in.

A good next step would be real pictures, such as the MVTec AD dataset.

Tests: `pytest`
