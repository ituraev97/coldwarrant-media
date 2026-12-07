#!/bin/bash
cd /home/claude/coldwarrant-media/episodes/041-ms13-sent-back
ffmpeg -nostdin -v error -y -i video_raw.mp4 -i sd/mix.wav -vf "ass=subs.ass:fontsdir=/root/.fonts" -af "volume=-1.0dB" -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest final.mp4 && echo MUXDONE
cd ../..
python3 tools/cinema/finalize.py episodes/041-ms13-sent-back/final.mp4 --episode 041 --events episodes/041-ms13-sent-back/events.json --ledger variety_ledger.json --vignette 0
echo FINDONE
