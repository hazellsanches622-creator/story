from moviepy.editor import concatenate_videoclips

def assemble_video(images, voices):
    video_clips = []
    for image, voice in zip(images, voices):
        # 假设生成每个视频片段
        clip = create_video_clip(image, voice)  # 替换成实际视频生成代码
        video_clips.append(clip)
    
    final_video = concatenate_videoclips(video_clips)
    return final_video