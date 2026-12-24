import cv2
from cv2 import dnn_superres
import locale
import os


def system_language():
    """Polish on a Polish system, English on any other. UPSCALING_LANG=pl or en overrides it."""
    for name in ("UPSCALING_LANG", "LC_ALL", "LC_MESSAGES", "LANG"):
        if os.environ.get(name):
            return "pl" if os.environ[name].lower().startswith("pl") else "en"
    return "pl" if (locale.getlocale()[0] or "").lower().startswith(("pl", "polish")) else "en"


POLISH = system_language() == "pl"


def tr(pl, en):
    return pl if POLISH else en


def upscale_image_ai(input_path, output_path, model_path="EDSR_Tensorflow/models/EDSR_x4.pb"):
    if not os.path.exists(model_path):
        print(tr(f"BŁĄD: Nie znaleziono pliku modelu '{model_path}'.", f"ERROR: Model file '{model_path}' not found."))
        print(tr("Pobierz go z:", "Download it from:") + " https://github.com/Saafke/EDSR_Tensorflow/tree/master/models")
        return

    print(tr(f"Wczytywanie zdjęcia: {input_path}...", f"Loading the picture: {input_path}..."))
    image = cv2.imread(input_path)
    
    sr = dnn_superres.DnnSuperResImpl_create()
    
    print(tr("Wczytywanie modelu AI (to może chwilę potrwać)...", "Loading the AI model (this can take a moment)..."))
    sr.readModel(model_path)
    
    sr.setModel("edsr", 4)
    
    print(tr("Przetwarzanie obrazu (Upscaling)...", "Processing the picture (upscaling)..."))
    result = sr.upsample(image)
    
    cv2.imwrite(output_path, result)
    print(tr(f"Gotowe! Zdjęcie zapisane jako: {output_path}", f"Done! Picture saved as: {output_path}"))
    print(tr("Nowa rozdzielczość", "New resolution") + f": {result.shape[1]}x{result.shape[0]}")


if __name__ == "__main__":
    upscale_image_ai("image.jpeg", "image_4k_ai.jpeg")
