import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import test from 'node:test';
import { boundEvidence } from './evidence-binding.ts';
import { currentSnapshot, evidenceUrl, hasLatencyEvidence, snapshotByVersion } from './snapshots.ts';

const historical = JSON.parse(fs.readFileSync(new URL('./archive/v0-6-0-latency-auxiliary-evidence.json', import.meta.url), 'utf8'));
const identity = (value: typeof historical) => ({ release: value.latency_release, revision: value.evidence_ref, schema: value.schema_version });
const registry = { 'v0.6.0': { evidenceRef: historical.evidence_ref, evidence: historical } };

test('registered historical bundle resolves without fallback for absent releases', () => {
  assert.equal(boundEvidence('v0.6.0', registry, identity), historical);
  assert.throws(() => boundEvidence('v0.7.1', registry, identity), /no registered evidence/);
});

test('each registered bundle uses its own immutable revision', () => {
  const cold = JSON.parse(fs.readFileSync(new URL('./archive/v0-6-0-latency-evidence.json', import.meta.url), 'utf8'));
  const coldRegistry = { 'v0.6.0': { evidenceRef: cold.evidence_ref, evidence: cold } };
  const coldIdentity = (value: typeof cold) => ({ release: value.release, revision: value.evidence_ref, schema: value.schema_version });
  assert.notEqual(cold.evidence_ref, historical.evidence_ref);
  assert.equal(boundEvidence('v0.6.0', coldRegistry, coldIdentity), cold);
  assert.throws(() => boundEvidence('v0.6.0', { 'v0.6.0': { evidenceRef: historical.evidence_ref, evidence: cold } }, coldIdentity), /immutable binding/);
});

test('release, revision and schema drift fail closed', () => {
  for (const changes of [{latency_release: 'v0.7.1'}, {evidence_ref: '0'.repeat(40)}, {schema_version: 2}]) {
    assert.throws(() => boundEvidence('v0.6.0', { 'v0.6.0': { ...registry['v0.6.0'], evidence: {...historical, ...changes} } }, identity), /immutable binding/);
  }
  assert.throws(() => boundEvidence('v0.6.0', { 'v0.6.0': { evidenceRef: 'main', evidence: {...historical, evidence_ref: 'main'} } }, identity), /immutable binding/);
});

test('v0.7.0 archive binds the published release rather than its development tag tree', () => {
  const archived = fs.readFileSync(new URL('./archive/v0-7-0-results.json', import.meta.url));
  const results = JSON.parse(archived.toString('utf8'));
  assert.equal(results.benchmark.release, 'v0.7.0');
  assert.equal(results.claim.scope, 'release');
  assert.equal(results.benchmark.revision, '0a4d8b66c1e458b10e2c6196d0e4f9622f4c8ef5');
  assert.equal(results.benchmark.dirty, false);
  assert.equal(results.manifest.path, 'reports/freeze.json');
  assert.equal(results.manifest.sha256, 'c543ae4ebd11ed6f3495f4461b5b4bd7c84d0874997f1b62044e9df62817b28b');
  // SHA-256 of git show 61300f47de7affa651fbd4a125ca6b894b29ce71:results/results.json.
  // The tag predates this manifest commit and still contains development results.
  // Keep the expected digest independent of the working tree and shallow CI history.
  assert.equal(createHash('sha256').update(archived).digest('hex'), '2de0ea1726072d98e134e9b48bc3fdcd07184c286d3259cfe6ea8f2b4b82075b');
});


test('the final freeze uses current release validation rather than historical transition', () => {
  const workflow = fs.readFileSync(new URL('../../../.github/workflows/ci.yml', import.meta.url), 'utf8');
  assert.equal(workflow.includes('TEMPORARY v0.7.1 evidence transition'), false);
  assert.ok(workflow.includes('scripts/check-release-v090-results.py'));
});

