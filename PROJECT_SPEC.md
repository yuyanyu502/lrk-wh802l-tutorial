# LRK-WH802L 沥青无核密度仪 · 微信扫码实训系统执行需求文档（给 Dot / Muse）

## 1. 项目目标
将本压缩包内的 **LRK-WH802L 沥青无核密度仪实训系统（手机竖屏与微信扫码专版）** 完成本地中文真人质感 MP3 配音生成、本地联调验收、静态网站上线部署，并生成一张 300 DPI 可打印塑封的仪器箱扫码贴纸。

核心解决痛点：
- 彻底摆脱微信内置浏览器屏蔽 `speechSynthesis`（系统 TTS）导致的无声或字幕秒跳问题，改用本地静态 `./audio/s01.mp3` ~ `./audio/s16.mp3` 音频播放 + 音画双屏障同步。
- 单页四合一：集 **教学视频（16步逐键演示） / 1:1 真机自由仿真 / 5关实操考核与截图凭证 / 可打印 A4 图文手册与自动计算实验记录表** 于一体。

---

## 2. 目录结构说明
解压后请保持以下目录结构不变（`audio/` 目录会在执行脚本后自动生成 16 个 MP3 文件）：

```text
lrk-wh802l-tutorial/
├── index.html                  # 主程序（手机优先 H5，零外部依赖）
├── PROJECT_SPEC.md             # 本文档（执行规范与验收清单）
├── README.md                   # 简要说明
├── audio/                      # [待生成] 存放 s01.mp3 ~ s16.mp3
└── scripts/
    ├── audio_script.json       # 6章节16步旁白与动作配置（单一数据源）
    ├── generate_audio.py       # Edge-TTS 批量生成中文 MP3 脚本
    └── make_qr_poster.py       # 生成带警示语的 300 DPI 仪器箱二维码贴纸 PNG
```

---

## 3. 自动化执行步骤（请按顺序执行）

### 第 1 步：安装 Python 依赖（Windows 环境）
```bash
pip install edge-tts "qrcode[pil]" pillow
```

### 第 2 步：批量生成 16 条中文教学配音 MP3
```bash
python scripts/generate_audio.py
```
- 默认音色：`zh-CN-YunxiNeural`（沉稳清晰男声），语速 `-12%`（平缓适中）。
- 如需切换女声或调整语速，可传参重生成：
  ```bash
  python scripts/generate_audio.py --voice zh-CN-XiaoxiaoNeural --rate "-10%" --force
  ```
- **验收标准**：`audio/` 目录下存在 `s01.mp3` 至 `s16.mp3` 共 16 个文件，每个文件大于 10 KB，总计约 800 KB ~ 1.5 MB。

### 第 3 步：本地 HTTP 服务启动与验收
> **注意**：不要直接双击用 `file://` 打开 `index.html`，部分浏览器会拦截本地音频加载。

```bash
python -m http.server 8000
```
打开浏览器访问 `http://localhost:8000`（建议使用 Chrome F12 切换手机竖屏视图 `390×844`），核对以下 5 项：
1. **教学视频有声且音画同步**：点击“▶ 开始播放”，能听到清晰中文人声，进度条平滑推进，且**必须等当前步骤语音完全播完且按键动画完成后**才进入下一步；无“未检测到 MP3”黄色降级提示。
2. **倍速与章节跳转正常**：切换 `0.85x / 1.0x / 1.15x`、点击章节胶囊、勾选“节末停顿”均正常响应。
3. **1:1 真机仿真功能完整**：切到“真机仿真”，开机后可进入参数设置逐位输入数字修改 `最大理论密度 / 铺层厚度 / 公称最大粒径`，可进入钻芯标定反算偏置，可在扫描期间点击“模拟测试中误触机身”触发红框告警。
4. **实操考核与凭证生成**：切到“实操考核”，完成 5 关任务后能正常弹出带姓名、学号、得分与违规触碰次数的通过凭证卡片。
5. **图文手册与记录表**：切到“图文手册”，输入 5 点实测密度能自动计算压实度、空隙率及平均值，点击“打印 A4 纸质版”预览排版整洁。

### 第 4 步：推送至 GitHub 并部署公网 HTTPS 网址
1. 将整个项目（**务必包含已生成的 `audio/` 文件夹及 16 个 MP3**）初始化并推送到 GitHub 仓库：
   ```bash
   git init
   git add index.html README.md PROJECT_SPEC.md audio/ scripts/
   git commit -m "feat: add LRK-WH802L mobile tutorial with local MP3 audio"
   ```
2. 选择以下任一托管方式获取 `https://...` 永久网址：
   - **推荐（国内微信扫码最稳）**：在 **腾讯云 EdgeOne Pages** 或 **阿里云 ESA Pages** 导入该 GitHub 仓库，根目录直接静态部署，免构建命令（Build Command 留空，Output Directory 填 `.`）。
   - **备用（快速免费测试）**：将 GitHub 仓库设为 **Public**，在仓库 `Settings -> Pages` 中选择 `Deploy from a branch -> main -> /(root)` 保存，等待 1 分钟获取 `https://<username>.github.io/<repo>/`。

### 第 5 步：微信无代理实测与生成仪器箱贴纸
1. 用手机在**关闭代理（4G/5G 或校园网直连）**状态下，微信打开部署好的 `https://...` 网址，确认 3 秒内打开且人声播放流畅。
2. 运行贴纸生成脚本（替换为实际公网网址）：
   ```bash
   python scripts/make_qr_poster.py "https://你的实际部署网址/"
   ```
3. 根目录将生成 `LRK-WH802L_扫码贴纸.png`（300 DPI，含型号标题、红色防触碰警示语与高容错二维码），可直接打印塑封贴于仪器箱盖内侧。

---

## 4. 常见问题排查
- **`edge-tts` 生成失败或超时**：检查本机代理或网络是否可访问微软语音接口；脚本内置 3 次自动重试，可重新执行 `python scripts/generate_audio.py`（已生成的 MP3 会自动跳过）。
- **手机微信打开没声音**：确认手机未开静音模式且媒体音量已调大；确认 `audio/s01.mp3` 等文件已随仓库成功部署，可在浏览器直接访问 `https://你的网址/audio/s01.mp3` 验证是否返回 200。
