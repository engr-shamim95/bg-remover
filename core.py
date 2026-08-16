from pathlib import Path
from PIL import Image
import rembg
import numpy as np


def remove_bg(
    input_path: str,
    output_path: str,
    alpha_matting: bool = False,
    bgcolor: tuple | None = None,
) -> Path:
    input_path = Path(input_path)
    output_path = Path(output_path)

    with open(input_path, "rb") as f:
        input_data = f.read()

    img = rembg.remove(
        input_data,
        alpha_matting=alpha_matting,
        bgcolor=bgcolor,
        force_return_bytes=False,
    )

    if isinstance(img, bytes):
        output_path.write_bytes(img)
    else:
        img.save(output_path)

    return output_path


def remove_bg_bytes(
    input_bytes: bytes,
    alpha_matting: bool = False,
    bgcolor: tuple | None = None,
) -> bytes:
    img = rembg.remove(
        input_bytes,
        alpha_matting=alpha_matting,
        bgcolor=bgcolor,
        force_return_bytes=True,
    )
    return img


def get_supported_formats() -> list[str]:
    return ["png", "jpg", "jpeg", "webp", "bmp", "tiff"]
