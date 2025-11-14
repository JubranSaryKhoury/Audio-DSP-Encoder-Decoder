import sys
import numpy as np
from PyQt5 import QtCore, QtWidgets
import pyaudio as pa
import scipy.io.wavfile as wavfile
import scipy.signal as signal
import matplotlib.pyplot as plt

char_frequencies = {
    'a': (100, 1100, 2500),
    'b': (100, 1100, 3000),
    'c': (100, 1100, 3500),
    'd': (100, 1300, 2500),
    'e': (100, 1300, 3000),
    'f': (100, 1300, 3500),
    'g': (100, 1500, 2500),
    'h': (100, 1500, 3000),
    'i': (100, 1500, 3500),
    'j': (300, 1100, 2500),
    'k': (300, 1100, 3000),
    'l': (300, 1100, 3500),
    'm': (300, 1300, 2500),
    'n': (300, 1300, 3000),
    'o': (300, 1300, 3500),
    'p': (300, 1500, 2500),
    'q': (300, 1500, 3000),
    'r': (300, 1500, 3500),
    's': (500, 1100, 2500),
    't': (500, 1100, 3000),
    'u': (500, 1100, 3500),
    'v': (500, 1300, 2500),
    'w': (500, 1300, 3000),
    'x': (500, 1300, 3500),
    'y': (500, 1500, 2500),
    'z': (500, 1500, 3000),
    ' ': (500, 1500, 3500)
}

def generate_character_signal(character):
    if character in char_frequencies:
        low_freq, mid_freq, high_freq = char_frequencies[character]
        duration = 0.04
        sampling_rate = 8000
        t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
        signal = np.sin(2 * np.pi * low_freq * t) + np.sin(2 * np.pi * mid_freq * t) + np.sin(2 * np.pi * high_freq * t)
        return signal
    else:
        print(f"Character '{character}' is not supported.")
        return None