test('v0.7.1 fresh latency binds its own manifest and actual warm batch sizes', () => {
  const read = (path: string) => JSON.parse(fs.readFileSync(new URL(path, import.meta.url), 'utf8'));
  const cold = read('./archive/v0-7-1-latency-evidence.json');
  const aux = read('./archive/v0-7-1-latency-auxiliary-evidence.json');
  assert.equal(cold.manifest_sha256, 'f5416cded5891c92418d23ec5e2c638eb73f86695255cd5ea5f818b10f6c9e1d');
  assert.equal(cold.release, 'v0.7.1');
  assert.equal(cold.evidence_ref, '2007f15d687e0081c948e55bba39c952d248ee0f');
  assert.equal(aux.evidence_ref, cold.evidence_ref);
  assert.equal(Object.keys(cold.timings).length, 2725);
  assert.equal(Object.keys(cold.environments).length, 82);
  assert.equal(Object.keys(aux.artifacts).length, 22);
  const warm = aux.artifacts['reports/raw/warm-latency/semgrep-java-kernel/warm-latency.json'];
  assert.equal(warm.runs.length, 2);
  for (const run of warm.runs) assert.deepEqual(run.batches.map((b: any) => b.k), [1, 2, 4, 8, 12]);
  assert.equal(Object.keys(aux.artifacts).some((p) => p.includes('superseded')), false);
});

test('v0.8.0 fresh latency binds its own manifest and actual warm batch sizes', () => {
  const read = (path: string) => JSON.parse(fs.readFileSync(new URL(path, import.meta.url), 'utf8'));
  const cold = read('./archive/v0-8-0-latency-evidence.json');
  const aux = read('./archive/v0-8-0-latency-auxiliary-evidence.json');
  const manifest = fs.readFileSync(new URL('../../../reports/releases/v0.8.0/freeze.json', import.meta.url));
  assert.equal(cold.manifest_sha256, createHash('sha256').update(manifest).digest('hex'));
  assert.equal(cold.release, 'v0.8.0');
  assert.equal(cold.evidence_ref, '80d4f01bb189d530849f9ceb5d775680fcedfb52');
  assert.equal(aux.evidence_ref, cold.evidence_ref);
  assert.equal(Object.keys(cold.timings).length, 3157);
  assert.equal(Object.keys(cold.environments).length, 82);
  assert.equal(Object.keys(aux.artifacts).length, 22);
  const warm = aux.artifacts['reports/raw/warm-latency/semgrep-java-kernel/warm-latency.json'];
  assert.equal(warm.runs.length, 2);
  for (const run of warm.runs) assert.deepEqual(run.batches.map((b: any) => b.k), [1, 2, 4, 8, 12]);
});


test('v0.9.0 timing archives retain recorder paths and the exact release binding', () => {
  const read = (path: string) => JSON.parse(fs.readFileSync(new URL(path, import.meta.url), 'utf8'));
  const cold = read('./archive/v0-9-0-latency-evidence.json');
  const aux = read('./archive/v0-9-0-latency-auxiliary-evidence.json');
  const manifest = fs.readFileSync(new URL('../../../reports/releases/v0.9.0/freeze.json', import.meta.url));
  assert.equal(cold.manifest_sha256, createHash('sha256').update(manifest).digest('hex'));
  assert.equal(cold.release, 'v0.9.0');
  assert.equal(aux.evidence_ref, cold.evidence_ref);
  assert.equal(cold.benchmark_revision, JSON.parse(manifest.toString()).benchmark.revision);
  assert.ok(Object.keys(cold.timings).length > 0);
  for (const [path, artifact] of Object.entries(aux.artifacts)) {
    assert.ok(path.startsWith('reports/releases/v0.9.0/execution-v1/resume-20261007-05/completion-evidence/controls/'));
    assert.deepEqual(artifact, read('../../../' + path));
  }
});


test('v0.9.2 archived model binds its own release revision without latency evidence', () => {
  const archived = snapshotByVersion('v0.9.0');
  const v092 = snapshotByVersion('v0.9.2');
  assert.equal(v092.current, false);
  const v092Freeze = fs.readFileSync(new URL('../../../reports/releases/v0.9.2/freeze.json', import.meta.url));
  assert.equal(v092.results.manifest.sha256, createHash('sha256').update(v092Freeze).digest('hex'));
  assert.equal(v092.publicationRef, 'v0.9.2');
  assert.equal(v092.results.benchmark.release, 'v0.9.2');
  assert.ok(evidenceUrl(v092, v092.results.manifest.path).includes('/blob/v0.9.2/'));
  assert.ok(evidenceUrl(v092, 'docs/releases/v0.9.2-case-variation.md').includes('/blob/v0.9.2/'));
  assert.equal(v092.evidenceRef, v092.results.benchmark.revision);
  assert.equal(hasLatencyEvidence(v092), false);
  const codeqlNative = v092.results.scorecards
    .filter((card) => card.adapter.tool === 'codeql' && card.model_profile === 'tool-native')
    .flatMap((card) => card.languages.flatMap((language) =>
      language.score_tiers.flatMap((tier) => tier.cases.map((result) => ({
        language: language.language,
        classification: result.classification,
      }))),
    ));
  const nativeRunnerErrors = codeqlNative.filter((result) => result.classification === 'runner-error');
  assert.equal(nativeRunnerErrors.length, 36);
  assert.deepEqual(
    Object.fromEntries(['java', 'javascript', 'python'].map((language) => [
      language,
      nativeRunnerErrors.filter((result) => result.language === language).length,
    ])),
    { java: 12, javascript: 12, python: 12 },
  );
  assert.equal(archived.current, false);
  assert.equal(archived.results.benchmark.release, 'v0.9.0');
  assert.equal(archived.evidenceRef, archived.results.benchmark.revision);
  const archivedFreeze = fs.readFileSync(new URL('../../../reports/releases/v0.9.0/freeze.json', import.meta.url));
  assert.equal(archived.results.manifest.sha256, createHash('sha256').update(archivedFreeze).digest('hex'));
  assert.equal(hasLatencyEvidence(archived), true);
});

