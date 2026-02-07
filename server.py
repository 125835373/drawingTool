from flask import Flask, send_from_directory
import os

app = Flask(__name__)

# 设置静态文件目录
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    """主页 - 显示抽签工具"""
    return send_from_directory(DIRECTORY, 'index.html')

@app.route('/<path:filename>')
def serve_file(filename):
    """提供静态文件服务"""
    return send_from_directory(DIRECTORY, filename)

if __name__ == '__main__':
    # host='0.0.0.0' 允许局域网访问
    # port=5000 指定端口
    app.run(host='0.0.0.0', port=5000, debug=False)
