from mutagen.id3 import ID3,APIC,TIT2,TPE1,TYER,TALB,TRCK,TCOM,COMM,TCON # type: ignore
from mutagen import File
import sys
import os

file_path = sys.argv[1]
file_name = os.path.basename(file_path)
title, _ = os.path.splitext(file_name)

audio = File(file_path, easy=False)
if audio=={}:
    audio=ID3()
else:
    audio=ID3(file_path)
# Add album cover art
with open("cover.png", "rb") as albumart:
    audio.add(
        APIC(
            encoding=3,  # 3 is for utf-8
            mime="image/png",  # image type
            type=3,  # 3 is for the cover image
            desc=u"Cover",
            data=albumart.read()
        )
    )
# Add title
audio.add(TIT2(encoding=3, text=title))
# Add artist
audio.add(TPE1(encoding=3, text="DESLRV"))
# Add year
audio.add(TYER(encoding=3, text="2026"))
# Add track number, it's stored in a file and should be increased again afterwards
with open("track.txt", "r") as track_file:
    track_number = track_file.read()
audio.add(TRCK(encoding=3, text=track_number))
with open("track.txt", "w") as track_file:
    track_file.write(str(int(track_number) + 1))
# and album name
audio.add(TALB(encoding=3, text="WeeklyBeats 2026"))
# also composer
composer=input("Composer: ")
audio.add(TCOM(encoding=3, text=composer))
# Change the genre
audio.add(TCON(encoding=3, text="Chiptune"))
# remove the comment
audio.delall("COMM")
# Save changes
audio.save(file_path)