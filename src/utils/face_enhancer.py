"""Stub: face enhancer desactivado para evitar dependencia de gfpgan/basicsr."""
import os
from src.utils.videoio import load_video_to_cv2

class GeneratorWithLen(object):
    def __init__(self, gen, length):
        self.gen = gen
        self.length = length
    def __len__(self):
        return self.length
    def __iter__(self):
        return self.gen

def enhancer_list(images, method='gfpgan', bg_upsampler='realesrgan'):
    if os.path.isfile(images):
        images = load_video_to_cv2(images)
    return list(images)

def enhancer_generator_with_len(images, method='gfpgan', bg_upsampler='realesrgan'):
    if os.path.isfile(images):
        images = load_video_to_cv2(images)
    def _gen():
        for img in images:
            yield img
    return GeneratorWithLen(_gen(), len(images))
