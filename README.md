# LRK-WH802L 沥青无核密度仪 · 微信扫码实训系统

## 目录结构
- `index.html`：手机端四合一 H5 主程序（教学视频 / 1:1 真机仿真 / 实操考核 / 图文手册）
- `scripts/audio_script.json`：6 章节 16 步旁白文本与动作配置（单一数据源）
- `scripts/generate_audio.py`：基于 `edge-tts` 一键生成 `audio/s01.mp3` ~ `audio/s16.mp3`
- `scripts/make_qr_poster.py`：根据部署网址生成 300 DPI 可打印塑封贴纸 PNG
- `audio/`：存放生成的 MP3 配音文件（需运行脚本生成后一并提交部署）

## 快速上手（Windows）
1. 安装依赖：
   ```bash
   pip install edge-tts qrcode[pil] pillow
   ```
2. 生成 16 条真人质感中文教学 MP3：
   ```bash
   python scripts/generate_audio.py
   ```
3. 本地预览测试（不要直接双击 file:// 打开，建议起本地服务）：
   ```bash
   python -m http.server 8000
   ```
   浏览器访问 `http://localhost:8000` 检查音画同步与按键交互。
4. 推送至 GitHub 仓库，并在 **腾讯云 EdgeOne Pages**（推荐国内微信直连）或 **GitHub Pages** 部署，获取 `https://...` 网址。
5. 生成仪器箱打印贴纸：
   ```bash
   python scripts/make_qr_poster.py "https://你的部署网址/"
   ```

## 本次交付说明
- `audio/s01.mp3` 至 `audio/s16.mp3` 已按原旁白生成，使用云希男声、默认 −12% 语速，发布音轨为单声道 MP3（32 kbps）。
- 安装与本次测试一致的版本：`python -m pip install -r requirements.txt`。
- 本页为教学仿真；课堂示例参数、模拟数值和示例判定不替代厂家手册、现场试验条件或项目验收标准。
- 扫码贴纸必须使用最终 HTTPS 地址。部署后先用关闭代理的手机微信试开首页，点“开始播放”验证有声，再运行贴纸脚本并扫码复核；不要打印测试网址。
