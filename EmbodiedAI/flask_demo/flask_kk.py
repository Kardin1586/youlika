from flask import Flask

app = Flask(__name__)  # 创建 Flask 应用实例

@app.route('/')  # 定义访问路径 / 对应的函数
def home():
    return 'Hello, kk!'  # 定义返回给浏览器的内容

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
