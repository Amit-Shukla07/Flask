import cv2
from flask import Flask, Response, render_template

app = Flask(__name__)

# Initialize the camera (0 is usually the built-in webcam)
camera = cv2.VideoCapture(0)


def generate_frames():
    """Generator function that yields JPEG frames continuously."""
    while True:
        # Read the camera frame
        success, frame = camera.read()
        if not success:
            break
        else:
            # Encode frame to JPEG format
            ret, buffer = cv2.imencode('.jpg', frame)
            frame_bytes = buffer.tobytes()

            # Yield frame in multipart HTTP response format
            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n'
            )


@app.route('/')
def index():
    """Render the main page containing the video feed."""
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    """Video streaming route that points directly to the generator."""
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


if __name__ == '__main__':
    app.run(debug=True)