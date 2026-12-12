#!/bin/bash
set -e
cd ~/workspace/your_files/hero-video

FONT_B=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
FONT_R=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf

# Per-slide segment: subtle Ken Burns zoom (1.00 -> 1.08), 3.5s @30fps, 1080x1350
mkseg() {
  ffmpeg -y -v error -loop 1 -i "$1" -filter_complex \
    "[0:v]scale=2160:2700,zoompan=z='min(1.08,1+0.08*on/104)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=105:s=1080x1350:fps=30,format=yuv420p[v]" \
    -map "[v]" -t 3.5 -c:v libx264 -preset medium -crf 20 "$2"
}
mkseg genai-creator.webp seg0.mp4
mkseg agentic-ai.webp seg1.mp4
mkseg multi-agent.webp seg2.mp4
mkseg rag-retrieval.webp seg3.mp4
mkseg ship-it.webp seg4.mp4

# Crossfade chain (0.7s fades) + bottom strip + title/description overlays + end fade
ffmpeg -y -v error -i seg0.mp4 -i seg1.mp4 -i seg2.mp4 -i seg3.mp4 -i seg4.mp4 -filter_complex "
[0:v][1:v]xfade=transition=fade:duration=0.7:offset=2.8[x1];
[x1][2:v]xfade=transition=fade:duration=0.7:offset=5.6[x2];
[x2][3:v]xfade=transition=fade:duration=0.7:offset=8.4[x3];
[x3][4:v]xfade=transition=fade:duration=0.7:offset=11.2[x4];
[x4]drawbox=x=0:y=1010:w=1080:h=340:color=black@0.40:t=fill,
drawtext=fontfile=$FONT_B:text='Generative AI':fontsize=56:fontcolor=white:x=(w-text_w)/2:y=1050:enable='between(t,0,3.5)',
drawtext=fontfile=$FONT_R:text='Ideas become images, language,':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1135:enable='between(t,0,3.5)',
drawtext=fontfile=$FONT_R:text='and new possibilities.':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1180:enable='between(t,0,3.5)',
drawtext=fontfile=$FONT_B:text='Agentic AI':fontsize=56:fontcolor=white:x=(w-text_w)/2:y=1050:enable='between(t,2.8,6.3)',
drawtext=fontfile=$FONT_R:text='Plan a path, choose tools,':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1135:enable='between(t,2.8,6.3)',
drawtext=fontfile=$FONT_R:text='and move work forward.':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1180:enable='between(t,2.8,6.3)',
drawtext=fontfile=$FONT_B:text='Multi-agent systems':fontsize=56:fontcolor=white:x=(w-text_w)/2:y=1050:enable='between(t,5.6,9.1)',
drawtext=fontfile=$FONT_R:text='Specialists collaborate around':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1135:enable='between(t,5.6,9.1)',
drawtext=fontfile=$FONT_R:text='one shared outcome.':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1180:enable='between(t,5.6,9.1)',
drawtext=fontfile=$FONT_B:text='Retrieval-augmented generation':fontsize=48:fontcolor=white:x=(w-text_w)/2:y=1050:enable='between(t,8.4,11.9)',
drawtext=fontfile=$FONT_R:text='Retrieve trusted sources and':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1135:enable='between(t,8.4,11.9)',
drawtext=fontfile=$FONT_R:text='ground every answer.':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1180:enable='between(t,8.4,11.9)',
drawtext=fontfile=$FONT_B:text='From idea to production':fontsize=56:fontcolor=white:x=(w-text_w)/2:y=1050:enable='between(t,11.2,14.7)',
drawtext=fontfile=$FONT_R:text='Turn useful ideas into software':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1135:enable='between(t,11.2,14.7)',
drawtext=fontfile=$FONT_R:text='people can rely on.':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=1180:enable='between(t,11.2,14.7)',
fade=t=out:st=14.1:d=0.6[v]" \
  -map "[v]" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -movflags +faststart \
  -an hero-carousel.mp4

ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,codec_name -of default=noprint_wrappers=1 hero-carousel.mp4
ls -la hero-carousel.mp4
