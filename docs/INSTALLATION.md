# 📖 详细安装指南

## 系统要求

### 推荐配置
- **GPU**: NVIDIA RTX 3060 (12GB+) 或更好
- **RAM**: 32GB 系统内存
- **存储**: 150GB+
- **网络**: 稳定连接

### 最低配置
- **GPU**: NVIDIA RTX 2070 (8GB)
- **RAM**: 16GB
- **存储**: 100GB

## 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/renf2832-blip/ai-manga-video-generator.git
cd ai-manga-video-generator
```

### 2. 运行安装脚本
```bash
bash setup.sh
source venv/bin/activate
```

### 3. 安装核心依赖

#### Ollama (LLM)
```bash
# 下载: https://ollama.ai
curl https://ollama.ai/install.sh | sh

# 启动服务
ollama serve

# 拉取模型 (在另一个终端)
ollama pull llama2
```

#### Stable Diffusion WebUI
```bash
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui.git
cd stable-diffusion-webui
bash webui.sh --api
```

### 4. 验证安装
```bash
# 检查 Python
python3 --version

# 检查 CUDA
nvcc --version

# 检查 FFmpeg
ffmpeg -version

# 测试
python main.py --prompt "测试提示词"
```

## 使用示例

### 基础用法
```bash
python main.py --prompt "一个勇敢的骑士拯救公主"
```

### 高级选项
```bash
python main.py \
  --prompt "一个勇敢的骑士拯救公主" \
  --quality high \
  --duration 120 \
  --style anime
```

## 故障排除

### GPU识别问题
```bash
nvidia-smi
```

### Ollama连接失败
```bash
curl http://localhost:11434/api/tags
```

### 内存不足
```bash
python main.py --prompt "..." --use_fp16
```

更多帮助请查看完整文档。
