<div align="center">

# EDSR Upscaling

**Powiększa zdjęcie czterokrotnie siecią neuronową, która odtwarza szczegóły, zamiast tylko rozciągać piksele.**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![CI](https://github.com/pi0trdotsys/EDSR-Upscaling/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/EDSR-Upscaling/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/EDSR-Upscaling)](LICENSE)

[Zgłoś problem](https://github.com/pi0trdotsys/EDSR-Upscaling/issues)

</div>

Zwykłe powiększanie sprawia, że małe zdjęcie jest większe, ale też rozmyte. Ten skrypt przepuszcza je przez EDSR, sieć neuronową wytrenowaną do zwiększania rozdzielczości, i zapisuje obraz cztery razy szerszy i cztery razy wyższy. Zdjęcie 960×540 zmienia się w 3840×2160, czyli 4K. To proof of concept: jeden krótki skrypt bez żadnych opcji.

## Zrzuty ekranu

| Przed: zwykłe powiększenie (dwusześcienne) | Po: ten sam fragment z EDSR |
|:---:|:---:|
| <img src="docs/screenshots/before.png" width="400" alt="Fragment obrazu 320×180 powiększony czterokrotnie zwykłą interpolacją: krawędzie drzew i gór są rozmyte"> | <img src="docs/screenshots/after.png" width="400" alt="Ten sam fragment powiększony czterokrotnie przez skrypt: krawędzie drzew i gór są ostrzejsze"> |

<img src="docs/screenshots/terminal.png" width="600" alt="Komunikaty skryptu w terminalu: wczytanie zdjęcia i modelu, przetwarzanie, zapisany plik i nowa rozdzielczość 1280x720">

## Funkcje

- **Powiększenie 4×:** cztery razy większa szerokość i cztery razy większa wysokość, czyli 16 razy więcej pikseli.
- **Gotowy model:** skrypt używa wytrenowanej sieci EDSR x4, więc niczego nie trzeba uczyć.
- **Działa na Twoim komputerze:** zdjęcie przetwarza lokalnie OpenCV i nie jest nigdzie wysyłane.
- **Mówi, co robi:** wypisuje każdy krok i nową rozdzielczość. Gdy brakuje pliku modelu, podaje, skąd go pobrać.

## Jak zacząć

### Instalacja

Skrypt potrzebuje OpenCV 4 z modułem `dnn_superres`. Jest on w pakiecie `opencv-contrib-python`; zwykły `opencv-python` go nie ma. OpenCV 5 nie potrafi wczytać tego modelu, dlatego zostaw w poleceniu `<5`.

```bash
git clone https://github.com/pi0trdotsys/EDSR-Upscaling.git
cd EDSR-Upscaling
pip install "opencv-contrib-python<5"
```

Potem pobierz model `EDSR_x4.pb` (ok. 38 MB) z [repozytorium modelu](https://github.com/Saafke/EDSR_Tensorflow/tree/master/models) i zapisz go jako `EDSR_Tensorflow/models/EDSR_x4.pb`:

```bash
mkdir -p EDSR_Tensorflow/models
curl -L -o EDSR_Tensorflow/models/EDSR_x4.pb https://github.com/Saafke/EDSR_Tensorflow/raw/master/models/EDSR_x4.pb
```

### Powiększanie zdjęcia

1. Połóż zdjęcie obok skryptu i nazwij je `image.jpeg`.
2. Uruchom skrypt:

   ```bash
   python ai_upscaling.py
   ```

3. Powiększone zdjęcie zapisze się jako `image_4k_ai.jpeg`. Obraz 320×180 zajął ok. 11 sekund na laptopie z procesorem Apple Silicon; większe zdjęcia trwają dłużej.

Inne nazwy plików ustawisz na końcu `ai_upscaling.py`: `moje_zdjecie` to plik wejściowy, a `nazwa_wynikowa` to wynik.

## Technologie

- Python
- OpenCV 4 (`cv2`) z modułem `dnn_superres`
- Wytrenowany model EDSR x4 dla TensorFlow z repozytorium [Saafke/EDSR_Tensorflow](https://github.com/Saafke/EDSR_Tensorflow/tree/master/models)

## Dla deweloperów

Cały kod jest w pliku `ai_upscaling.py`. GitHub Actions sprawdza składnię w każdym pull requeście (`python -m compileall`). Innych testów nie ma.

## Status projektu

Proof of concept, stabilny, zmiany są rzadkie. Znane ograniczenia:

- Nie działa z OpenCV 5.
- Nazwy plików i skala 4× są wpisane w kod.
- Skrypt nie sprawdza, czy zdjęcie istnieje. Bez niego kończy się błędem OpenCV.
- Komunikaty są po polsku w polskim systemie, a w każdym innym po angielsku. Język wymusisz przez `UPSCALING_LANG=pl` albo `UPSCALING_LANG=en`.

## Licencja

MIT, zobacz [LICENSE](LICENSE). Model EDSR to osobny projekt z własnymi warunkami.
