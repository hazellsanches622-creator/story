def parse(script_path):
    # 假设剧本是文本格式，简单解析
    with open(script_path, 'r') as file:
        script = file.read()
    
    # 假设每一行是一个场景
    scenes = script.split('\n')
    return scenes