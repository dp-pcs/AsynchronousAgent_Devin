// Extremely simplified SM-2-ish scheduling
export function scheduleNextReview(daysSinceLast: number, quality: number): number {
  // Fixed: correctly increases the interval when quality is high
  const factor = Math.max(1.1, 1.3 + quality); // now increases with quality
  return Math.max(1, daysSinceLast * factor);
}
