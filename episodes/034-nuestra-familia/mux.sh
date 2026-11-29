#!/bin/bash
cd /home/claude/coldwarrant-media/episodes/034-nuestra-familia
ffmpeg -nostdin -v error -y -i video_raw.mp4 -i sd/mix.wav -vf "ass=subs.ass:fontsdir=/root/.fonts" -af "volume=-1.0dB" -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest final.mp4 && echo MUXDONE
cd ../..
python3 tools/cinema/finalize.py episodes/034-nuestra-familia/final.mp4 --episode 034 --events episodes/034-nuestra-familia/events.json --ledger variety_ledger.json --vignette 0
echo FINDONE
