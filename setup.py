from setuptools import find_packages, setup

setup(
    name="multilingual assistant",
    version="0.0.1",
    author="indra",
    author_email="indra@gmail.ai",
    packages=find_packages(),
    install_requires=["SpeechRecognition","pipwin","pyaudio","gTTS","google-generativeai","python-dotenv","streamlit"]
)