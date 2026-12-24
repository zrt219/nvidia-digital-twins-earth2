import React from "react";
import { AbsoluteFill, Sequence, spring, useCurrentFrame, useVideoConfig } from "remotion";

const ReelSlide: React.FC<{ stat: string; label: string; accent: string }> = ({ stat, label, accent }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 140 } });
  return (
    <AbsoluteFill style={{ background: "#0B0F19", color: "#FFFFFF", fontFamily: "system-ui, sans-serif", alignItems: "center", justifyContent: "center", padding: 80 }}>
      <div style={{ fontSize: 30, letterSpacing: 4, color: "#94A3B8", marginBottom: 24 }}>ISAACLAB v3.1.0</div>
      <div style={{ fontSize: 148, fontWeight: 900, color: accent, transform: `scale(${pop})` }}>{stat}</div>
      <div style={{ fontSize: 42, fontWeight: 700, marginTop: 24, textAlign: "center" }}>{label}</div>
      <div style={{ position: "absolute", bottom: 140, fontSize: 26, color: "#F97316", fontWeight: 700 }}>feat/isaaclab-v3.1-experiments</div>
    </AbsoluteFill>
  );
};

export const Reel9x16: React.FC = () => (
  <AbsoluteFill>
    <Sequence from={0} durationInFrames={180}><ReelSlide stat="2.5×" label="Newton Steel Franka Throughput" accent="#22D3EE" /></Sequence>
    <Sequence from={180} durationInFrames={180}><ReelSlide stat="13×" label="Compiled MDP Step Speedup" accent="#4ADE80" /></Sequence>
    <Sequence from={360} durationInFrames={180}><ReelSlide stat="1e-4" label="Bennu Gravity (m/s²) + N-Body KDK" accent="#A78BFA" /></Sequence>
  </AbsoluteFill>
);