for (const [version, slug, freezePath] of [
  ['v0.10.1', 'v0-10-1', 'reports/freeze.json'],
  ['v0.10.0', 'v0-10-0', 'reports/releases/v0.10.0/freeze.json'],
]) {
  test(`${version} binds its own release, freeze and raw evidence`, () => {
    const snapshot = snapshotByVersion(version);
    const freeze = fs.readFileSync(new URL(`../../../${freezePath}`, import.meta.url));
    assert.equal(snapshot.current, version === 'v0.10.1');
    assert.equal(snapshot.publicationRef, version);
    assert.equal(snapshot.results.benchmark.release, version);
    assert.equal(snapshot.evidenceRef, snapshot.results.benchmark.revision);
    assert.equal(snapshot.results.manifest.sha256, createHash('sha256').update(freeze).digest('hex'));
    assert.equal(hasLatencyEvidence(snapshot), version === 'v0.10.1');
    const raw = `reports/releases/${version}/publication-v1/capture/raw/`;
    assert.equal(evidenceUrl(snapshot, `${raw}a/b c/raw.json`), `/evidence/${slug}/a/b%20c/raw.json`);
    assert.ok(evidenceUrl(snapshot, `${raw}../escape.json`).startsWith('https://github.com/'));
  });
}

test('v0.10.1 cold latency binds its freeze and leaves out what A41 excludes', () => {
  const read = (path: string) => JSON.parse(fs.readFileSync(new URL(path, import.meta.url), 'utf8'));
  const cold = read('./archive/v0-10-1-latency-evidence.json');
  const { folders } = read('../../../reports/releases/v0.10.1/latency-01/exclusions.json');
  const { results } = snapshotByVersion('v0.10.1');
  assert.equal(cold.release, 'v0.10.1');
  assert.equal(cold.manifest_sha256, results.manifest.sha256);
  assert.equal(cold.evidence_ref, results.benchmark.revision);
  assert.equal(Object.keys(cold.timings).length, 3316);
  assert.deepEqual(Object.keys(cold.excluded), Object.keys(folders));
  for (const [folder, entry] of Object.entries<any>(folders)) {
    assert.deepEqual(cold.excluded[folder], { timed: entry.timed, excluded: entry.excluded.length });
    // More than half affected leaves out the whole run; otherwise only the affected cases go.
    assert.equal(entry.excluded.length, 2 * entry.affected > entry.timed ? entry.timed : entry.affected);
    for (const path of entry.excluded) assert.equal(cold.timings[path], undefined);
  }
});

test('v0.10.1 is the current snapshot', () => {
  assert.equal(currentSnapshot.version, 'v0.10.1');
});

test('v0.9.2 raw capture routes encode adapter and filename path segments', () => {
  const current = snapshotByVersion('v0.9.2');
  const raw = 'reports/releases/v0.9.2/publication-v1/capture/raw/adapter with spaces/report#1.json';
  assert.equal(evidenceUrl(current, raw), '/evidence/v0-9-2/adapter%20with%20spaces/report%231.json');
  assert.ok(evidenceUrl(current, 'reports/raw/legacy-report.json').startsWith('https://github.com/BrokkAi/dataflowbench/blob/'));
  assert.ok(evidenceUrl(current, 'reports/releases/v0.9.2/publication-v1/capture/raw/../escape.json').startsWith('https://github.com/BrokkAi/dataflowbench/blob/'));
});
