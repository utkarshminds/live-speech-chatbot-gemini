import streamlit as st
import io
import wave
from google import genai
from google.genai import types

# --- Configuration ---
# Model 1: Understands your audio and writes a text response
CHAT_MODEL = "gemini-2.5-flash"
# Model 2: Reads that text response out loud
TTS_MODEL = "gemini-2.5-flash-preview-tts"
RECEIVE_SAMPLE_RATE = 24000

if "GEMINI_API_KEY" not in st.secrets:
    st.error("Please add your GEMINI_API_KEY to .streamlit/secrets.toml")
    st.stop()

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

def pcm_to_wav(pcm_data: bytes, sample_rate: int = RECEIVE_SAMPLE_RATE) -> bytes:
    """Converts raw PCM audio bytes from Gemini into a playable WAV format."""
    wav_io = io.BytesIO()
    with wave.open(wav_io, 'wb') as wav_file:
        wav_file.setnchannels(1)      # Mono
        wav_file.setsampwidth(2)      # 16-bit
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(pcm_data)
    return wav_io.getvalue()

# --- Streamlit UI ---
st.set_page_config(page_title="Gemini Voice Chat", page_icon="🎤")
st.title("🎤 Talk to Gemini")
st.write("Record a message, and Gemini will respond with audio!")

recorded_audio = st.audio_input("Record your question")

if recorded_audio is not None:
    st.success("Audio captured! Sending to Gemini...")
    
    with st.spinner("Gemini is thinking (and speaking)..."):
        try:
            # STEP 1: Send user audio to the chat model to get a text response
            chat_response = client.models.generate_content(
                model=CHAT_MODEL,
                contents=[
                    types.Part.from_bytes(
                        data=recorded_audio.getvalue(),
                        mime_type="audio/wav"
                    ),
                    "You are a helpful and friendly AI assistant. Please respond directly to the audio in hindi."
                ]
            )
            text_response = chat_response.text

            # STEP 2: Send the text response to the TTS model to generate speech
            tts_response = client.models.generate_content(
                model=TTS_MODEL,
                contents=text_response,
                config=types.GenerateContentConfig(
                    response_modalities=["AUDIO"],
                    speech_config=types.SpeechConfig(
                        voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                voice_name="Aoede", # You can also try 'Kore', 'Puck', or 'Charon'
                            )
                        )
                    )
                )
            )

            # STEP 3: Extract the audio bytes and convert for the browser
            pcm_bytes = tts_response.candidates[0].content.parts[0].inline_data.data
            audio_bytes = pcm_to_wav(pcm_bytes)

            # STEP 4: Display the results
            st.divider()
            st.write("**Gemini's Audio Response:**")
            st.audio(audio_bytes, format="audio/wav", autoplay=True)
            
            with st.expander("Show text transcript"):
                st.write(text_response)

        except Exception as e:
            st.error(f"An error occurred: {e}")