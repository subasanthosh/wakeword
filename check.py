import wave

# Open the audio file
with wave.open("noise15.wav", "rb") as wf:
    channels = wf.getnchannels()
    if channels == 1:
        print("Mono")
    elif channels == 2:
        print("Stereo")
    else:
        print(f"{channels} channels")