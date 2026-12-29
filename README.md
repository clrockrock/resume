# 钟岩 (Yan Zhong) · 双语个人简历 / Resume

> Senior Full-Stack Architect · AI Agent & Web Platforms / 全栈工程师 / 架构师 · AI Agent底座 & Web图形平台

- 🌐 **Online Web Resumes (双语在线简历)**:
  - 🇺🇸 **English Version**: [https://clrockrock.github.io/resume/en/](https://clrockrock.github.io/resume/en/)
  - 🇨🇳 **中文版**: [https://clrockrock.github.io/resume/zh/](https://clrockrock.github.io/resume/zh/)
- 正式域名启用后： [English](https://resume.clrock.cn/en/) · [中文版](https://resume.clrock.cn/zh/)（GitHub Pages 原链接向下兼容）。
- 📄 **Download PDFs (PDF 简历直链)**:
  - 🇺🇸 **English PDF (2-Page A4)**: [resume-en.pdf](resume-en.pdf)
  - 🇨🇳 **中文版 PDF (2页标准 A4)**: [resume-zh.pdf](resume-zh.pdf)
- 💼 **LinkedIn**: [linkedin.com/in/zhongyan](https://www.linkedin.com/in/zhongyan)
- 🐙 **GitHub**: [github.com/clrockrock](https://github.com/clrockrock)
- 📧 **Email**: [noclrock@gmail.com](mailto:noclrock@gmail.com)

---

## 个人概况 / About

拥有 12 年软件研发经验的全栈工程师 / 架构师，深度聚焦企业级 AI Agent 架构演进、政策规则引擎、自由画布图形引擎与复杂数据中台建设。

12-year Senior Full-Stack Engineer & Architect specializing in enterprise AI Agent architectures, policy rule engines, infinite canvas graphic systems, and complex data platforms.

排版完全遵循 [Kami](https://github.com/tw93/kami) 纸质美学体系（英文使用 Charter 衬线字体，中文使用仓耳今楷02，暖米色纸张 `#f5f4ed` 与沉稳墨蓝 `#1B365D` 强调色，严格双页 A4 黄金平衡）。

## 项目结构 / Project Structure

```text
├── index.html        # 默认英文入口（自动生成）
├── en/index.html     # 英文语言入口（自动生成）
├── zh/index.html     # 中文语言入口（自动生成）
├── site-url.txt      # 当前站点 HTTPS 基址，用于 canonical / hreflang
├── scripts/build_routes.py # 静态路由生成器
├── resume-en.html    # 英文源文件及旧网址
├── resume-en.pdf     # 英文交付 PDF（严格 2 页）
├── resume-zh.html    # 中文源文件及旧网址
├── resume-zh.pdf     # 中文交付 PDF（严格 2 页）
├── content.json      # 英文结构化数据契约 IR
├── content-cn.json   # 中文结构化数据契约 IR
└── fonts/            # 字体资源（Charter、JetBrains Mono、仓耳今楷02）
```

## 本地预览 / Preview Locally

保留默认入口及原有 .html 链接；推荐使用对称的 `/en/` 与 `/zh/`。更新每种语言的源 HTML 和对应 JSON（简介由 JSON 同步），执行生成器后提交静态产物。`site-url.txt` 是当前可访问站点的唯一基址配置。正式域名完成 GitHub Pages 绑定、DNS 和 HTTPS 验证后，更新该文件并重新生成 canonical / hreflang。

Keep the original entry links; use the symmetric language URLs for new links. Edit the source HTML and its JSON, then regenerate the aliases.

本地预览：

```bash
python3 scripts/build_routes.py
python3 scripts/build_routes.py --check
python3 -m http.server 8000
# http://localhost:8000/en/
# http://localhost:8000/zh/
```
