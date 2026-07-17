#!/usr/bin/env python3
"""
AI Manga Video Generator - Main Entry Point
"""

import argparse
import sys
import logging
from pathlib import Path
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(
        description='🎬 AI Manga Video Generator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='Examples:\n  python main.py --prompt "A brave knight rescues a princess"'
    )
    
    parser.add_argument(
        '--prompt', '-p',
        type=str,
        required=True,
        help='Creative prompt for the manga video'
    )
    
    parser.add_argument(
        '--quality', '-q',
        choices=['low', 'medium', 'high'],
        default='medium',
        help='Output quality (default: medium)'
    )
    
    parser.add_argument(
        '--duration', '-d',
        type=int,
        default=60,
        help='Video duration in seconds (default: 60)'
    )
    
    parser.add_argument(
        '--style', '-s',
        choices=['anime', 'manga', 'comic'],
        default='anime',
        help='Art style (default: anime)'
    )
    
    parser.add_argument(
        '--fps',
        type=int,
        default=24,
        help='Frames per second (default: 24)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        default=None,
        help='Output file path'
    )
    
    parser.add_argument(
        '--use_fp16',
        action='store_true',
        help='Use mixed precision'
    )
    
    args = parser.parse_args()
    
    print(r"""
    ╔═══════════════════════════════════════════════╗
    ║   🎬 AI Manga Video Generator v1.0            ║
    ║      High Quality • Local • Free              ║
    ╚═══════════════════════════════════════════════╝
    """)
    
    if len(args.prompt) < 10:
        logger.error("❌ Prompt must be at least 10 characters long")
        return 1
    
    output_dir = Path("./output")
    output_dir.mkdir(exist_ok=True)
    
    if args.output is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        args.output = output_dir / f"manga_{timestamp}.mp4"
    else:
        args.output = Path(args.output)
    
    logger.info(f"\n🎬 Configuration")
    logger.info(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    logger.info(f"📝 Prompt: {args.prompt}")
    logger.info(f"🎨 Style: {args.style}")
    logger.info(f"⚙️  Quality: {args.quality}")
    logger.info(f"⏱️  Duration: {args.duration}s")
    logger.info(f"🎬 FPS: {args.fps}")
    logger.info(f"💾 Output: {args.output}")
    logger.info(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
    
    logger.info("✅ Configuration validated")
    logger.info(f"✅ Output directory ready: {output_dir}")
    logger.info(f"\n🚀 Ready to generate! Follow the setup instructions in docs/INSTALLATION.md\n")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
