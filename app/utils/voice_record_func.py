from app.services.predict_emotion_from_voice import *

import os

class VoiceRecordFunc:
    def record_audio():
        PEFC = predictEmotionFromVoice()

        rec_duration = 10

        rec_sub_dir = os.path.join(
            "C:\\Users\\kumar\\Music\\MY\\RP\\testting\\backend\\app\\utils\\tmp",
            "voice_recording.wav",
        )

        PEFC.voice_recording(rec_sub_dir, duration=rec_duration)
        return "Recording Successfully"

    def predict_emotion():
        model_sub_dir = os.path.join(
            "C:\\Users\\kumar\\Music\\MY\\RP\\testting\\backend\\app\\utils\\train_model",
            "[CNN-LSTM]M.hdf5",
        )

        PEFC = predictEmotionFromVoice(model_sub_dir)

        rec_sub_dir = os.path.join(
            "C:\\Users\\kumar\\Music\\MY\\RP\\testting\\backend\\app\\utils\\tmp",
            "voice_recording.wav",
        )

        step = 1  
        sample_rate = 16000 
        emotions, timestamp = PEFC.predict_emotion_from_file(
            rec_sub_dir, chunk_step=step * sample_rate
        )
        print(emotions)

        major_emotion = max(set(emotions), key=emotions.count)
        print(major_emotion)
        
        response = {
            "Major Emotion" : major_emotion,
            "All emotion" : emotions
        }
        return response