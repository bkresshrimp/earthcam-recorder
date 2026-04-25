import schedule
import time
import threading

class VideoScheduler:
    def __init__(self, recorder):
        self.recorder = recorder
        self.scheduled_recordings = []
        self.running = False
        self._thread = None

    def schedule_recording(self, start_time, duration):
        """
        start_time: "HH:MM" - giờ bắt đầu
        duration: số phút ghi
        """
        job = schedule.every().day.at(start_time).do(
            self.recorder.start_recording, duration
        )
        self.scheduled_recordings.append(job)
        print(f"[✓] Đã lên lịch: {start_time} - {duration} phút")

    def cancel_recording(self, recording_id):
        if recording_id < len(self.scheduled_recordings):
            schedule.cancel_job(self.scheduled_recordings[recording_id])
            self.scheduled_recordings.pop(recording_id)
            print(f"[!] Đã hủy lịch ID: {recording_id}")

    def start(self):
        """Chạy scheduler trong background thread"""
        self.running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def _run(self):
        while self.running:
            schedule.run_pending()
            time.sleep(1)

    def stop(self):
        self.running = False