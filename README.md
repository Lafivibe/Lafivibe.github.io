# Personal Home Page

这是一个基于 `SRInternet/Home_Page` 改造的个人主页，用于展示通用个人信息，而不是 GitHub 开发者资料。页面保留原模板的玻璃拟态、渐变、深色模式、响应式布局和图表风格。

## 当前内容

- 基本信息：姓名、邮箱、学校、学院、专业、籍贯
- 研究兴趣：AI × Design、交互设计、信息可视化、情感计算、数字艺术
- 近期项目：LLM 情感分析、音乐数字艺术智能可视化研究
- 组织经历：浙江大学学生绿之源协会副会长
- OpenReview 友好：页面显式展示姓名和邮箱

## 修改个人信息

正式部署前，请先修改：

- `config.json`：姓名、邮箱、简介、标签、项目卡片、联系方式
- `Introduction.md`：正文介绍、研究兴趣、项目细节

其中 `config.json` 里的 `name` 和 `email` 会直接展示在首页左侧卡片中。OpenReview 的 Personal Links 要求页面能显示姓名和邮箱，所以这两个字段务必替换为真实信息。

## 本地运行

```bash
pip install -r requirements.txt
python app.py
```

然后访问：

```text
http://127.0.0.1:5000
```

## 生成静态页面

```bash
python build_static.py
```

运行后会在项目根目录生成 `index.html`。这个仓库可以作为静态网站部署。

## 获得 http/https 链接

OpenReview 需要填写以 `http://` 或 `https://` 开头的公开链接，不需要一定购买域名。推荐任选一种免费方式：

- GitHub Pages：`https://你的GitHub用户名.github.io/仓库名/`
- Vercel：导入仓库后自动生成 `https://项目名.vercel.app`
- Netlify：导入仓库或拖拽静态文件后生成 `https://项目名.netlify.app`

如果你没有自定义域名，使用这些平台自动生成的 `https://...` 链接即可。

## 技术栈

- Flask
- Jinja2
- Tailwind CSS
- Chart.js
- Markdown

## License

原模板使用 MIT License。本项目改造后仍保留 MIT License。
