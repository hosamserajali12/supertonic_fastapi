from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from supertonic import TTS

app = FastAPI()

# تحميل الموديل
tts = TTS(auto_download=True)

# اختيار الصوت
style = tts.get_voice_style("M1")


class TTSRequest(BaseModel):
    text: str


@app.post("/tts")
async def generate_tts(data: TTSRequest):

    output_path = "output.wav"

    wav, duration = tts.synthesize(
        data.text,
        voice_style=style,
        lang="en"
    )

    tts.save_audio(wav, output_path)

    return FileResponse(
        output_path,
        media_type="audio/wav",
     
        filename="speech.wav"
    )