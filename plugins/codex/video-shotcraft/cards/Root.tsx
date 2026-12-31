// Auto-generated Remotion Root — resolves all 150 styles via STYLE_REGISTRY.
import React from 'react';
import { Composition } from 'remotion';
import { ShotcraftAdapter, type ShotcraftAdapterProps } from './ShotcraftAdapter';
import { STYLE_REGISTRY } from './style-registry';

export const ShotcraftRoot: React.FC = () => {
  return (
    <Composition
      id="ShotcraftClip"
      component={ShotcraftAdapter as React.FC<Record<string, unknown>>}
      durationInFrames={150}
      fps={30}
      width={1920}
      height={1080}
      defaultProps={{ styleKey: 'brand-ink-open' } as Record<string, unknown>}
      calculateMetadata={({ props }: { props: Record<string, unknown> }) => {
        const typedProps = props as ShotcraftAdapterProps;
        const entry = STYLE_REGISTRY[typedProps.styleKey];
        const fps = Number(props.fps ?? 30);
        const width = Number(props.width ?? 1920);
        const height = Number(props.height ?? 1080);
        const durationInFrames = Number(props.durationInFrames ?? entry?.defaultDuration ?? 150);
        return { fps, width, height, durationInFrames, props };
      }}
    />
  );
};
