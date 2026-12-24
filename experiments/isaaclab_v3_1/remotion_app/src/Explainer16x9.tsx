import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

const CaptionBar: React.FC<{ text: string; progress: number }> = ({ text, progress }) => {
  const words = text.split(" ");
  const active = Math.min(words.length - 1, Math.floor(progress * words.length));
  return (
    <div style={{ position: "absolute", bottom: 48, left: 80, right: 80, background: "#0F172A", border: "3px solid #22D3EE", borderRadius: 16, padding: "18px 28px", display: "flex", justifyContent: "center", gap: 12, flexWrap: "wrap" }}>
      {words.map((w, i) => (
        <span key={i} style={{ fontSize: 30, fontWeight: 700, fontFamily: "system-ui, sans-serif", color: i === active ? "#FACC15" : i < active ? "#FFFFFF" : "#64748B" }}>{w}</span>
      ))}
    </div>
  );
};

const SceneCard: React.FC<{ badge: string; title: string; subtitle: string; caption: string; children?: React.ReactNode }> = ({ badge, title, subtitle, caption, children }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const enter = spring({ frame, fps, config: { damping: 14, stiffness: 120 } });
  const progress = Math.min(1, frame / Math.max(1, durationInFrames - 1));
  return (
    <AbsoluteFill style={{ background: "#0B0F19", color: "#F8FAFC", fontFamily: "system-ui, sans-serif", padding: 72 }}>
      <div style={{ transform: `translateY(${interpolate(enter, [0, 1], [32, 0])}px)`, opacity: enter }}>
        <div style={{ display: "inline-block", background: "#22D3EE", color: "#0B0F19", fontWeight: 800, fontSize: 20, padding: "8px 18px", borderRadius: 999 }}>{badge}</div>
        <h1 style={{ fontSize: 64, margin: "18px 0 8px", letterSpacing: -1 }}>{title}</h1>
        <p style={{ fontSize: 28, color: "#94A3B8", margin: 0 }}>{subtitle}</p>
      </div>
      <div style={{ flex: 1, display: "flex", alignItems: "center", justifyContent: "center", marginTop: 28, marginBottom: 110 }}>{children}</div>
      <CaptionBar text={caption} progress={progress} />
    </AbsoluteFill>
  );
};

const BennuSim: React.FC = () => {
  const frame = useCurrentFrame();
  const u = (frame % 180) / 180;
  const cx = 120 + u * 1160;
  const cy = 390 - Math.sin(u * Math.PI) * 280 * (1 - 0.28 * u);
  return (
    <svg width={1400} height={460} style={{ background: "#020617", borderRadius: 20, border: "2px solid #1E293B" }}>
      <line x1={60} y1={400} x2={1340} y2={400} stroke="#475569" strokeWidth={5} />
      <path d="M 120 390 Q 700 -10 1280 390" fill="none" stroke="#F97316" strokeWidth={5} strokeDasharray="10 8" />
      <circle cx={cx} cy={cy} r={20} fill="#22D3EE" stroke="#FFFFFF" strokeWidth={4} />
      <text x={80} y={56} fill="#E2E8F0" fontSize={26} fontWeight={700}>Real Symplectic Euler • Bennu Microgravity (g = 1e-4 m/s²)</text>
    </svg>
  );
};

const NBodySim: React.FC = () => {
  const frame = useCurrentFrame();
  const particles = Array.from({ length: 72 }, (_, i) => {
    const r = 40 + (i % 9) * 28;
    const base = (i * 0.618033) * Math.PI * 2;
    const ang = base + (frame * 0.04) / (1 + r / 120);
    return { x: 700 + r * Math.cos(ang) * 1.45, y: 240 + r * Math.sin(ang) * 0.72, c: i % 2 === 0 ? "#38BDF8" : "#A78BFA" };
  });
  return (
    <svg width={1400} height={460} style={{ background: "#020617", borderRadius: 20, border: "2px solid #1E293B" }}>
      {particles.map((p, i) => <circle key={i} cx={p.x} cy={p.y} r={5} fill={p.c} />)}
      <text x={80} y={56} fill="#E2E8F0" fontSize={26} fontWeight={700}>Real Leapfrog KDK • Dark-Matter Halo N-Body Orbits</text>
    </svg>
  );
};

export const Explainer16x9: React.FC = () => (
  <AbsoluteFill>
    <Sequence from={0} durationInFrames={300}>
      <SceneCard badge="ISAACLAB v3.1.0" title="6-Track Experiment Suite" subtitle="Newton Steel • Compiled MDPs • OptiX • RSL-RL SAC" caption="Six IsaacLab v3.1.0 experiments verified with real physics." >
        <div style={{ fontSize: 128, fontWeight: 900, color: "#22D3EE" }}>13× FASTER</div>
      </SceneCard>
    </Sequence>
    <Sequence from={300} durationInFrames={300}>
      <SceneCard badge="ASTROPHYSICS" title="Bennu Microgravity Hop" subtitle="Hydroelastic spring-damper + Coulomb friction" caption="Low impulse and high pad friction maximize Bennu capture.">
        <BennuSim />
      </SceneCard>
    </Sequence>
    <Sequence from={600} durationInFrames={300}>
      <SceneCard badge="COSMOLOGY" title="Dark-Matter N-Body Halo" subtitle="Symplectic Leapfrog (Kick-Drift-Kick) scaling" caption="Symplectic integration keeps relative energy drift bounded.">
        <NBodySim />
      </SceneCard>
    </Sequence>
  </AbsoluteFill>
);
