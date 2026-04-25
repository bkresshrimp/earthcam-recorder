import os
import shutil
import subprocess
import sys
from datetime import datetime

class VideoRecorder:
    def __init__(self, video_url, output_folder):
        self.video_url = video_url
        self.output_folder = output_folder
        self.process = None

    def _build_command(self, command_name):
        executable = shutil.which(command_name)
        if executable:
            return [executable]

        if command_name == "streamlink":
            return [sys.executable, "-m", "streamlink"]

        raise FileNotFoundError(
            f"Không tìm thấy '{command_name}' trong PATH. Hãy cài đặt {command_name} rồi thử lại."
        )

    def get_stream_url(self):
        """Dùng streamlink lấy direct stream URL từ EarthCam"""
        print(f"[*] Đang lấy stream URL...")
        streamlink_cmd = self._build_command("streamlink")
        result = subprocess.run(
            [*streamlink_cmd, "--stream-url", self.video_url, "best"],
            capture_output=True, text=True
        )
        url = result.stdout.strip()
        if not url:
            raise Exception(f"Không lấy được stream URL:\n{result.stderr}")
        print(f"[✓] Stream URL: {url}")
        return url

    def start_recording(self, duration_minutes=15):
        os.makedirs(self.output_folder, exist_ok=True)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = os.path.join(self.output_folder, f"earthcam_{timestamp}.mp4")

        stream_url = self.get_stream_url()
        ffmpeg_cmd = self._build_command("ffmpeg")

        cmd = [
            *ffmpeg_cmd,
            "-i", stream_url,
            "-t", str(duration_minutes * 60),
            "-c", "copy",
            "-y",
            output_file
        ]

        print(f"[+] Bắt đầu ghi ({duration_minutes} phút): {output_file}")
        self.process = subprocess.Popen(cmd)
        self.process.wait()

        if self.process.returncode == 0:
            print(f"[✓] Đã lưu: {output_file}")
        else:
            raise Exception(f"ffmpeg lỗi, return code: {self.process.returncode}")

    def stop_recording(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()
            print("[!] Recording stopped.")