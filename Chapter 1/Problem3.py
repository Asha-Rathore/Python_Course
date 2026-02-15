# Install an external module and use it to perform an operation of your interest.

import pyttsx3
engine = pyttsx3.init()
rate = engine.getProperty('rate')
print(f"Current rate: {rate}")  # Optional: Check the default rate

# Set a slower speaking rate
engine.setProperty('rate', 100)

# Get the available voices
voices = engine.getProperty('voices')

# Print available voices for reference (optional)
for index, voice in enumerate(voices):
    print(f"Voice {index}: {voice.name} ({voice.gender})")

# Set the voice to female (commonly the second voice, index 1)
engine.setProperty('voice', voices[1].id)

engine.say("I Love You Neelu")
engine.runAndWait()