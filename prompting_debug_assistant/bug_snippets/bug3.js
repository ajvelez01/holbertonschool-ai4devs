#!/usr/bin/node
/**
 * Return true when a year is a leap year.
 * A year is leap if it is divisible by 4, except century years,
 * which must also be divisible by 400.
 */
function isLeapYear (year) {
  return year % 4 === 0 && year % 100 !== 0 || year % 400;
}

const years = [1900, 2000, 2023, 2024];
for (const year of years) {
  console.log(year, isLeapYear(year));
}
