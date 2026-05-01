script-to-video/
├── app.py                   # 主程序，启动Flask或Django应用
├── requirements.txt         # 所有依赖的Python库
├── config.py                # 配置文件，例如API密钥，端口设置等
├── modules/                 # 存放所有功能模块的文件夹
│   ├── __init__.py
│   ├── script_parser.py     # 剧本解析模块
│   ├── image_generator.py   # 图像生成模块
│   ├── voice_generator.py   # 声音生成模块
│   ├── video_assembler.py   # 视频拼接模块
│   └── scene_layout.py      # 场景分镜模块
├── static/                  # 存放静态文件（如图像、视频等）
│   └── output_videos/
├── templates/               # 存放前端HTML页面
│   ├── index.html           # 用户上传界面
├── LICENSE                  # 项目许可
└── README.md                # 项目说明
