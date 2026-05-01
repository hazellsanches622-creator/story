def generate_voices(parsed_script):
    voices = []
    for scene in parsed_script:
        # 伪代码，调用语音合成API
        voice = generate_voice_from_scene(scene)  # 替换成实际调用的语音生成函数
        voices.append(voice)
    return voices