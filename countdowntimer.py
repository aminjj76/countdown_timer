import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QSpinBox, QMessageBox
from PyQt5.QtCore import QTimer
from PyQt5 import uic


class countdowntimer(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("countdowntimer.ui", self)

        # define our widgets
        self.start_button = self.findChild(QPushButton, "pushButton_start")
        self.reset_button = self.findChild(QPushButton, "pushButton_reset")
        self.pause_button = self.findChild(QPushButton, "pushButton_pause")
        self.timer_label = self.findChild(QLabel, "label")
        self.spin_hour = self.findChild(QSpinBox, "spinBox_hour")
        self.spin_minute = self.findChild(QSpinBox, "spinBox_minute")
        self.spin_second = self.findChild(QSpinBox, "spinBox_second")

        # connect to functions
        self.start_button.clicked.connect(self.start)
        self.reset_button.clicked.connect(self.reset)
        self.pause_button.clicked.connect(self.pause)
        self.spin_hour.valueChanged.connect(self.update)
        self.spin_minute.valueChanged.connect(self.update)
        self.spin_second.valueChanged.connect(self.update)

        # Timer setup
        self.counter = QTimer()
        self.counter.timeout.connect(self.update_timer)

        self.remaining_seconds = 0
        self.timer_running = False

        self.setStyleSheet(open("style_alarm.qss").read())


        self.update()
        self.show()

    def start(self):
        if self.timer_running:
            return

        self.remaining_seconds = (
            self.spin_hour.value() * 3600 +
            self.spin_minute.value() * 60 +
            self.spin_second.value()
        )

        if self.remaining_seconds == 0:
            QMessageBox.warning(self, "Warning", "Please set a valid time.")
            return

        self.counter.start(1000)
        self.timer_running = True

        self.spin_hour.setEnabled(False)
        self.spin_minute.setEnabled(False)
        self.spin_second.setEnabled(False)

    def reset(self):
        self.counter.stop()
        self.timer_running = False
        self.remaining_seconds = 0

        self.spin_hour.setEnabled(True)
        self.spin_minute.setEnabled(True)
        self.spin_second.setEnabled(True)

        self.spin_hour.setValue(0)
        self.spin_minute.setValue(0)
        self.spin_second.setValue(0)

        self.update()

    def pause(self):
        if self.timer_running:
            self.counter.stop()
            self.timer_running = False
        else:
            if self.remaining_seconds > 0:
                self.counter.start(1000)
                self.timer_running = True

    def update(self):
        value_hour = self.spin_hour.value()
        value_minute = self.spin_minute.value()
        value_second = self.spin_second.value()
        self.timer_label.setText(f'{value_hour:02}:{value_minute:02}:{value_second:02}')

    def update_timer(self):
        if self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            h = self.remaining_seconds // 3600
            m = (self.remaining_seconds % 3600) // 60
            s = self.remaining_seconds % 60
            self.timer_label.setText(f"{h:02}:{m:02}:{s:02}")
        else:
            self.counter.stop()
            self.timer_running = False
            QMessageBox.information(self, "Countdown", "Time is up!")
            self.reset()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = countdowntimer()
    sys.exit(app.exec_())
