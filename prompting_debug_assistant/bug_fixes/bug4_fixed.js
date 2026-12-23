#!/usr/bin/node
/**
 * Return the uppercase city of a user, or "UNKNOWN" if it is missing.
 */
const assert = require('assert');

function getUserCity (user) {
  return user.address ? user.address.city.toUpperCase() : 'UNKNOWN';
}

assert.strictEqual(getUserCity({ name: 'Ana', address: { city: 'san juan' } }), 'SAN JUAN');
assert.strictEqual(getUserCity({ name: 'Luis' }), 'UNKNOWN');
assert.strictEqual(getUserCity({ name: 'Marta', address: { city: 'ponce' } }), 'PONCE');
console.log('bug4_fixed: all tests passed');
