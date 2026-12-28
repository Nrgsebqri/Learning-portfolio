"""Transcription workflow: segment timing and speaker turns."""
segments=[(0.0,2.4,"Speaker 1","Hello, welcome."),(2.5,5.0,"Speaker 2","Thanks for having me."),
          (5.1,8.0,"Speaker 1","Let us start with the data.")]
for start,end,speaker,text in segments:
    print(f"[{start:05.1f}-{end:05.1f}] {speaker}: {text}")
print("total duration",segments[-1][1],"seconds; words",sum(len(t.split()) for *_,t in segments))
