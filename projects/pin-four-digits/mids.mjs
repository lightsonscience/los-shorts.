const { SHOTS, TOTAL } = await import('./web/story.js?' + Date.now());
const extra = process.argv[2] === 'all';
console.log(SHOTS.map((s) => Math.round(s.a + s.n * 0.6)).join(','));
console.error(TOTAL, SHOTS.map((s) => `${s.id}:${s.a}-${s.b}`).join(' '));
