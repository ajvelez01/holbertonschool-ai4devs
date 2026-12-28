# Monolithic Architecture – EcoRide

EcoRide runs as one backend application with one database. Clients call the monolith, and the monolith calls external services for maps and payments.

## Clients
- **Mobile Apps (iOS and Android)**: riders and drivers book, track and pay for trips, with basic offline support.
- **Web Dashboard**: corporate clients, sustainability teams and platform administrators view reports and manage accounts.

## Backend Modules
- **Authentication Module**: manages login, sessions and role checks for riders, drivers, corporate users and administrators.
- **Driver and User Verification**: checks driver identity, licenses, EV certification and background checks.
- **Ride Matching Module**: pairs riders and drivers by route, schedule and sustainability score, with EV priority.
- **Carbon Calculation Module**: calculates the CO2 footprint of each trip option and stores it for reports.
- **Scheduling and Group Module**: handles recurring commute schedules and group ride coordination.
- **Payments Module**: processes fares and eco-incentives, and keeps payment data under PCI DSS rules.
- **Notification Module**: sends ride updates, schedule changes and payment receipts.
- **Reporting Module**: builds monthly eco-impact reports and the corporate savings dashboard.
- **Corporate Integration Module**: manages company accounts, employee lists and sustainability program links.

## Shared Infrastructure
- **Central Database**: stores users, trips, routes, payments, emissions and reports in one place.

## External Services
- **Maps Provider**: route calculation and GPS display, such as Google Maps or Mapbox.
- **Payment Processor**: card and wallet payments, such as Stripe or PayPal.

## Why a Monolith at First
- One deployment and one database keep development and operations simple for a small team.
- Modules share data through function calls, so trips and emissions stay consistent without distributed transactions.
- The main risk is scaling: all modules scale together, so the matching and GPS load can force scaling of reporting too. This risk is addressed in the comparison with microservices.
