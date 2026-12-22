import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QIcon
import subprocess

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()

        self.time = QTime(0,0,0,0) #(Hours, Mins, Sec, MiliSec)
        self.time_label = QLabel("00:00:00:00:",self)
        self.start_button = QPushButton("START",self)
        self.stop_button = QPushButton("STOP",self)
        self.reset_button = QPushButton("RESET",self)
        self.transition1_button = QPushButton("Click to go to Alarm mode",self)
        self.transition2_button = QPushButton("Click to go to Timer mode",self)
        self.timer = QTimer(self)

        self.settingwindow()

    def settingwindow(self):
        self.show()
        self.setWindowTitle("YOKOSO WATASHI Stopwatch")
        self.setGeometry(1400,200,400,300)
        self.setFixedSize(400,300)
        self.setWindowIcon(QIcon("Python/GUI/smug face.png"))

        #VERTICAL ALIGNMENT
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.time_label.setAlignment(Qt.AlignCenter)

        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)
        vbox.addLayout(hbox)
        self.setLayout(vbox)

        self.transition1_button.setGeometry(0,0,250,30)
        self.transition2_button.setGeometry(0,30,250,30)

        self.setStyleSheet("""
                        Stopwatch{
                            background-color : #42f5a7;
                        }
                        QPushButton{
                            font-size : 20px;
                            background-color : #4287f5;
                        }
                        QPushButton:hover{
                            background-color : #a3c4fa;
                        }
                        QLabel{
                            font-size : 50px;
                        }
                        """)
        self.transition1_button.setStyleSheet("font-size : 15px;"
                                      "font-family : Arial;"
                                      )
        self.transition2_button.setStyleSheet("font-size : 15px;"
                                      "font-family : Arial;"
                                      )

        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)   
        self.reset_button.clicked.connect(self.reset)
        self.transition1_button.clicked.connect(self.transition1)
        self.transition2_button.clicked.connect(self.transition2)

        self.timer.timeout.connect(self.update_display)

    def start(self):
        self.timer.start(10) # 10 milliseconds

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0,0,0,0)
        self.time_label.setText(self.format_time(self.time))

    def format_time(self, time):
        hours = time.hour()
        minutes = time.minute()
        seconds = time.second()
        milliseconds = time.msec()

        return(f"{hours:02}:{minutes:02}:{seconds:02}:{milliseconds:02}")

    def update_display(self):
        self.time= self.time.addMSecs(10)
        self.time_label.setText(self.format_time(self.time))

    def transition1(self):
        subprocess.Popen([sys.executable, "C:\\Users\\aiyub\\Downloads\\Python\\PROJECTS\\Python\\GUI\\Digital clock\\Digital_clock.py"])
        self.hide()
    def transition2(self):
        subprocess.Popen([sys.executable, "C:\\Users\\aiyub\\Downloads\\Python\\PROJECTS\\Python\\GUI\\Digital clock\\Timer.py"])
        self.hide()
if __name__ == '__main__':
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())