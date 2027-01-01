import json
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8')
s,_=m.transcribe('a.ogg',language='es',beam_size=3,word_timestamps=False,vad_filter=True)
json.dump([[round(x.start,2),round(x.end,2),x.text.strip()] for x in s],open('o.json','w'),ensure_ascii=False)
