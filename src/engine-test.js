// Engine smoke tests — run:  node src/engine-test.js
require('./itrans-engine.js');

const conv = new global.ItransConverter();

const tests = [
  // [input, output column (3 Devanagari / 4 IAST / 5 Roman), expected]
  ['raama', 3, 'राम'],
  ['saMskRRita', 3, 'संस्कृत'],
  ['vidyA', 3, 'विद्या'],
  ['kSa', 3, 'क्ष्'],
  ['GYaana', 3, 'ज्ञान'],
  ['SRI', 3, 'श्री'],
  ['AUM', 3, 'ॐ'],
  ['|', 3, '।'],
  ['.a', 3, 'ऽ'],
  ['raama ## hello world', 3, 'राम  hello world'],
  ['raama', 4, 'rāma'],
  ['saMskRRita', 4, 'saṃskṛta'],
  ['GYaana', 4, 'jñāna'],
  ['raama', 5, 'raama'],
];

let failed = 0;
for (const [input, col, expected] of tests) {
  const got = conv.convert(input, { output: col });
  const ok = got === expected;
  if (!ok) failed++;
  console.log((ok ? 'PASS' : 'FAIL') + '  ' + input + ' -> ' + got +
              (ok ? '' : '   (expected ' + expected + ')'));
}
if (failed) {
  process.exitCode = 1;
  console.log(failed + ' test(s) failed');
} else {
  console.log('all ' + tests.length + ' engine tests passed');
}
