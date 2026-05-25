
import whisper

model = whisper.load_model("base")

result = model.transcribe(audio = "audio_files/Artificial_Intelligence_AI_Lifecycle_144P.mp3", 
                          language="hi",
                          task="translate" )

print(result)

