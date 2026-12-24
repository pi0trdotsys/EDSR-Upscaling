<div align="center">

# EDSR Upscaling

**Enlarges a photo four times with a neural network that rebuilds detail instead of just stretching pixels.**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![CI](https://github.com/pi0trdotsys/EDSR-Upscaling/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/EDSR-Upscaling/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/EDSR-Upscaling)](LICENSE)

[Report a problem](https://github.com/pi0trdotsys/EDSR-Upscaling/issues)

</div>

Ordinary resizing makes a small photo bigger, but also blurry. This script runs the photo through EDSR, a neural network trained for super-resolution, and saves a picture that is four times wider and four times taller. A 960×540 photo becomes 3840×2160, which is 4K. It is a proof of concept: one short script without any options.

## Screenshots

| Before: ordinary enlargement (bicubic) | After: the same fragment from EDSR |
|:---:|:---:|
| <img src="docs/screenshots/before.png" width="400" alt="Fragment of a 320×180 picture enlarged four times with ordinary interpolation: the edges of the trees and mountains are blurred"> | <img src="docs/screenshots/after.png" width="400" alt="The same fragment enlarged four times by the script: the edges of the trees and mountains are sharper"> |

<img src="docs/screenshots/en/terminal.png" width="600" alt="Output of the script in a terminal: loading the photo and the model, processing, the saved file and the new resolution 1280x720">

## Features

- **4× enlargement:** four times the width and four times the height, so 16 times as many pixels.
- **Ready-made model:** it uses the pre-trained EDSR x4 network, so there is nothing to train.
- **Runs on your computer:** the photo is processed by OpenCV locally and is not sent anywhere.
- **Tells you what it does:** it prints every step and the new resolution. If the model file is missing, it says where to download it.

## Getting started

### Install

The script needs OpenCV 4 with the `dnn_superres` module. It comes in the `opencv-contrib-python` package; the plain `opencv-python` does not have it. OpenCV 5 cannot read this model, so keep the `<5` in the command.

```bash
git clone https://github.com/pi0trdotsys/EDSR-Upscaling.git
cd EDSR-Upscaling
pip install "opencv-contrib-python<5"
```

Then download the model `EDSR_x4.pb` (about 38 MB) from the [model repository](https://github.com/Saafke/EDSR_Tensorflow/tree/master/models) and save it as `EDSR_Tensorflow/models/EDSR_x4.pb`:

```bash
mkdir -p EDSR_Tensorflow/models
curl -L -o EDSR_Tensorflow/models/EDSR_x4.pb https://github.com/Saafke/EDSR_Tensorflow/raw/master/models/EDSR_x4.pb
```

### Enlarge a photo

1. Put your photo next to the script and name it `image.jpeg`.
2. Run the script:

   ```bash
   python ai_upscaling.py
   ```

3. The enlarged photo is saved as `image_4k_ai.jpeg`. A 320×180 picture took about 11 seconds on an Apple Silicon laptop; larger photos take longer.

To use other file names, change `moje_zdjecie` (input) and `nazwa_wynikowa` (output) at the bottom of `ai_upscaling.py`.

## Tech stack

- Python
- OpenCV 4 (`cv2`) with the `dnn_superres` module
- Pre-trained EDSR x4 model for TensorFlow, from [Saafke/EDSR_Tensorflow](https://github.com/Saafke/EDSR_Tensorflow/tree/master/models)

## Development

All the code is in `ai_upscaling.py`. GitHub Actions checks the syntax on every pull request (`python -m compileall`). There are no other tests.

## Project status

Proof of concept, stable, with low activity. Known limitations:

- It does not work with OpenCV 5.
- The file names and the 4× scale are fixed in the code.
- The script does not check whether the photo exists. Without it you get an OpenCV error.
- Messages are in Polish on a Polish system and in English on any other. `UPSCALING_LANG=pl` or `UPSCALING_LANG=en` overrides it.

## License

MIT, see [LICENSE](LICENSE). The EDSR model is a separate project with its own terms.
