import pysrt
import os

subs = pysrt.open('nodejs.srt')
segment_length = 15  # in seconds
total_duration = subs[-1].end.ordinal / 1000  # total in seconds
num_segments = int(total_duration // segment_length) + 1

for i in range(num_segments):
    start = i * segment_length
    end = (i + 1) * segment_length
    segment = []

    for sub in subs:
        sub_start = sub.start.ordinal / 1000
        sub_end = sub.end.ordinal / 1000
        if sub_end > start and sub_start < end:
            new_sub = sub
            new_sub.shift(seconds=-start)
            segment.append(new_sub)

    if segment:
        filename = f'shorts/output{i:03d}.srt'
        pysrt.SubRipFile(items=segment).save(filename, encoding='utf-8')
