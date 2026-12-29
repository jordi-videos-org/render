import sys,json;from faster_whisper import WhisperModel
f=sys.argv[1];m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
s,i=m.transcribe(f+'.mp3',language='pt' if f[:2]=='PT' else 'es',word_timestamps=True,vad_filter=False,beam_size=5,condition_on_previous_text=False)
o=[dict(text=w.word.strip(),start=round(w.start,2),end=round(w.end,2),p=round(w.probability,2)) for q in s for w in q.words];json.dump(dict(segments=o),open(f'salida/{f}.stt','w'),ensure_ascii=False);print(f,len(o))