class Ui_MainWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.timer = None
        self.save_button = None
        self.generated_signals = None
        self.generated_signals2 = None
        self.play_button = None
        self.generate_button = None
        self.load_button = None
        self.frame_2 = None
        self.horizontalLayout = None
        self.error = None
        self.entry = None
        self.label = None
        self.verticalLayout_2 = None
        self.frame = None
        self.verticalLayout = None
        self.centralwidget = None
        self.timer = QtCore.QTimer(self)

    def setupUi(self, MainWindow):
        MainWindow.resize(600, 400)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setAutoFillBackground(True)
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frame)
        self.label = QtWidgets.QLabel(self.frame)
        self.label.setStyleSheet("font: 63 12pt \"Bahnschrift SemiBold\";")
        self.verticalLayout_2.addWidget(self.label, 0, QtCore.Qt.AlignHCenter)
        self.entry = QtWidgets.QLineEdit(self.frame)
        self.entry.setStyleSheet("font: 63 10pt \"Aerial\";\nheight: 35px;\nwidth: 300px;")
        self.verticalLayout_2.addWidget(self.entry)
        self.error = QtWidgets.QLabel(self.frame)
        self.error.setText("")
        self.verticalLayout_2.addWidget(self.error, 0, QtCore.Qt.AlignHCenter)
        self.verticalLayout.addWidget(self.frame, 0, QtCore.Qt.AlignHCenter)
        self.frame_2 = QtWidgets.QFrame(self.centralwidget)
        self.frame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.frame_2)
        self.horizontalLayout.setSpacing(25)
        self.generate_button = QtWidgets.QPushButton(self.frame_2)
        self.generate_button.setStyleSheet("QPushButton{\n"
"    border-radius: 5px;\n"
"    background: rgb(0, 85, 255);\n"
"    color: white;\n"
"    width: 8em;\n"
"    height: 2em;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"    background: rgba(0, 85, 255, 220);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"    background: rgb(0, 85, 255);\n"
"}")
        self.horizontalLayout.addWidget(self.generate_button, 0, QtCore.Qt.AlignHCenter)
        self.play_button = QtWidgets.QPushButton(self.frame_2)
        self.play_button.setStyleSheet("QPushButton{\n"
"    border-radius: 5px;\n"
"    background: rgb(0, 85, 255);\n"
"    color: white;\n"
"    width: 5em;\n"
"    height: 2em;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"    background: rgba(0, 85, 255, 220);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"    background: rgb(0, 85, 255);\n"
"}")
        self.horizontalLayout.addWidget(self.play_button, 0, QtCore.Qt.AlignHCenter)
        self.save_button = QtWidgets.QPushButton(self.frame_2)
        self.save_button.setStyleSheet("QPushButton{\n"
"    border-radius: 5px;\n"
"    background: rgb(0, 85, 255);\n"
"    color: white;\n"
"    width: 5em;\n"
"    height: 2em;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"    background: rgba(0, 85, 255, 220);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"    background: rgb(0, 85, 255);\n"
"}")
        self.horizontalLayout.addWidget(self.save_button, 0, QtCore.Qt.AlignHCenter)
        self.load_button = QtWidgets.QPushButton(self.frame_2)
        self.load_button.setStyleSheet("QPushButton{\n"
"    border-radius: 5px;\n"
"    background: rgb(0, 85, 255);\n"
"    color: white;\n"
"    width: 5em;\n"
"    height: 2em;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"    background: rgba(0, 85, 255, 220);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"    background: rgb(0, 85, 255);\n"
"}")
        self.horizontalLayout.addWidget(self.load_button, 0, QtCore.Qt.AlignHCenter)

        self.verticalLayout.addWidget(self.frame_2, 0, QtCore.Qt.AlignHCenter)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Signal Generator"))
        self.label.setText(_translate("MainWindow", "Enter English sentence:"))
        self.generate_button.setText(_translate("MainWindow", "Generate Signal"))
        self.play_button.setText(_translate("MainWindow", "Play"))
        self.save_button.setText(_translate("MainWindow", "Save"))
        self.load_button.setText(_translate("MainWindow", "Load"))

        self.generate_button.clicked.connect(self.generate_signal)
        self.play_button.clicked.connect(self.play_signal)
        self.save_button.clicked.connect(self.save_signal)
        self.load_button.clicked.connect(self.decode_file)
        # self.load_button.clicked.connect(self.decode_fft)

        self.generated_signals = []

    def generate_signal(self):
        input_text = self.entry.text()
        self.generated_signals = []
        self.timer.blockSignals(True)
        for char in input_text:
            if char.lower() in char_frequencies:
                signal = generate_character_signal(char.lower())
                self.generated_signals.append(signal)
                self.error.setStyleSheet("font: 63 12pt \"Bahnschrift SemiBold\";\n"
                                         "color: Green;")
                self.error.setText("Generated Successfully!")
            else:
                self.error.setStyleSheet("font: 63 12pt \"Bahnschrift SemiBold\";\n"
                                         "color: rgb(170, 0, 0);")
                self.error.setText(f"Character '{char}' is not supported.")
                self.generated_signals = []
                break
        if self.generated_signals:
            self.play_button.setEnabled(True)
            self.save_button.setEnabled(True)

    def play_signal(self):
        if self.generated_signals:
            combined_signal = np.concatenate(self.generated_signals)
            p = pa.PyAudio()
            stream = p.open(format=pa.paInt16, channels=2, rate=8000, output=True)
            stream.write(combined_signal.tobytes())
            stream.stop_stream()
            stream.close()
            p.terminate()

    def save_signal(self):
        if self.generated_signals:
            combined_signal = np.concatenate(self.generated_signals)
            # print(combined_signal)
            # normalized_signal = (combined_signal / np.max(np.abs(all_chars)) * 32767).astype(np.int16)
            # print(normalized_signal)
            filename, _ = QtWidgets.QFileDialog.getSaveFileName(self, 'Save Signal', '', 'Wave Files (*.wav)')
            if filename:
                # wavfile.write(filename, 8000, normalized_signal)
                wavfile.write(filename, 8000, combined_signal)
                self.error.setStyleSheet("font: 63 12pt \"Bahnschrift SemiBold\";\n"
                                         "color: Green;")
                self.error.setText("Saved Successfully!")
                self.timer.blockSignals(False)
                self.timer.timeout.connect(self.change_message)
                self.timer.start(3000)

    def decode_fft(self, filename):

        sample_rate, signal = wavfile.read(filename)
        self.generated_signals = []   # make empty list to store each character signal
        duration = 0.04
        num_samples_per_char = int(sample_rate * duration)

        decoded_text = ''

        for i in range(0, len(signal), num_samples_per_char):  #It divides the signal into each character signal
            Char_Signal = signal[i:i + num_samples_per_char]
            self.generated_signals.append(Char_Signal)

            spectrum = np.fft.fft(Char_Signal)        #computes the FFT for each character signal

            all_frequencies = np.fft.fftfreq(len(spectrum), 1 / sample_rate)  # Get the frequencies and magnitudes of the spectrum
            magnitudes = np.abs(spectrum[:len(spectrum)//2])

            top_3_indices = np.argsort(np.abs(spectrum[:len(spectrum)//2]))[::-1][:3] # and identifies the top 3 frequencies, then
            top_3_frequencies = all_frequencies[top_3_indices]
            top_3_frequencies.sort()
            decoded_char = None
            for char, frequencies in char_frequencies.items():      #matches them to predefined character frequencies
                if all(np.isclose(frequencies,top_3_frequencies, atol=50)):
                    decoded_char = char
                    break

            if decoded_char:
                decoded_text += decoded_char

        if decoded_text:
            return decoded_text

    @staticmethod
    def butter_bandpass_filter(data, lowcut, highcut, fs):
        nyquist = 0.5 * fs
        low = lowcut / nyquist      # Bandpass filter need a range of frequencies to pass
        high = highcut / nyquist    # So, to make it narrow bandpass filter, then
                                    # We can define its range to be arround the wanted frequency
                                    # In our project, we defined the range to be F +- 10
                                    # For example if the freq is 100, then the narrow bandpass filter bands will be
                                    # [90 - 110] in this case it will pass only the 100 (will not pass 300,500,...)

        b, a = signal.butter(2, [low, high], btype='band')  # 2nd order Bandpass filter
        y = signal.lfilter(b, a, data)
        return y

    def decode_bandpass(self, filename):
        fs, signal = wavfile.read(filename)  # Read the signal and fs from the .wav file
        duration = 0.04  # 40ms = 0.04 second
        num_samples_per_char = int(fs * duration)
        decoded_text = ''  # To have the final string and initailly empty

        for i in range(0, len(signal), num_samples_per_char):
            Char_Signal = signal[i:i + num_samples_per_char]
            max_magnitude = 0    # The idea is to push the signal into all possible combination of the filters
                                 # with all possible frequencies, but note that we can't combine two or more
                                 # filters with a same category, the bandpass filters in this project is devided into three
                                 # categories (bandpass filter passes a low freq like 100, 300, 500
                                 #             bandpass filter passes a mid freq like 1100, 1300, 1500
                                 #             bandpass filter passes a high freq like 2500, 3000, 3500)
                                 # So when pushing the signal into three filter in cascade, then
                                 # If the filter passes this freq then the magnitude is > 0 , then
                                 # the amplitude of the three filters is sumed and using a loop
                                 # to iterates all combination to know which combination of filters has the
                                 # higher magnitude ( the higher magnitude accured when all filters give a magnitude > 0
                                 # meaning that the character signal has these frequencies )
                                 # Finally using the "char_frequencies" list we can know the corresponding right character
                                 # that its signal has these frequencies


            detected_char = None #  To store the detected character ( who has the higer magnitude) and added it to the string

            for char, (low_freq, mid_freq, high_freq) in char_frequencies.items():
                filtered_low = self.butter_bandpass_filter(Char_Signal, low_freq - 10, low_freq + 10, fs)
                filtered_mid = self.butter_bandpass_filter(Char_Signal, mid_freq - 10, mid_freq + 10, fs)
                filtered_high = self.butter_bandpass_filter(Char_Signal, high_freq - 10, high_freq + 10, fs)

                magnitude = np.sum(np.abs(filtered_low)) + np.sum(np.abs(filtered_mid)) + np.sum(np.abs(filtered_high))

                if magnitude > max_magnitude:  # Get the higher magnitude
                    max_magnitude = magnitude
                    detected_char = char       # assign the character

            if detected_char:
                decoded_text += detected_char

        if decoded_text:
            return decoded_text

    def change_message(self):
        self.error.setText("")

    def decode_file(self):
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(self, 'Open WAV File', '', 'Wave Files (*.wav)')
        decoded_fft = None
        decoded_bandpass = None
        if filename:
            decoded_fft = self.decode_fft(filename)
            decoded_bandpass = self.decode_bandpass(filename)

        if decoded_fft and decoded_bandpass:
            self.timer.blockSignals(True)
            self.error.setStyleSheet("font: 63 12pt \"Bahnschrift SemiBold\";\n"
                                     "color: blue;")
            self.error.setText(f'Loaded successfully!\nFFT results: {decoded_fft}\nBandpass filter(2nd order) results: {decoded_bandpass}')

app = QtWidgets.QApplication(sys.argv)
MainWindow = QtWidgets.QMainWindow()
ui = Ui_MainWindow()
ui.setupUi(MainWindow)
MainWindow.show()
sys.exit(app.exec_())