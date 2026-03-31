import cv2
import os
from config import *
from utils.logger import logger

os.makedirs(OUTPUT_DIR, exist_ok=True)


def generate_depth_map(left_path, right_path):

    imgL = cv2.imread(left_path, cv2.IMREAD_GRAYSCALE)
    imgR = cv2.imread(right_path, cv2.IMREAD_GRAYSCALE)

    if imgL is None or imgR is None:
        raise ValueError("Images could not be loaded")

    imgL = cv2.resize(imgL, (IMAGE_WIDTH, IMAGE_HEIGHT))
    imgR = cv2.resize(imgR, (IMAGE_WIDTH, IMAGE_HEIGHT))

    imgL = cv2.equalizeHist(imgL)
    imgR = cv2.equalizeHist(imgR)

    stereo = cv2.StereoSGBM_create(
        minDisparity=0,
        numDisparities=NUM_DISPARITIES,
        blockSize=BLOCK_SIZE,
        P1=8 * 3 * BLOCK_SIZE ** 2,
        P2=32 * 3 * BLOCK_SIZE ** 2
    )

    disparity = stereo.compute(imgL, imgR).astype("float32") / 16.0

    disp_norm = cv2.normalize(disparity, None, 0, 255, cv2.NORM_MINMAX)
    disp_norm = disp_norm.astype("uint8")

    disp_color = cv2.applyColorMap(disp_norm, cv2.COLORMAP_JET)

    output_path = os.path.join(OUTPUT_DIR, "depth.png")
    cv2.imwrite(output_path, disp_color)

    logger.info(f"Depth map saved at {output_path}")

    return output_path
