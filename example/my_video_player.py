import sys
import vlc
from PyQt5 import QtWidgets, QtCore


class VideoPlayer(QtWidgets.QMainWindow):
    def __init__(self, video_path):
        super().__init__()
        self.video_path = video_path
        self.setWindowTitle("VLC Video Player")
        self.setGeometry(200, 200, 900, 600)

        # VLC instance
        self.instance = vlc.Instance("--no-xlib", "--vout=opengl")
        self.mediaplayer = self.instance.media_player_new()

        # Create a video frame
        self.videoframe = QtWidgets.QFrame(self)
        self.setCentralWidget(self.videoframe)

        # Controls
        self.playbutton = QtWidgets.QPushButton("Pause")  # will toggle state
        self.playbutton.clicked.connect(self.play_pause)

        self.position_slider = QtWidgets.QSlider(QtCore.Qt.Horizontal, self)
        self.position_slider.setToolTip("Position")
        self.position_slider.sliderMoved.connect(self.set_position)

        control_layout = QtWidgets.QHBoxLayout()
        control_layout.addWidget(self.playbutton)
        control_layout.addWidget(self.position_slider)

        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.videoframe)
        layout.addLayout(control_layout)

        central_widget = QtWidgets.QWidget(self)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # Timer for updating position
        self.timer = QtCore.QTimer(self)
        self.timer.setInterval(500)
        self.timer.timeout.connect(self.update_ui)

        # Flag to ensure media is loaded before playing
        self.media_loaded = False

    def _prepare_media(self):
        """Internal: Load and bind media to the player window."""
        if self.media_loaded:
            return
        media = self.instance.media_new(self.video_path)
        self.mediaplayer.set_media(media)
        if sys.platform == "darwin":
            self.mediaplayer.set_nsobject(int(self.videoframe.winId()))
        elif sys.platform == "win32":
            self.mediaplayer.set_hwnd(int(self.videoframe.winId()))
        else:
            self.mediaplayer.set_xwindow(int(self.videoframe.winId()))
        self.media_loaded = True

    def play(self):
        """Public method: start playing the video automatically."""
        self._prepare_media()
        self.mediaplayer.play()
        self.timer.start()
        self.playbutton.setText("Pause")

    def play_pause(self):
        if self.mediaplayer.is_playing():
            self.mediaplayer.pause()
            self.playbutton.setText("Play")
        else:
            self.play()
            self.playbutton.setText("Pause")

    def set_position(self, position):
        self.mediaplayer.set_position(position / 1000.0)

    def update_ui(self):
        if self.mediaplayer.is_playing():
            pos = self.mediaplayer.get_position() * 1000
            self.position_slider.setValue(int(pos))
        else:
            self.timer.stop()


# ✅ If you want to test it directly:
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    player = VideoPlayer(
        "/Users/lasya/Documents/GitHub/Carter_Skyers_Video_Pyramid/example/video/carter-skyers-easiest-goodbye-official-music-video.mp4"
    )
    player.show()
    player.play()  # auto-play when opened
    sys.exit(app.exec_())
