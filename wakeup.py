import joblib
import librosa
import numpy as np
import pyaudio
model = joblib.load("models/Wake_word_model.pkl")

frames_need = int(16000/1024*1)

def mfcc_features(audio):
    mfcc = librosa.feature.mfcc(y=audio,sr=16000,n_mfcc=13)
    mfcc_mean = np.mean(mfcc.T,axis=0)
    return mfcc_mean


p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16, channels=1,rate=16000,input=True,frames_per_buffer=1024)
while True:
    print("Listening...")
    frames = []
    for _ in range(frames_need):
        data = stream.read(1024,exception_on_overflow = False)
        frames.append(data)
    audio_data = b"".join(frames)
    audio = np.frombuffer(audio_data,dtype=np.int16).astype(np.float32)

    mfcc_audio = mfcc_features(audio).reshape(1, -1)
    
    #print(mfcc_audio.shape)
    result = model.predict(mfcc_audio)
    print(result)
    
