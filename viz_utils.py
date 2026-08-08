import numpy as np
from PIL import Image, ImageDraw


def plot_rect(image, boxes, scale=True):
    """
    Draws bounding boxes on an image.
    Args:
        image: numpy array of shape (H, W, 3)
        boxes: numpy array of shape (N, 4), format [x1, y1, x2, y2]
        scale: if True, assumes boxes are normalized [0, 1] and scales them to image dimensions
    """
    img = Image.fromarray(np.uint8(image))
    draw = ImageDraw.Draw(img)
    h, w = img.size

    for k in range(boxes.shape[0]):
        box = boxes[k, :]
        if scale:
            x1, y1, x2, y2 = box[0] * w, box[1] * h, box[2] * w, box[3] * h
        else:
            x1, y1, x2, y2 = box

        x1, y1 = max(0.0, min(w, x1)), max(0.0, min(h, y1))
        x2, y2 = max(0.0, min(w, x2)), max(0.0, min(h, y2))

        draw.rectangle((x1, y1, x2, y2), outline='green', width=3)

    return np.asarray(img)
