# Microservices Architecture – EcoRide

EcoRide is split into small services. Each service owns its own database, and clients reach them through one API Gateway. Services talk to each other through REST calls for direct requests and through the Event Queue for background work.

## Entry Points
- **Mobile Apps and Web Dashboard**: the two clients. They never call a service directly.
- **API Gateway**: routes each request to the right service, checks the token, and applies rate limits.

## Services
- **Auth Service**: manages login, sessions and tokens. Owns the Auth DB.
- **Verification Service**: checks driver identity, licenses, EV certification and background checks. Owns the Verification DB.
- **Matching Service**: pairs riders and drivers by route, schedule and sustainability score. Asks the Location Service for positions and the Carbon Service for trip emissions. Owns the Matching DB.
- **Location Service**: receives GPS updates from drivers and riders, and stores the latest position of each vehicle.
- **Carbon Service**: calculates the CO2 footprint of each trip option and publishes the result to the Event Queue. Owns the Carbon DB.
- **Scheduling Service**: manages recurring commutes and group rides, and asks the Matching Service to refresh pairs when a schedule changes. Owns the Scheduling DB.
- **Payment Service**: charges fares through the Payment Processor, stores only payment references, and publishes payment events. Owns the Payment DB.
- **Notification Service**: sends ride updates, schedule changes and receipts. It reads events from the Event Queue, so it does not block other services.
- **Reporting Service**: builds monthly eco-impact reports and the corporate savings dashboard from events. Owns the Reporting DB.
- **Corporate Service**: manages company accounts, employee lists and sustainability program links. Owns the Corporate DB.

## Shared Infrastructure
- **Event Queue**: carries events such as trip completed or payment received. Services publish and subscribe, so a slow service does not slow the others.

## External Services
- **Maps Provider**: route calculation, called by the Matching Service.
- **Payment Processor**: card and wallet charges, called by the Payment Service.

## Main Interactions
1. A rider searches for a ride. The gateway sends it to the Matching Service, which asks the Location Service and the Carbon Service.
2. A completed trip publishes an event. The Reporting Service and the Notification Service both consume it.
3. A payment request goes from the Payment Service to the Payment Processor, and the result is published as an event.

## Trade-offs
- Each service can scale on its own. Matching and Location can scale during peak hours without scaling Reporting.
- Data is spread across databases, so a trip and its payment are consistent only after events are processed. This is eventual consistency, and it needs retry logic and compensation when a payment fails.
- More services mean more deployments, monitoring and network calls than the monolith.
