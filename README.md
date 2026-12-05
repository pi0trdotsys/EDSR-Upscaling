# EDSR Upscaling

**Proof of concept: EDSR-based 4K AI upscaling in TensorFlow · Proof of concept: skalowanie 4K z AI (EDSR) w TensorFlow**

[![License](https://img.shields.io/github/license/pi0trdotsys/EDSR-Upscaling)](LICENSE)

A proof of concept of 4K AI image upscaling with the EDSR model.

## Features

- Loads an image with OpenCV and upscales it 4x with the pre-trained EDSR x4 model
- Saves the result and prints the new resolution
- Checks that the model file exists and prints a download hint if it does not
- Console messages in `ai_upscaling.py` are in Polish

## Tech stack

- Python
- OpenCV (`cv2`) with the `dnn_superres` module
- Pre-trained EDSR x4 TensorFlow model (`EDSR_x4.pb`) from [Saafke/EDSR_Tensorflow](https://github.com/Saafke/EDSR_Tensorflow/tree/master/models)

## Getting started

The repo contains no `requirements.txt`; the script needs OpenCV with the `dnn_superres` module (shipped in the `opencv-contrib-python` package).

1. Install OpenCV: `pip install opencv-contrib-python`
2. Download `EDSR_x4.pb` from the [model repository](https://github.com/Saafke/EDSR_Tensorflow/tree/master/models) and place it at `EDSR_Tensorflow/models/EDSR_x4.pb` (the default `model_path`).
3. Put your input image next to the script as `image.jpeg` (file names are hard-coded at the bottom of `ai_upscaling.py`; edit them as needed).
4. Run `python ai_upscaling.py`. The upscaled image is written to `image_4k_ai.jpeg`.

## Project status

Stable / low activity.

## License

MIT — see [LICENSE](LICENSE).
