import json
from recorder import VideoRecorder
from scheduler import VideoScheduler

def load_config():
    with open('config/settings.json') as f:
        return json.load(f)

def main():
    config = load_config()

    video_url = config['earthcam_url']
    recording_duration = config['recording_duration']  # phút
    output_folder = config['output_folder']

    recorder = VideoRecorder(video_url, output_folder)
    scheduler = VideoScheduler(recorder)

    print("=== EarthCam Recorder ===")
    print(f"URL: {video_url}")
    print(f"Segment: {recording_duration} phút")
    print("Press Ctrl+C to stop\n")

    while True:
        try:
            recorder.start_recording(recording_duration)
        except KeyboardInterrupt:
            print("\n[!] Dừng recording.")
            recorder.stop_recording()
            break
        except Exception as e:
            print(f"[!] Lỗi: {e}")
            import time
            time.sleep(10)
            print("[*] Thử lại...")

if __name__ == "__main__":
    main()