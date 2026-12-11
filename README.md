# Python 课程网站本地试点

Jupyter Book 2 提供课程首页和 Lecture 24 Part 1 阅读页。左侧课程导航会随构建列出 Notebook 的一到四级 Markdown 标题。点击标题可跳到右侧讲义中的对应位置。讲义开头的「在线运行 Lecture 24」会打开 JupyterLite 中的同一份讲义。

## 本地预览

在本目录运行 `bash preview.sh`，然后打开 [课程首页](http://127.0.0.1:8765/)。如果端口被占用，可以用 `bash preview.sh 8766`。

## 重新构建

首次构建使用 Python 3.11 或更新版本，以及 Node.js 22 或更新版本。从本目录运行：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/install_rise_lite.py
bash build.sh
bash preview.sh
```

`build.sh` 从课程目录的 `JupyterNoteBooks` 读取 Lecture 24 Part 1，为阅读版和运行版生成 Notebook 副本，并将两张附件图导出到副本旁的 `assets/`。编辑原讲义后，重新执行 `bash build.sh` 即可更新两种视图。

## 在浏览器运行示例

打开 [在线 Notebook](http://127.0.0.1:8765/lite/lab/index.html?path=lecture-24-part-1.ipynb)，等待 Python (Pyodide) 内核启动。点击 Iris 数据加载或 `StandardScaler` 代码单元，按 `Shift+Enter` 运行。

打开 [幻灯片放映](http://127.0.0.1:8765/lite/lab/index.html?path=lecture-24-part-1.ipynb&presentation=1)，或在在线 Notebook 工具栏点击 RISE Lite 的放映按钮。用左右方向键翻页，较长的页面可以页内滚动。点击代码单元后按 `Shift+Enter` 运行，按 `Esc` 返回 Notebook。

当前示例的 `static/pyodide/` 包含这份讲义运行所需的 Pyodide 和软件包。JupyterLite 会随站点提供这些文件。如果在另一份没有这个缓存的项目中重新构建，`jupyter-lite.json` 会从 Pyodide CDN 加载内核。

## GitHub Pages

GitHub Actions 从 `source/lecture-24-part-1.ipynb` 构建课程首页和 Lecture 24 Part 1，并为在线 Notebook 打包 Pyodide 及相关依赖。更新公开讲义时，将要发布的 `.ipynb` 复制到该路径，再提交到 `main`。部署日志在仓库的 Actions 中查看。
