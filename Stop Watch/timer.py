from PySide6.QtWidgets import (
                                QApplication,
                                QLabel,
                                QVBoxLayout,
                                QHBoxLayout,
                                QWidget,
                                QPushButton
                                )
from PySide6.QtGui import (QIcon)
from PySide6.QtCore import Qt, QTimer, QTime
import sys




class StopWatch(QWidget):
    def __init__(self):
        super().__init__()
        self.label = QLabel("00:00:00.00", self)
        self.timer = QTimer(self)
        self.time = QTime(0, 0, 0, 0)
        self.startButton = QPushButton("Start", self)
        self.stopButton = QPushButton("Stop", self)
        self.resetButton = QPushButton("Reset", self)
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("Stop Watch")
        self.setWindowIcon(QIcon("images/stopWatchIcon.png"))
        #self.clockLabel.setText("00:00:00")
        self.label.setAlignment(Qt.AlignCenter)
        self.setStyleSheet("""
                          QWidget{
                          background-color: #1c1c1c;
                           QLabel, QPushButton{
                           font-family: Times New Roman;
                           color: #781901;
                           background-color: #161515;
                           }
                            QLabel{
                           font-size: 100px;
                           }
                           QPushButton{
                           font-size: 50px;
                           padding: 20px;
                           }
                           """)
        self.startButton.clicked.connect(self.start)
        self.stopButton.clicked.connect(self.stop)
        self.resetButton.clicked.connect(self.reset)

        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.label)
        self.setLayout(self.vbox)

        self.hbox = QHBoxLayout()
        self.hbox.addWidget(self.startButton)
        self.hbox.addWidget(self.stopButton)
        self.hbox.addWidget(self.resetButton)
        self.vbox.addLayout(self.hbox)
        self.timer.timeout.connect(self.updateDisplay)
        

    def updateDisplay(self):
        self.time = self.time.addMSecs(10)
        self.label.setText(self.formatTime(self.time))

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.label.setText(self.formatTime(self.time))
    def formatTime(self, time):
        hours = self.time.hour()
        minutes = self.time.minute()
        seconds = self.time.second()
        milliseconds = self.time.msec()
        return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"
        


def main():
    app = QApplication(sys.argv)
    stopwatch = StopWatch()
    stopwatch.setGeometry(250, 100, 1000, 600)
    stopwatch.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
