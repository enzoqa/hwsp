// Draw on the freshly composited frame. Use film time so cuts and seeks are stable.
export function drawOpeningQuestion(ctx, seconds, lines, {
  end = 5.75,
  fade = 0.4,
  fontFamily = '"PingFang SC", "Noto Sans CJK SC", sans-serif',
} = {}) {
  if (seconds < 0 || seconds >= end) return;
  if (!Array.isArray(lines) || lines.length < 1 || lines.length > 2 ||
      lines.some(line => typeof line !== 'string' || !line.trim() || /[\r\n]/.test(line))) {
    throw new TypeError('Supply one or two short lines for the opening question.');
  }

  const { width, height } = ctx.canvas;
  const unit = Math.min(width / 1080, height / 1920);
  const opacity = fade > 0 ? Math.min(1, (end - seconds) / Math.min(fade, end)) : 1;
  ctx.save();
  try {
    ctx.resetTransform();
    ctx.globalAlpha = opacity * opacity * (3 - 2 * opacity);
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.lineJoin = 'round';
    ctx.strokeStyle = '#12161c';
    const firstY = height * 0.095;
    lines.forEach((line, i) => {
      const size = (i ? 92 : 84) * unit;
      ctx.font = `900 ${size}px ${fontFamily}`;
      const fit = Math.min(1, (width * 0.82) / ctx.measureText(line).width);
      if (size * fit < 60 * unit) {
        throw new RangeError('Shorten or rebreak the question for phone readability.');
      }
      ctx.font = `900 ${size * fit}px ${fontFamily}`;
      ctx.lineWidth = 0.18 * size * fit;
      ctx.fillStyle = i ? '#ffda57' : '#fff';
      const y = firstY + i * 110 * unit;
      ctx.strokeText(line, width / 2, y);
      ctx.fillText(line, width / 2, y);
    });
  } finally {
    ctx.restore();
  }
}
