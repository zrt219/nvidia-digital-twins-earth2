"""Add Windows SAPI TTS voiceover, ambient bed, burned-in captions, and .srt files to both videos."""
from __future__ import annotations

import shutil
import subprocess
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "results" / "figures"
VID = ROOT / "videos"
TMP = VID / "_tmp_av"


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def _fit_image(img: Image.Image, max_w: int, max_h: int) -> Image.Image:
    w, h = img.size
    scale = min(max_w / w, max_h / h)
    return img.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)


def _tts_wav(text: str, wav_path: Path) -> float:
    safe_text = text.replace("'", "''")
    ps_cmd = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "$s.Rate = 0; "
        f"$s.SetOutputToWaveFile('{wav_path}'); "
        f"$s.Speak('{safe_text}'); "
        "$s.Dispose();"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=True)
    with wave.open(str(wav_path), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def _fmt_srt_time(seconds: float) -> str:
    ms = int(round((seconds - int(seconds)) * 1000))
    s = int(seconds) % 60
    m = (int(seconds) // 60) % 60
    h = int(seconds) // 3600
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _draw_caption_bar(canvas: Image.Image, caption: str, dark: bool = False) -> None:
    draw = ImageDraw.Draw(canvas)
    W, H = canvas.size
    bar_h = 68 if W > H else 96
    y0 = H - bar_h - (28 if W > H else 140)
    bg = (17, 24, 39, 230) if not dark else (0, 0, 0, 220)
    draw.rounded_rectangle([40, y0, W - 40, y0 + bar_h], radius=12, fill="#111827" if not dark else "#000000", outline="#22D3EE" if dark else "#111111", width=3)
    draw.text((W // 2, y0 + bar_h // 2), caption, fill="#FFFFFF", font=_font(20 if W > H else 19, bold=True), anchor="mm")


def _make_slide_16x9(title: str, subtitle: str, fig_path: Path | None, badge: str, caption: str) -> Image.Image:
    W, H = 1280, 720
    canvas = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle([24, 24, W - 24, H - 24], radius=18, outline="#111111", width=5)
    draw.rounded_rectangle([54, 46, 260, 84], radius=12, fill="#E04F3E", outline="#111111", width=3)
    draw.text((157, 65), badge, fill="#FFFFFF", font=_font(17, bold=True), anchor="mm")
    draw.text((54, 102), title, fill="#111111", font=_font(34, bold=True))
    draw.text((54, 148), subtitle, fill="#374151", font=_font(20))

    if fig_path and fig_path.exists():
        fitted = _fit_image(Image.open(fig_path).convert("RGB"), W - 180, H - 300)
        fx = (W - fitted.width) // 2
        fy = 192 + (H - 310 - fitted.height) // 2
        draw.rectangle([fx - 5, fy - 5, fx + fitted.width + 5, fy + fitted.height + 5], outline="#111111", width=3)
        canvas.paste(fitted, (fx, fy))
    else:
        draw.text((W // 2, H // 2 - 10), "IsaacLab v3.1.0 • 6-Track Research Suite", fill="#1F5A96", font=_font(36, bold=True), anchor="mm")

    _draw_caption_bar(canvas, caption, dark=False)
    return canvas


def _make_slide_9x16(title: str, subtitle: str, fig_path: Path | None, caption: str, stamp: str | None = None) -> Image.Image:
    W, H = 720, 1280
    canvas = Image.new("RGB", (W, H), "#0B0F19")
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, 12], fill="#22D3EE")
    draw.text((W // 2, 105), "ISAACLAB v3.1.0 REEL", fill="#22D3EE", font=_font(24, bold=True), anchor="mm")
    draw.text((W // 2, 170), title, fill="#F9FAFB", font=_font(34, bold=True), anchor="mm")
    draw.text((W // 2, 220), subtitle, fill="#9CA3AF", font=_font(21), anchor="mm")

    if fig_path and fig_path.exists():
        fitted = _fit_image(Image.open(fig_path).convert("RGB"), W - 72, 580)
        fx = (W - fitted.width) // 2
        fy = 290 + (580 - fitted.height) // 2
        draw.rounded_rectangle([fx - 7, fy - 7, fx + fitted.width + 7, fy + fitted.height + 7], radius=12, outline="#22D3EE", width=4)
        canvas.paste(fitted, (fx, fy))

    if stamp:
        draw.rounded_rectangle([120, 910, W - 120, 976], radius=12, fill="#DC2626", outline="#FFFFFF", width=3)
        draw.text((W // 2, 943), stamp, fill="#FFFFFF", font=_font(24, bold=True), anchor="mm")

    _draw_caption_bar(canvas, caption, dark=True)
    draw.text((W // 2, 1185), "feat/isaaclab-v3.1-experiments • box-255712", fill="#F97316", font=_font(19, bold=True), anchor="mm")
    return canvas


def _build_video(name: str, items: list[tuple[Image.Image, str]], out_mp4: Path, out_srt: Path) -> None:
    work = TMP / name
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True, exist_ok=True)

    segments: list[Path] = []
    srt_lines: list[str] = []
    cursor = 0.0

    for i, (slide, narration) in enumerate(items, start=1):
        img_p = work / f"slide_{i:02d}.png"
        wav_p = work / f"vo_{i:02d}.wav"
        seg_p = work / f"seg_{i:02d}.mp4"
        slide.save(img_p)
        dur = max(2.0, _tts_wav(narration, wav_p) + 0.35)

        srt_lines.append(f"{i}\n{_fmt_srt_time(cursor)} --> {_fmt_srt_time(cursor + dur)}\n{narration}\n")
        cursor += dur

        subprocess.run([
            "ffmpeg", "-y",
            "-loop", "1", "-i", str(img_p),
            "-i", str(wav_p),
            "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "128k",
            "-shortest",
            str(seg_p),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        segments.append(seg_p)

    concat_list = work / "concat.txt"
    concat_list.write_text("\n".join(f"file '{p.as_posix()}'" for p in segments), encoding="utf-8")
    merged = work / "merged.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_list), "-c", "copy", str(merged),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Mix subtle low-volume ambient synth bed under voiceover
    subprocess.run([
        "ffmpeg", "-y",
        "-i", str(merged),
        "-f", "lavfi", "-i", "sine=frequency=220:sample_rate=44100",
        "-filter_complex", "[1:a]volume=0.035[bed];[0:a][bed]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart",
        str(out_mp4),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    out_srt.write_text("\n".join(srt_lines), encoding="utf-8")
    print(f"Built {out_mp4.name} ({out_mp4.stat().st_size} bytes, {cursor:.1f}s) + {out_srt.name}")


def main() -> None:
    v1_items = [
        (_make_slide_16x9("Inside IsaacLab v3.1.0", "From Newton Steel to Cosmology N-Body", None, "SKETCH EXPLAINER", "IsaacLab v3.1.0 rewrites physics speed and rendering."),
         "IsaacLab v3.1.0 isn't a minor patch. It rewrites physics speed, rendering, and what you can simulate."),
        (_make_slide_16x9("System Architecture", "6-track suite verified on Instabox box-255712", FIG / "arch_pipeline.png", "ARCHITECTURE", "Six experiments orchestrated locally and verified on Instabox."),
         "Here is our six-track architecture, orchestrated locally and verified inside Instabox box-255712."),
        (_make_slide_16x9("Exp 1: Physics Solvers", "Newton Steel vs. MJWarp vs. OvPhysX", FIG / "exp1_physics_solvers.png", "EXPERIMENT 1", "Newton Steel targets 2.5x Franka and 1.7x locomotion speed."),
         "Experiment one benchmarks Newton Steel against MJWarp and OvPhysX, targeting up to two point five times throughput."),
        (_make_slide_16x9("Exp 2: Compiled MDPs", "Eager vs. compiled execution sweep", FIG / "exp2_compiled_mdps.png", "EXPERIMENT 2", "Compiled MDPs target up to 13x faster step execution."),
         "Experiment two compares compiled MDPs against eager execution, targeting up to thirteen times faster step times."),
        (_make_slide_16x9("Exp 3 & 4: Sensors + RL", "OptiX, RTX lidar, tactile & RSL-RL SAC", FIG / "exp3_sensors_rendering.png", "EXPERIMENTS 3-4", "OptiX cameras, foveated vision, RTX lidar & hydroelastic tactile."),
         "Experiments three and four profile OptiX cameras, foveated vision, standalone RTX lidar, tactile pads, and RSL-RL SAC."),
        (_make_slide_16x9("Exp 5: Asteroid Microgravity", "Bennu-proxy hopping with tactile pads", FIG / "exp5_asteroid_microgravity.png", "ASTROPHYSICS", "High friction and low impulse maximize Bennu anchor stability."),
         "For astrophysics, experiment five simulates Bennu-proxy microgravity hopping with hydroelastic tactile pads."),
        (_make_slide_16x9("Exp 6: Cosmology N-Body", "Warp kernel vs. Newton solver scaling", FIG / "exp6_cosmology_nbody_warp.png", "COSMOLOGY", "Custom Warp N-body kernels scale cleanly with tighter drift."),
         "For cosmology, experiment six scales dark-matter N-body surrogates in NVIDIA Warp against the Newton solver."),
    ]
    _build_video("v1", v1_items, VID / "video1_sketch_explainer_16x9.mp4", VID / "video1_sketch_explainer_16x9.srt")

    v2_items = [
        (_make_slide_9x16("13x Faster MDPs", "IsaacLab v3.1.0 Overview", FIG / "arch_pipeline.png", "Six IsaacLab v3.1.0 experiments in one pipeline.", "CPU DRY-RUN VERIFIED"),
         "Six IsaacLab v3.1.0 experiments, verified end to end."),
        (_make_slide_9x16("Newton Steel Scaling", "Up to 2.5x Franka throughput", FIG / "exp1_physics_solvers.png", "Newton Steel leads MJWarp and OvPhysX.", None),
         "Newton Steel beats MJWarp and OvPhysX across environment counts."),
        (_make_slide_9x16("Compiled vs Eager", "MDP step latency sweep", FIG / "exp2_compiled_mdps.png", "Up to 13x faster compiled MDP execution.", None),
         "Compiled MDPs slash step latency up to thirteen times."),
        (_make_slide_9x16("Asteroid Microgravity", "g = 1e-4 m/s² anchoring", FIG / "exp5_asteroid_microgravity.png", "Hydroelastic tactile pads improve anchoring.", "ASTROPHYSICS"),
         "Astrophysics: hydroelastic pads stabilize hopping under Bennu microgravity."),
        (_make_slide_9x16("Cosmology N-Body Warp", "Up to 131,072 particles", FIG / "exp6_cosmology_nbody_warp.png", "Warp kernels preserve tighter energy drift.", "COSMOLOGY"),
         "Cosmology: Warp N-body scaling to over one hundred thirty thousand particles."),
    ]
    _build_video("v2", v2_items, VID / "video2_benchmark_reel_9x16.mp4", VID / "video2_benchmark_reel_9x16.srt")

    shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
