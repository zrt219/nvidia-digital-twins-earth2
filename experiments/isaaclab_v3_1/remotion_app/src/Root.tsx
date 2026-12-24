import React from "react";
import { Composition } from "remotion";
import { Explainer16x9 } from "./Explainer16x9";
import { Reel9x16 } from "./Reel9x16";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="IsaacLabExplainer16x9"
        component={Explainer16x9}
        durationInFrames={1620}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="IsaacLabReel9x16"
        component={Reel9x16}
        durationInFrames={540}
        fps={30}
        width={1080}
        height={1920}
      />
    </>
  );
};
