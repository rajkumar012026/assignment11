'''
The program is written to write/save a video from webcamera
'''
import cv2

video_path = 'video/water1.mp4'

output_filename = 'video/output1.avi'
frame_width = 640
frame_height = 480
fps = 20

cv2.VideoWriter_fourcc(*'avc1')
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter(output_filename, fourcc, fps, (frame_width, frame_height))

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print(f"Recording video to '{output_filename}'... Press 'q' to stop recording.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame from webcam. Exiting...")
        break

        # Resize frame to match desktop dimensions
    frame_resized = cv2.resize(frame, (frame_width, frame_height))

    out.write(frame_resized)

        # Display the frame
    cv2.imshow('Recording Webcam Feed', frame_resized)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# Release the video capture object
cap.release()
out.release()
# Destroy all the windows
cv2.destroyAllWindows()
print(f"Video recording finished. Saved to '{output_filename}'")