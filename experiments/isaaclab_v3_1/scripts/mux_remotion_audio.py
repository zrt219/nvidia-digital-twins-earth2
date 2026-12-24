"""Generate exact SAPI voiceover + A-major ambient chord pad and mux onto both Remotion MP4s."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "remotion_app" / "out"
TMP = ROOT / "remotion_app" / "_tmp_audio"


def _tts(text: str, wav_path: Path) -> None:
    safe = text.replace("'", "''")
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "$s.Rate = 0; "
        f"$s.SetOutputToWaveFile('{wav_path}'); "
        f"$s.Speak('{safe}'); "
        "$s.Dispose();"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)


def _mux_audio(mp4_path: Path, text: str, duration_s: float) -> None:
    shutil.rmtree(TMP, ignore_errors=True)
    TMP.mkdir(parents=True, exist_ok=True)
    wav_p = TMP / "vo.wav"
    out_p = TMP / "muxed.mp4"
    _tts(text, wav_p)

    # Mix voiceover + warm A-major chord pad
    subprocess.run([
        "ffmpeg", "-y",
        "-i", str(mp4_path),
        "-i", str(wav_p),
        "-f", "lavfi", "-t", f"{duration_s}", "-i", "sine=frequency=220:sample_rate=44100",
        "-f", "lavfi", "-t", f"{duration_s}", "-i", "sine=frequency=277.2:sample_rate=44100",
        "-f", "lavfi", "-t", f"{duration_s}", "-i", "sine=frequency=329.6:sample_rate=44100",
        "-filter_complex",
        "[1:a]volume=1.1[vo];[2:a]volume=0.025[c1];[3:a]volume=0.018[c2];[4:a]volume=0.016[c3];"
        "[vo][c1][c2][c3]amix=inputs=4:duration=longest:dropout_transition=2[aout]",
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
        "-t", f"{duration_s}",
        "-movflags", "+faststart",
        str(out_p),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    shutil.move(str(out_p), str(mp4_path))
    shutil.rmtree(TMP, ignore_errors=True)
    print(f"Muxed audio onto {mp4_path.name} ({mp4_path.stat().st_size} bytes)")


def main() -> None:
    vo_16x9 = (
        "Welcome to the data-driven IsaacLab v3.1.0 experiment suite, verified locally and inside Instabox box 255712. "
        "Experiment one compares Newton Steel, MJWarp, and OvPhysX at four thousand ninety-six environments, with Newton Steel leading throughput. "
        "Experiment two measures compiled versus eager M D P step latency at sixteen thousand three hundred eighty-four environments. "
        "Experiment three profiles OptiX RGB, foveated vision, standalone RTX lidar, and hydroelastic tactile sensors. "
        "Experiment four tracks RSL-RL PPO, RSL-RL SAC, and SuperMimic convergence at five hundred iterations. "
        "Experiment five runs a real symplectic Euler Bennu microgravity hopping simulation with Coulomb friction. "
        "Experiment six runs a real Leapfrog Kick-Drift-Kick cosmology N-body integrator measuring O of N squared scaling and energy drift."
    )
    _mux_audio(OUT / "isaaclab_explainer_16x9.mp4", vo_16x9, 48.0)

    vo_9x16 = (
        "IsaacLab v3.1.0 highlights: two point five times Newton Steel Franka throughput, "
        "up to thirteen times faster compiled M D P execution, "
        "and real Bennu microgravity plus cosmology Leapfrog N-body simulations."
    )
    _mux_audio(OUT / "isaaclab_reel_9x16.mp4", vo_9x16, 18.0)


if __name__ == "__main__":
    main()
