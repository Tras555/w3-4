from flask import Flask, render_template

# 建立 Flask 應用
app = Flask(__name__)

# 首頁路由
@app.route("/")
def index():
    return render_template("index.html")

# 主程式進入點
if __name__ == "__main__":
    # debug=True 會自動重新載入程式碼
    app.run(host="0.0.0.0", port=5000, debug=True)
