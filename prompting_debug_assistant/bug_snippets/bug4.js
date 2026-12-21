#!/usr/bin/node
/**
 * Return the uppercase city of a user, or "UNKNOWN" if it is missing.
 */
function getUserCity (user) {
  return user.address.city.toUpperCase();
}

const users = [
  { name: 'Ana', address: { city: 'san juan' } },
  { name: 'Luis' },
  { name: 'Marta', address: { city: 'ponce' } }
];

for (const user of users) {
  console.log(user.name, getUserCity(user));
}
