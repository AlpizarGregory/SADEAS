# Video configuration
OUTPUT_FOLDER = "/home/alpizargregory/sadeas_videos"
SEGMENT_DURATION = 120  # seconds
VIDEO_DEVICE = "/dev/video0"
VIDEO_WIDTH = 1920
VIDEO_HEIGHT = 1080
TARGET_FPS = 30
RETRY_DELAY = 5 # seconds

# Hardware configuration
PIN_RED_LED = 22
PIN_GREEN_LED = 27
PIN_BUTTON = 17

SHUTDOWN_COMMAND = [
    "sudo",
    "shutdown",
    "-h",
    "now"
]
