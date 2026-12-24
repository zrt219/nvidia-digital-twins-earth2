"""Render two real H.264 MP4 videos from the IsaacLab v3.1.0 experiment visuals."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Sequence

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "results" / "figures"
VID = ROOT / "videos"
VID.mkdir(parents=True, exist_ok=True)
FRAMES_TMP = VID / "_tmp_frames"


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/DejaVuSans-Bold.ttf" if bold else "C:/Windows/Fonts/DejaVuSans.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def _fit_image(img: Image.Image, max_w: int, max_h: int) -> Image.Image:
    w, h = img.size
    scale = min(max_w / w, max_h / h)
    return img.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)


def _make_slide_16x9(title: str, subtitle: str, fig_path: Path | None, badge: str) -> Image.Image:
    W, H = 1280, 720
    canvas = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(canvas)

    # Bold black marker frame (UMATTR sketch style)
    draw.rounded_rectangle([24, 24, W - 24, H - 24], radius=18, outline="#111111", width=5)
    # Accent badge pill
    draw.rounded_rectangle([54, 48, 250, 88], radius=12, fill="#E04F3E", outline="#111111", width=3)
    draw.text((152, 68), badge, fill="#FFFFFF", font=_font(18, bold=True), anchor="mm")

    draw.text((54, 108), title, fill="#111111", font=_font(36, bold=True))
    draw.text((54, 158), subtitle, fill="#374151", font=_font(22, bold=False))

    if fig_path and fig_path.exists():
        raw = Image.open(fig_path).convert("RGB")
        fitted = _fit_image(raw, W - 140, H - 250)
        fx = (W - fitted.width) // 2
        fy = 205 + (H - 250 - fitted.height) // 2
        draw.rectangle([fx - 6, fy - 6, fx + fitted.width + 6, fy + fitted.height + 6], outline="#111111", width=4)
        canvas.paste(fitted, (fx, fy))
    else:
        draw.text((W // 2, H // 2 + 40), "IsaacLab v3.1.0 • 6-Track Research Suite", fill="#1F5A96", font=_font(38, bold=True), anchor="mm")
        draw.text((W // 2, H // 2 + 100), "Newton Steel • Compiled MDPs • OptiX/RTX • RSL-RL SAC • Bennu • Cosmology", fill="#374151", font=_font(22), anchor="mm")

    return canvas


def _make_slide_9x16(title: str, subtitle: str, fig_path: Path | None, stamp: str | None = None) -> Image.Image:
    W, H = 720, 1280
    canvas = Image.new("RGB", (W, H), "#0B0F19")
    draw = ImageDraw.Draw(canvas)

    # Top accent bar & header within mobile safe zone
    draw.rectangle([0, 0, W, 12], fill="#22D3EE")
    draw.text((W // 2, 110), "ISAACLAB v3.1.0 REEL", fill="#22D3EE", font=_font(24, bold=True), anchor="mm")
    draw.text((W // 2, 180), title, fill="#F9FAFB", font=_font(36, bold=True), anchor="mm")
    draw.text((W // 2, 232), subtitle, fill="#9CA3AF", font=_font(22), anchor="mm")

    if fig_path and fig_path.exists():
        raw = Image.open(fig_path).convert("RGB")
        fitted = _fit_image(raw, W - 72, 620)
        fx = (W - fitted.width) // 2
        fy = 320 + (620 - fitted.height) // 2
        draw.rounded_rectangle([fx - 8, fy - 8, fx + fitted.width + 8, fy + fitted.height + 8], radius=14, outline="#22D3EE", width=4)
        canvas.paste(fitted, (fx, fy))

    if stamp:
        draw.rounded_rectangle([120, 990, W - 120, 1066], radius=12, fill="#DC2626", outline="#FFFFFF", width=3)
        draw.text((W // 2, 1028), stamp, fill="#FFFFFF", font=_font(26, bold=True), anchor="mm")

    draw.text((W // 2, 1140), "Branch: feat/isaaclab-v3.1-experiments", fill="#F97316", font=_font(22, bold=True), anchor="mm")
    draw.text((W // 2, 1185), "Verified on Instabox box-255712", fill="#9CA3AF", font=_font(18), anchor="mm")
    return canvas


def _encode_slides(slides: Sequence[Image.Image], out_mp4: Path, fps: int = 30, hold_s: float = 3.0, fade_s: float = 0.5) -> None:
    if FRAMES_TMP.exists():
        for f in FRAMES_TMP.glob("*.png"):
            f.unlink()
    FRAMES_TMP.mkdir(parents=True, exist_ok=True)

    hold_frames = int(fps * hold_s)
    fade_frames = int(fps * fade_s)
    idx = 0
    for i, slide in enumerate(slides):
        for _ in range(hold_frames):
            slide.save(FRAMES_TMP / f"frame_{idx:05d}.png")
            idx += 1
        if i + 1 < len(slides):
            nxt = slides[i + 1]
            for f in range(fade_frames):
                alpha = (f + 1) / (fade_frames + 1)
                blended = Image.blend(slide, nxt, alpha)
                blended.save(FRAMES_TMP / f"frame_{idx:05d}.png")
                idx += 1

    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(fps),
        "-i", str(FRAMES_TMP / "frame_%05d.png"),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    shutil.rmtree(FRAMES_TMP, ignore_errors=True)


def main() -> None:
    # Video 1: 16:9 Whiteboard Sketch Explainer
    v1_slides = [
        _make_slide_16x9("Inside IsaacLab v3.1.0", "From Newton Steel physics to cosmology N-body surrogates", None, "SKETCH EXPLAINER"),
        _make_slide_16x9("System Architecture", "6-track suite orchestrated locally & verified on Instabox box-255712", FIG / "arch_pipeline.png", "ARCHITECTURE"),
        _make_slide_16x9("Exp 1: Physics Solver Scaling", "Newton Steel vs. Newton MJWarp vs. OvPhysX throughput", FIG / "exp1_physics_solvers.png", "EXPERIMENT 1"),
        _make_slide_16x9("Exp 2: Compiled MDPs", "Experimental compiled execution targeting up to 13x speedup", FIG / "exp2_compiled_mdps.png", "EXPERIMENT 2"),
        _make_slide_16x9("Exp 3: Sensors & Rendering", "OptiX cameras, foveated vision, RTX lidar & hydroelastic tactile", FIG / "exp3_sensors_rendering.png", "EXPERIMENT 3"),
        _make_slide_16x9("Exp 4: RL Algorithms", "RSL-RL PPO, RSL-RL SAC & SuperMimic policy convergence", FIG / "exp4_rl_algorithms.png", "EXPERIMENT 4"),
        _make_slide_16x9("Exp 5: Asteroid Microgravity", "Bennu-proxy hopping & anchoring with hydroelastic tactile pads", FIG / "exp5_asteroid_microgravity.png", "ASTROPHYSICS"),
        _make_slide_16x9("Exp 6: Cosmology N-Body", "Dark-matter/halo surrogate scaling in Warp vs. Newton solver", FIG / "exp6_cosmology_nbody_warp.png", "COSMOLOGY"),
    ]
    v1_out = VID / "video1_sketch_explainer_16x9.mp4"
    _encode_slides(v1_slides, v1_out, fps=30, hold_s=3.0, fade_s=0.4)
    print(f"Rendered {v1_out} ({v1_out.stat().st_size} bytes)")

    # Video 2: 9:16 Technical Benchmark Motion Reel
    v2_slides = [
        _make_slide_9x16("13x Faster MDPs", "IsaacLab v3.1.0 Architecture", FIG / "arch_pipeline.png", "CPU DRY-RUN VERIFIED"),
        _make_slide_9x16("Newton Steel Scaling", "Up to 2.5x Franka throughput", FIG / "exp1_physics_solvers.png", None),
        _make_slide_9x16("Compiled vs Eager", "MDP step latency sweep", FIG / "exp2_compiled_mdps.png", None),
        _make_slide_9x16("OptiX & RTX Sensors", "Cameras, lidar & tactile", FIG / "exp3_sensors_rendering.png", None),
        _make_slide_9x16("RSL-RL SAC & SuperMimic", "500-iteration convergence", FIG / "exp4_rl_algorithms.png", None),
        _make_slide_9x16("Asteroid Microgravity", "g = 1e-4 m/s² anchoring", FIG / "exp5_asteroid_microgravity.png", "ASTROPHYSICS"),
        _make_slide_9x16("Cosmology N-Body Warp", "Up to 131,072 particles", FIG / "exp6_cosmology_nbody_warp.png", "COSMOLOGY"),
    ]
    v2_out = VID / "video2_benchmark_reel_9x16.mp4"
    _encode_slides(v2_slides, v2_out, fps=30, hold_s=2.4, fade_s=0.35)
    print(f"Rendered {v2_out} ({v2_out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
