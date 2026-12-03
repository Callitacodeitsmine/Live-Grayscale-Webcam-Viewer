from typing import Union
import cv2


def run_grayscale_viewer(video_source: Union[int, str] = 0, window_name: str = "Grayscale Feed") -> None:
    """Capture video from a camera index or file path and display it in grayscale."""
    cap = cv2.VideoCapture(video_source)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open video source '{video_source}'. "
            "Set 'VIDEO_SOURCE' to a valid webcam index (e.g., 0, 1) or video file path (e.g., 'sample.mp4')."
        )

    print(f"Streaming from '{video_source}'. Press 'e' in the video window to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("End of stream or unable to read frame. Exiting.")
                break

            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            cv2.imshow(window_name, gray_frame)

            if (cv2.waitKey(1) & 0xFF) == ord("e"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    # Use 0 for default webcam, or replace with a video file path (e.g., "your_video.mp4").
    VIDEO_SOURCE = 0
    run_grayscale_viewer(video_source=VIDEO_SOURCE, window_name="Grayscale Feed")
