#!/usr/bin/node
/**
 * Return true when a year is a leap year.
 * A year is leap if it is divisible by 4, except century years,
 * which must also be divisible by 400.
 */
const assert = require('assert');

function isLeapYear (year) {
  return (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0;
}

assert.strictEqual(isLeapYear(1900), false);
assert.strictEqual(isLeapYear(2000), true);
assert.strictEqual(isLeapYear(2023), false);
assert.strictEqual(isLeapYear(2024), true);
assert.strictEqual(isLeapYear(2100), false);
assert.strictEqual(isLeapYear(2400), true);
console.log('bug3_fixed: all tests passed');
