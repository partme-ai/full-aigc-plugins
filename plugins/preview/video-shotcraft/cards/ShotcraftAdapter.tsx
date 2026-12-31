import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { ClipCard } from './lib/ClipCard';
import { STYLE_REGISTRY } from './style-registry';

export type ShotcraftThemeTokens = {
  background?: string;
  ink?: string;
  accentColor?: string;
  fontFamily?: string;
};

export type ShotcraftAdapterProps = {
  styleKey: string;
  title?: string;
  subtitle?: string;
  accentColor?: string;
  backgroundColor?: string;
  mediaPath?: string;
  mediaKind?: 'image' | 'video';
  caption?: string;
  loopVideo?: boolean;
  loopDurationInFrames?: number;
  themeTokens?: ShotcraftThemeTokens;
  Component?: React.ComponentType<Record<string, unknown>>;
};

export const ShotcraftAdapter: React.FC<ShotcraftAdapterProps> = ({
  styleKey,
  title,
  subtitle,
  accentColor,
  backgroundColor,
  mediaPath,
  mediaKind,
  caption,
  loopVideo,
  loopDurationInFrames,
  themeTokens,
  Component: ExplicitComponent,
}) => {
  const Component = ExplicitComponent ?? STYLE_REGISTRY[styleKey]?.Component;
  const bg = backgroundColor ?? themeTokens?.background;
  const accent = accentColor ?? themeTokens?.accentColor;
  const font = themeTokens?.fontFamily;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: bg,
        fontFamily: font,
        ['--shotcraft-accent' as string]: accent,
      }}
    >
      {mediaKind === 'video' && mediaPath ? (
        <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center' }}>
          <ClipCard
            src={mediaPath}
            caption={caption ?? title}
            size={760}
            loopDurationInFrames={loopVideo ? (loopDurationInFrames ?? 60) : undefined}
          />
        </AbsoluteFill>
      ) : Component ? (
        <Component />
      ) : mediaPath ? (
        <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center' }}>
          <Img src={staticFile(mediaPath)} style={{ width: '100%', height: '100%', objectFit: 'contain' }} />
        </AbsoluteFill>
      ) : null}

      {title || subtitle ? (
        <div
          style={{
            position: 'absolute',
            left: 72,
            right: 72,
            bottom: 56,
            display: 'flex',
            flexDirection: 'column',
            gap: 6,
            pointerEvents: 'none',
            textShadow: '0 2px 18px rgba(0,0,0,0.45)',
          }}
        >
          {title ? (
            <div style={{ fontSize: 42, fontWeight: 700, color: themeTokens?.ink ?? '#ffffff' }}>{title}</div>
          ) : null}
          {subtitle ? (
            <div style={{ fontSize: 22, color: accent ?? 'rgba(255,255,255,0.85)' }}>{subtitle}</div>
          ) : null}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
