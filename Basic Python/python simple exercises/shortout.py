import win32com.client

l=["HUNAIN ","AHMAD ","HASEEB ","ALI ","ABDULLAH"]
speaker=win32com.client.Dispatch("SAPI.SpVoice")
for name in l:
    speaker.speak(f"shortout to {name}")