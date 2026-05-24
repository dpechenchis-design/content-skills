"""
Transcribe a voice note (.m4a) using PyAV + Google Speech Recognition.
Workaround for ElevenLabs STT file access bug (April 2026).

Usage:
    uv run --with av --with SpeechRecognition python skills/general_tools/scripts/transcribe_voice_note.py /path/to/audio.m4a
"""
import sys
import av
import wave
import tempfile
import speech_recognition as sr

def m4a_to_wav(input_path: str, output_path: str):
    container = av.open(input_path)
    audio_stream = next(s for s in container.streams if s.type == 'audio')
    resampler = av.AudioResampler(format='s16', layout='mono', rate=16000)
    samples = []
    for frame in container.decode(audio_stream):
        resampled = resampler.resample(frame)
        for rf in resampled:
            samples.append(rf.to_ndarray().tobytes())
    with wave.open(output_path, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(16000)
        wf.writeframes(b''.join(samples))

def transcribe(audio_path: str) -> str:
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=True) as tmp:
        wav_path = tmp.name
    m4a_to_wav(audio_path, wav_path)
    recognizer = sr.Recognizer()
    with sr.AudioFile(wav_path) as source:
        audio_data = recognizer.record(source)
    import os; os.unlink(wav_path)
    return recognizer.recognize_google(audio_data)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python transcribe_voice_note.py <audio_file>")
        sys.exit(1)
    text = transcribe(sys.argv[1])
    print(text)
