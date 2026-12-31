import { useEffect, useRef, useState } from 'react';
import { AccessibilityInfo, Animated, AppState, Image, Platform, StyleSheet, useWindowDimensions, View } from 'react-native';
import * as Battery from 'expo-battery';
import { LinearGradient } from 'expo-linear-gradient';
import { useVideoPlayer, VideoView } from 'expo-video';
import Reanimated, { useAnimatedStyle, type SharedValue } from 'react-native-reanimated';
import { MOONS, POSTERS, VIDEOS } from './skyAssets';
import type { SkyScene } from './skyRules';
import { useSky } from './useSky';

function useCanMove() {
  // Unknown counts as calm, so a video never flashes up for someone who turned motion off.
  const [reduce, setReduce] = useState<boolean | null>(null);
  const [saving, setSaving] = useState(false);
  const [active, setActive] = useState(AppState.currentState === 'active');
  useEffect(() => {
    AccessibilityInfo.isReduceMotionEnabled().then(setReduce).catch(() => setReduce(false));
    const a = AccessibilityInfo.addEventListener('reduceMotionChanged', setReduce);
    Battery.isLowPowerModeEnabledAsync().then(setSaving).catch(() => {});
    const c = Platform.OS === 'web' ? null : Battery.addLowPowerModeListener(({ lowPowerMode }) => setSaving(lowPowerMode));
    const b = AppState.addEventListener('change', (s) => setActive(s === 'active'));
    return () => {
      a.remove();
      b.remove();
      c?.remove();
    };
  }, []);
  return { active, calm: reduce !== false || saving };
}

function Clip({ scene, play }: { scene: SkyScene; play: boolean }) {
  const [ready, setReady] = useState(false);
  const player = useVideoPlayer(VIDEOS[scene], (p) => {
    p.loop = true;
    p.muted = true;
    p.audioMixingMode = 'mixWithOthers'; // never touches music, live audio or the mic
    p.staysActiveInBackground = false;
    p.showNowPlayingNotification = false;
  });
  useEffect(() => {
    if (play) player.play();
    else player.pause();
  }, [play, player]);
  return (
    <VideoView
      player={player}
      style={[styles.fill, { opacity: ready ? 1 : 0 }]}
      contentFit="cover"
      nativeControls={false}
      allowsPictureInPicture={false}
      allowsVideoFrameAnalysis={false}
      surfaceType="textureView"
      onFirstFrameRender={() => setReady(true)}
    />
  );
}

function Layer({ scene, phase, south, play, still, fadeIn }: { scene: SkyScene; phase: number; south: boolean; play: boolean; still: boolean; fadeIn: boolean }) {
  const opacity = useRef(new Animated.Value(fadeIn ? 0 : 1)).current;
  const { width } = useWindowDimensions();
  useEffect(() => {
    Animated.timing(opacity, { toValue: 1, duration: 900, useNativeDriver: true }).start();
  }, [opacity]);
  const d = Math.min(width, 520) * 0.13;
  return (
    <Animated.View style={[StyleSheet.absoluteFill, { opacity }]}>
      <Image source={POSTERS[scene]} style={styles.fill} resizeMode="cover" fadeDuration={0} />
      {!still && <Clip scene={scene} play={play} />}
      {scene === 'moon' && (
        <Image
          source={MOONS[Math.floor(phase * MOONS.length) % MOONS.length]}
          style={{ position: 'absolute', left: '66%', top: '11%', width: d * 5, height: d * 5, marginLeft: -d * 2.5, marginTop: -d * 2.5, transform: [{ rotate: south ? '180deg' : '0deg' }] }}
        />
      )}
    </Animated.View>
  );
}

type Props = {
  /** false while another screen is in front: the video pauses. */
  focused?: boolean;
  /** Photo only, no video (the short opening screen). */
  still?: boolean;
  /** Extra darkness over the picture so text stays readable. */
  dim?: number;
  scrollY?: SharedValue<number>;
};
const DRIFT = 28;

/** Real city video that matches the person's own time of day, weather and moon. */
export function LiveSky({ focused = true, still = false, dim = 0.2, scrollY }: Props) {
  const { scene, phase, south } = useSky();
  const { active, calm } = useCanMove();
  const [shown, setShown] = useState<SkyScene[]>([scene]);
  useEffect(() => {
    setShown((s) => (s[s.length - 1] === scene ? s : [s[s.length - 1], scene]));
    const t = setTimeout(() => setShown([scene]), 1200);
    return () => clearTimeout(t);
  }, [scene]);
  const drift = useAnimatedStyle(() => ({
    transform: [{ translateY: scrollY ? -Math.min(Math.max(scrollY.value, 0) * 0.06, DRIFT) : 0 }],
  }));
  return (
    <View style={[StyleSheet.absoluteFill, styles.box]} pointerEvents="none" accessibilityElementsHidden importantForAccessibility="no-hide-descendants">
      <Reanimated.View style={[styles.drift, drift]}>
        {shown.map((s, i) => (
          <Layer key={s} scene={s} phase={phase} south={south} play={focused && active} still={still || calm} fadeIn={i > 0} />
        ))}
      </Reanimated.View>
      <View style={[StyleSheet.absoluteFill, { backgroundColor: `rgba(6,7,20,${dim})` }]} />
      <LinearGradient colors={['rgba(6,7,20,0.5)', 'rgba(6,7,20,0.1)', 'rgba(6,7,20,0)', 'rgba(6,7,20,0.2)']} locations={[0, 0.26, 0.4, 1]} style={StyleSheet.absoluteFill} />
    </View>
  );
}

const styles = StyleSheet.create({
  box: { overflow: 'hidden', backgroundColor: '#060714' },
  drift: { position: 'absolute', left: 0, right: 0, top: 0, bottom: -DRIFT },
  fill: { position: 'absolute', width: '100%', height: '100%' },
});
