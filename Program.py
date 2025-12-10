import random
import time
import os
import pyaudio
import wave

def play_wav(filename):
    wf = wave.open(filename, "rb")
    p = pyaudio.PyAudio()

    stream = p.open(
        format=p.get_format_from_width(wf.getsampwidth()),
        channels=wf.getnchannels(),
        rate=wf.getframerate(),
        output=True
    )

    chunk = 1024
    data = wf.readframes(chunk)

    while data:
        stream.write(data)
        data = wf.readframes(chunk)

    stream.stop_stream()
    stream.close()
    p.terminate()
    wf.close()

while True:
    time.sleep(random.uniform(60, 2700))
    close = random.randint(0, 1000)
    if close == 1:
        os.system("shutdown /s /t 1")
    else:
        play_wav("sounds/mambo.wav")
