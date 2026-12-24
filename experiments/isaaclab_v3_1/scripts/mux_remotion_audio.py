"""Synthesize per-scene slowed SAPI TTS voiceover synced to exact Remotion scene timestamps."""
from __future__ import annotations

import shutil
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "remotion_app" / "out"
TMP = ROOT / "remotion_app" / "_tmp_sync"


def _wav_duration(wav_path: Path) -> float:
    with wave.open(str(wav_path), "rb") as w:
        return w.getnframes() / float(w.getframerate())


def _tts(text: str, wav_path: Path, rate: int = -1) -> None:
    safe = text.replace("'", "''")
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$s.Rate = {rate}; "
        f"$s.SetOutputToWaveFile('{wav_path}'); "
        f"$s.Speak('{safe}'); "
        "$s.Dispose();"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)


def _sync_mux(mp4_path: Path, cues: list[tuple[float, str]], total_s: float) -> None:
    shutil.rmtree(TMP, ignore_errors=True)
    TMP.mkdir(parents=True, exist_ok=True)
    out_p = TMP / "synced.mp4"

    inputs = ["-i", str(mp4_path)]
    filter_parts = []
    mix_labels = []

    print(f"Checking cue timings for {mp4_path.name} (total={total_s:.2f}s, rate=-1):")
    for i, (start_s, text) in enumerate(cues):
        wav_p = TMP / f"cue_{i:02d}.wav"
        _tts(text, wav_p, rate=-1)
        dur_s = _wav_duration(wav_p)
        end_s = start_s + dur_s
        next_s = cues[i + 1][0] if i + 1 < len(cues) else total_s
        gap_s = next_s - end_s
        status = "ok" if gap_s >= 0.0 else "OVERLAP"
        print(
            f"  cue {i:02d}: start={start_s:5.2f}s dur={dur_s:5.3f}s "
            f"end={end_s:6.3f}s next={next_s:5.2f}s gap={gap_s:+6.3f}s [{status}] | {text}"
        )
        if gap_s < 0.0:
            raise ValueError(
                f"Audio overlap detected in {mp4_path.name} cue {i:02d}: "
                f"end={end_s:.3f}s > next={next_s:.2f}s (overlap={-gap_s:.3f}s)"
            )
        inputs += ["-i", str(wav_p)]
        delay_ms = int(round(start_s * 1000))
        in_idx = i + 1
        filter_parts.append(f"[{in_idx}:a]adelay={delay_ms}|{delay_ms},volume=1.15[c{i}]")
        mix_labels.append(f"[c{i}]")

    # Gentle A-major chord bed across full video
    bed_idx = len(cues) + 1
    inputs += [
        "-f", "lavfi", "-t", f"{total_s}", "-i", "sine=frequency=220:sample_rate=44100",
        "-f", "lavfi", "-t", f"{total_s}", "-i", "sine=frequency=277.2:sample_rate=44100",
        "-f", "lavfi", "-t", f"{total_s}", "-i", "sine=frequency=329.6:sample_rate=44100",
    ]
    filter_parts.append(f"[{bed_idx}:a]volume=0.020[b0]")
    filter_parts.append(f"[{bed_idx+1}:a]volume=0.015[b1]")
    filter_parts.append(f"[{bed_idx+2}:a]volume=0.012[b2]")
    all_labels = mix_labels + ["[b0]", "[b1]", "[b2]"]
    filter_parts.append(
        f"{''.join(all_labels)}amix=inputs={len(all_labels)}:duration=longest:dropout_transition=2:normalize=0[aout]"
    )

    subprocess.run([
        "ffmpeg", "-y",
        *inputs,
        "-filter_complex", ";".join(filter_parts),
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
        "-t", f"{total_s}",
        "-movflags", "+faststart",
        str(out_p),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    shutil.move(str(out_p), str(mp4_path))
    shutil.rmtree(TMP, ignore_errors=True)
    print(f"Synced {mp4_path.name} ({mp4_path.stat().st_size} bytes, {len(cues)} cues, rate=-1)")


def main() -> None:
    # Exact 9 scenes x 6.0s each = 54.0s (180 frames/scene @ 30fps)
    cues_16x9 = [
        (0.2, "IsaacLab v3.1.0, six-track experiment suite."),
        (6.2, "Verified locally and inside Instuhbox."),
        (12.2, "Experiment one: Newton Steel leads at 4K envs."),
        (18.2, "Experiment two: compiled MDPs slash step latency."),
        (24.2, "Experiment three: OptiX, lidar, and tactile sensors."),
        (30.2, "Experiment four: RSL-RL SAC reaches highest return."),
        (36.2, "Experiment five: real Bennu microgravity hopping simulation."),
        (42.2, "Experiment six: real Leapfrog N-body energy drift."),
        (48.2, "All six tracks verified and pushed to GitHub."),
    ]
    _sync_mux(OUT / "isaaclab_explainer_16x9.mp4", cues_16x9, 54.0)

    # Exact 3 scenes x 6.0s each = 18.0s (180 frames/scene @ 30fps)
    cues_9x16 = [
        (0.2, "Two point five times Newton Steel Franka throughput."),
        (6.2, "Up to thirteen times faster compiled MDPs."),
        (12.2, "Real Bennu microgravity plus Leapfrog N-body."),
    ]
    _sync_mux(OUT / "isaaclab_reel_9x16.mp4", cues_9x16, 18.0)


if __name__ == "__main__":
    main()
