import { test } from 'node:test';
import assert from 'node:assert/strict';

import { buildWing, generatedAt } from '../emit-wing.mjs';

function argumentManifests(byId) {
  return (id) => {
    const argument = byId[id];
    if (argument === undefined) throw new Error(`unexpected read of ${id}`);
    return { registry: { argument } };
  };
}

// Astra lane B, F5: a zero-work public build must still emit a valid snapshot.
test('emits a valid empty snapshot when membership is empty', () => {
  const wing = buildWing([{ id: 'aeschylus', works: [] }], () => {
    throw new Error('unexpected read');
  });
  assert.deepEqual(wing.memberships, []);
  assert.deepEqual(wing.featured, []);
  assert.ok(!wing.paths || wing.paths.length === 0);
});

test('includes a featured work only when it is a member', () => {
  const wing = buildWing(
    [{ id: 'sophocles', works: ['oedipus-tyrannus'] }],
    argumentManifests({ 'oedipus-tyrannus': 'OT blurb' }),
  );
  assert.deepEqual(
    wing.featured.map((item) => item.work),
    ['oedipus-tyrannus'],
  );
  assert.ok(!wing.paths || wing.paths.length === 0);
});

test('includes Oresteia stops only for member plays', () => {
  const wing = buildWing(
    [{ id: 'aeschylus', works: ['agamemnon', 'eumenides'] }],
    argumentManifests({ agamemnon: 'Ag blurb', eumenides: 'Eu blurb' }),
  );
  assert.equal(wing.paths.length, 1);
  assert.deepEqual(
    wing.paths[0].stops.map((stop) => stop.work),
    ['agamemnon', 'eumenides'],
  );
});

// The release step rebuilds a deploy with the data version live names and
// holds every data file to live's bytes, so the stamp must come from that
// version and not from the clock (deploy/2026-12-25 failed on this file).
test('the stamp is the data version\'s day, whenever the build runs', () => {
  const day = generatedAt('6dec918-2026-12-23', new Date('2026-12-25T18:30:58.351Z'));
  assert.equal(day, '2026-12-23T00:00:00.000Z');
  assert.equal(generatedAt('6dec918-2026-12-23', new Date('2027-01-02T00:00:00Z')), day);
});

test('with no dated data version the stamp is the clock', () => {
  const now = new Date('2026-12-25T18:30:58.351Z');
  for (const version of [undefined, '', 'dev', '6dec918-2026-13-45']) {
    assert.equal(generatedAt(version, now), '2026-12-25T18:30:58.351Z');
  }
});
