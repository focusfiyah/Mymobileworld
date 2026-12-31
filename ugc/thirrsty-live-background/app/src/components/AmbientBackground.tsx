import { useFocusEffect } from "expo-router";
import React, { useCallback, useState } from "react";
import { StyleSheet, View } from "react-native";
import { makeMutable, type SharedValue } from "react-native-reanimated";

import type { TimeOfDay } from "@/src/lib/timeOfDay";
import { LiveSky } from "@/src/sky/LiveSky";

// Scroll position for screens with a plain list (Home passes its own).
export const bgScroll = { discover: makeMutable(0), profile: makeMutable(0) };

// SKY1: real city video behind every main screen. It follows the person's own
// time of day, weather and moon, and pauses while another screen is in front.
export function AmbientBackground({ scrollY }: { force?: TimeOfDay; scrollY?: SharedValue<number> } = {}) {
  const [active, setActive] = useState(true);
  useFocusEffect(
    useCallback(() => {
      setActive(true);
      return () => setActive(false);
    }, []),
  );
  return (
    <View style={StyleSheet.absoluteFill} pointerEvents="none" testID="ambient-bg-city">
      <LiveSky focused={active} scrollY={scrollY} />
    </View>
  );
}
