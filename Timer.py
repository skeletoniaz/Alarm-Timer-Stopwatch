import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QTextEdit, QPushButton, QHBoxLayout
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QIcon
import subprocess
import pygame
import time

class Digital_timer(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel("TIMER \n ",self)
        self.time_label.setObjectName("time_label")
        self.timer_label = QLabel("Timer set for: ",self)
        #replace name of files
        self.sound_file="C:\\Users\\<USER>\\Downloads\\Python\\PROJECTS\\<AUDIO FILE>.mp3"
        
        self.timer_set = QTextEdit(self)

        self.submit_button = QPushButton("Click to Confirm",self)
        self.transition1_button = QPushButton("Click to go to Stopwatch mode",self)
        self.transition2_button = QPushButton("Click to go to Alarm mode",self)

        self.countdown_timer = QTimer(self)
        self.countdown_timer.timeout.connect(self.timer_part2)
        self.remaining_seconds = 0

        self.initUI()

    def initUI(self):
        self.setGeometry(1400,200,500,100)
        self.setWindowTitle("YOKOSO WATASHI Timer")
        self.setWindowIcon(QIcon("Python/GUI/smug face.png"))
        self.CSS()

    def CSS(self):
        self.time_label.setStyleSheet("font-size : 20px;"
                                      "font-family : Arial;"
                                      )
        self.setStyleSheet("""  Digital_timer{
                                    background-color : #42f5a7;
                                }
                                QPushButton{
                                    font-size : 11px;
                                    background-color : #4287f5;
                                }
                                QPushButton:hover{
                                    background-color : #a3c4fa;
                                }
                                QTextEdit{
                                background-color : #42f5a7;
                                }""")

        self.timer_label.setGeometry(0,0,300,10)
        self.time_label.setGeometry(0,0,500,80)
        self.timer_label.setStyleSheet("font-size : 15px;")

        self.submit_button.setGeometry(0,0,100,50)
        self.transition1_button.setGeometry(0,0,150,30)
        self.transition2_button.setGeometry(0,30,150,30)

        self.timer_set.setPlaceholderText("Type the amount of time you want to set your timer for in seconds NO DECIMALS: ")
        self.timer_set.setGeometry(0,0,500,50)
        self.timer_set.setStyleSheet("font-size : 15px")

        self.timer_label.setFixedSize(500,20)
        self.timer_label.setGeometry((self.width() - self.timer_label.width())//2, 70,300,20)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)

        hbox = QHBoxLayout()
        hbox.addWidget(self.timer_set)
        hbox.addWidget(self.submit_button)
        vbox.addWidget(self.timer_label)
        vbox.addLayout(hbox)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.transition1_button.clicked.connect(self.transition1)
        self.transition2_button.clicked.connect(self.transition2)
        self.submit_button.clicked.connect(self.timer)


    def timer(self):
        try:
            timer_set_text = self.timer_set.toPlainText()
        except ValueError:
            self.timer_label.setText("Please enter a valid number")
            return
        self.timer_label.setText(f"Timer has been set for: {timer_set_text} seconds")
        self.remaining_seconds = int(timer_set_text)
        self.countdown_timer.start(1000)

    def timer_part2(self):
        self.remaining_seconds -=1
        if self.remaining_seconds >0:
            self.timer_part3()
        else:
            self.countdown_timer.stop()
            self.time_label.setText("TIMES UP! \n ")
            pygame.mixer.init()
            pygame.mixer.music.load(self.sound_file)
            pygame.mixer.music.play()
            pygame.mixer.music.set_volume(0.3)
            while pygame.mixer.music.get_busy():
                time.sleep(1)

    def timer_part3(self):
        x = self.remaining_seconds
        seconds = x % 60
        minutes = int(x / 60) % 60
        hours = int(x / 3600) % 24
        days = int(x / (3600*24))
        self.time_label.setText(f" \n {days}:{hours:02}:{minutes:02}:{seconds:02}")
        
    def transition1(self):
    #replace name of files
        subprocess.Popen([sys.executable, "C:\\Users\\<USER>\\Downloads\\Python\\PROJECTS\\Python\\GUI\\Digital clock\\Stopwatch.py"])
        self.hide()
    def transition2(self):
    #replace name of files
        subprocess.Popen([sys.executable, "C:\\Users\\<USER>\\Downloads\\Python\\PROJECTS\\Python\\GUI\\Digital clock\\Digital_clock.py"])
        self.hide()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    timer = Digital_timer()
    timer.show()
    sys.exit(app.exec_())
