"""Image de miniature YouTube = une CAPTURE du clip (pas de création graphique).

Usage : python3 tools/thumb_frame.py clips/AAAA-MM-JJ/enboucle_NNN.mp4 clips/AAAA-MM-JJ/enboucle_NNN.jpg

Cherche, pendant l'accroche (0,2 à 2,8 s : gros texte vert + titre visibles), l'image la plus nette
où le visage d'Anyme est le plus grand, et l'enregistre en JPEG 1080x1920 (qualité 95, < 2 Mo).
"""
import os, subprocess, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def main(src, out, t0=0.2, t1=2.8, fps=10):
    W, H = 1080, 1920
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0}", "-t", f"{t1 - t0}", "-i", src,
                          "-vf", f"fps={fps},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True, check=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    det = cv2.FaceDetectorYN.create(os.path.join(HERE, "yunet.onnx"), "", (W // 4, H // 4), 0.6)
    best, score = None, -1.0
    for f in frames:
        small = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        _, faces = det.detect(small)
        face = 0.0 if faces is None or not len(faces) else float(max(r[2] * r[3] for r in faces)) / (small.shape[0] * small.shape[1])
        sharp = cv2.Laplacian(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY), cv2.CV_64F).var()
        s = sharp * (0.15 + min(face, 0.12) / 0.12)  # nette ET visage bien visible
        if s > score:
            best, score = f, s
    if best is None:
        sys.exit("aucune image lue")
    cv2.imwrite(out, best, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(out, os.path.getsize(out) // 1024, "Ko")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
