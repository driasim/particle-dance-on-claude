#!/usr/bin/env python3
"""GestureFlow launcher script.
Run this file to start the application.
"""
from __future__ import annotations

import argparse
import os
import sys

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from main import main


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="GestureFlow - Hand-Controlled ASMR Particle Simulator"
    )
    parser.add_argument("--width", type=int, default=1280, help="Window width")
    parser.add_argument("--height", type=int, default=720, help="Window height")
    return parser.parse_args()


def cli_main() -> None:
    args = parse_args()
    if hasattr(args, "width") and args.width:
        os.environ["GESTUREFLOW_WIDTH"] = str(args.width)
    if hasattr(args, "height") and args.height:
        os.environ["GESTUREFLOW_HEIGHT"] = str(args.height)
    if hasattr(args, "fps") and args.fps:
        os.environ["GESTUREFLOW_FPS"] = str(args.fps)
    if hasattr(args, "no_sound") and args.no_sound:
        os.environ["GESTUREFLOW_NO_SOUND"] = "1"
    if hasattr(args, "particle_count") and args.particle_count:
        os.environ["GESTUREFLOW_PARTICLE_COUNT"] = str(args.particle_count)
    if hasattr(args, "mode") and args.mode:
        os.environ["GESTUREFLOW_MODE"] = args.mode
    if hasattr(args, "no_camera") and args.no_camera:
        os.environ["GESTUREFLOW_NO_CAMERA"] = "1"
    if hasattr(args, "debug") and args.debug:
        os.environ["GESTUREFLOW_DEBUG"] = "1"
    if hasattr(args, "fullscreen") and args.fullscreen:
        os.environ["GESTUREFLOW_FULLSCREEN"] = "1"
    if hasattr(args, "version") and args.version:
        print("GestureFlow v1.0.0")
        sys.exit(0)
    main()


if __name__ == "__main__":
    cli_main()
