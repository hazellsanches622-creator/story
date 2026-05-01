from flask import Flask, render_template, request, redirect, url_for
import os
from modules import script_parser, image_generator, voice_generator, video_assembler

app = Flask(__name__)

# 设置上传目录
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# 主界面，展示上传剧本的页面
@app.route('/')
def index():
    return render_template('index.html')

# 上传剧本并处理
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'script' not in request.files:
        return redirect(request.url)
    
    script_file = request.files['script']
    if script_file.filename == '':
        return redirect(request.url)
    
    # 保存上传的剧本
    script_path = os.path.join(app.config['UPLOAD_FOLDER'], script_file.filename)
    script_file.save(script_path)
    
    # 调用解析和生成过程
    parsed_script = script_parser.parse(script_path)
    images = image_generator.generate_images(parsed_script)
    voices = voice_generator.generate_voices(parsed_script)
    video = video_assembler.assemble_video(images, voices)
    
    # 保存生成的视频
    video_path = os.path.join('static/output_videos', 'final_video.mp4')
    video.save(video_path)
    
    return render_template('index.html', video_path=video_path)

if __name__ == '__main__':
    app.run(debug=True)