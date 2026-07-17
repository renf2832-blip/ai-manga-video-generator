# 🐛 故障排除

## 常见问题

### Q: GPU不被识别
A: 
```bash
nvidia-smi  # 检查GPU
echo $CUDA_HOME  # 检查CUDA路径
pip install torch --upgrade  # 重装PyTorch
```

### Q: Ollama连接失败
A:
```bash
curl http://localhost:11434/api/tags  # 检查服务
killall ollama  # 重启服务
ollama serve
```

### Q: Stable Diffusion WebUI无响应
A:
```bash
# 确保启动时使用 --api 参数
bash webui.sh --api

# 检查是否运行
curl http://localhost:7860/api/sd-models
```

### Q: 显存不足
A:
```bash
# 启用混合精度
python main.py --prompt "..." --use_fp16

# 或编辑config/default.yaml，减少steps和图像尺寸
```

## 性能优化

### 加快生成速度
- 减少图像生成步数 (steps: 15)
- 使用更快的采样器 (Euler a)
- 启用混合精度 (use_fp16: true)

### 提高质量
- 增加生成步数 (steps: 50)
- 使用高质量采样器 (DPM++ 2M Karras)
- 提高指导强度 (guidance_scale: 8-10)

更多帮助，请提交Issue或查看完整文档。
