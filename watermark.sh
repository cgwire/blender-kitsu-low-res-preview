ffmpeg \
  -i preview.mp4 \
  -i watermark.png \
  -filter_complex "\
    [0:v]drawtext=text='%{pts\:hms}':x=10:y=10:fontsize=24:fontcolor=white:bordercolor=black:borderw=2[v1]; \
    [v1][1:v]overlay=W-w-20:H-h-20" \
  -c:v libx264 -crf 22 -pix_fmt yuv420p \
  preview_with_stamp.mp4
