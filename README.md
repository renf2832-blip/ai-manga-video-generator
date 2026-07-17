# 🎬 AI Manga Video Generator

一键生成高质量AI漫剧视频系统 - 本地运行，完全控制成本

## ✨ 功能特性

- 📝 **智能剧本生成** - 本地LLM生成创意剧本
- 🎨 **高质量漫画图像** - Stable Diffusion本地运行
- 🔊 **自然语音配音** - Edge TTS免费API
- 🎬 **自动视频合成** - FFmpeg高效处理
- 💰 **零额外成本** - 所有核心功能免费
- 🚀 **完全离线** - 保护隐私，快速处理

## 🛠️ 系统要求

### 硬件
- GPU: NVIDIA RTX 3060 或更好 (推荐 24GB+ VRAM)
- RAM: 16GB+ 系统内存
- 存储: 100GB+ (用于模型和输出)
- CPU: Intel i7/AMD Ryzen 7 或更好

### 软件
- Python 3.10+
- CUDA 11.8+ (GPU加速)
- FFmpeg 4.4+
- Git

## 📦 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/renf2832-blip/ai-manga-video-generator.git
cd ai-manga-video-generator
```

### 2. 运行安装脚本
```bash
# Linux/Mac
bash setup.sh

# Windows
python setup.py
```

### 3. 启动生成器
```bash
python main.py --prompt "一个勇敢的骑士拯救被困的公主" --quality high
```

## 🎯 使用示例

### 基础用法
```bash
python main.py --prompt "提示词内容"
```

### 高级选项
```bash
python main.py \
  --prompt "提示词" \
  --quality high \
  --duration 60 \
  --style anime \
  --fps 30 \
  --output ./output/my_video.mp4
```

### 参数说明
- `--prompt`: 创意描述 (必需)
- `--quality`: high/medium/low (默认: medium)
- `--duration`: 视频时长(秒) (默认: 60)
- `--style`: anime/manga/comic (默认: anime)
- `--fps`: 帧率 (默认: 24)
- `--output`: 输出路径 (默认: ./output/result.mp4)

## 📊 架构设计

```
┌─────────────┐
│   提示词    │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ 1. 剧本生成      │ ← Ollama + Llama 2
│ (Prompt生成)   │
└──────┬──────────┘
       │
       ▼
┌──────────────────┐
│ 2. 图像生成      │ ← Stable Diffusion
│ (逐帧漫画)      │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ 3. 配音生成      │ ← Edge TTS
│ (语音叙述)      │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ 4. 视频合成      │ ← FFmpeg
│ (MP4输出)       │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ ✅ 完成视频      │
│ (可直接发布)    │
└──────────────────┘
```

## 💾 成本分析

| 项目 | 成本 | 备注 |
|------|------|------|
| Ollama (LLM) | 免费 | 开源本地运行 |
| Stable Diffusion | 免费 | 开源本地运行 |
| Edge TTS | 免费 | 微软免费API |
| FFmpeg | 免费 | 开源 |
| **总计** | **$0** | **完全免费** |

## 📚 详细文档

- [💾 安装指南](./docs/INSTALLATION.md) - 详细的环境配置步骤
- [🔌 API文档](./docs/API.md) - 完整的API参考
- [🐛 故障排除](./docs/TROUBLESHOOTING.md) - 常见问题解决
- [📖 使用示例](./docs/EXAMPLES.md) - 真实使用案例

## 🚀 现在就开始!

请按照 [安装指南](./docs/INSTALLATION.md) 设置您的环境。

---

**现在就开始创建您的第一个AI漫剧吧！** 🎬✨
