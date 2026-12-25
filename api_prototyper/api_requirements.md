# API Requirements – Inventory API

## Domain
E-commerce inventory management: product catalog, stock control, and stock reports for an online store.

## Target Users
- Developers: manage product catalog and stock from their systems.
- Analysts: generate stock and movement reports.
- Administrators: approve sensitive changes and manage API users.

## Core Operations
1. Create product (POST /products)
2. Get product by ID (GET /products/{id})
3. Update product (PUT /products/{id})
4. Deactivate product (DELETE /products/{id}, soft delete)
5. Search products with filters and pagination (GET /products)
6. Update product stock (PATCH /products/{id}/stock)
7. Get stock movement history (GET /products/{id}/stock-movements)
8. Record stock entry (POST /stock-movements with type "in")
9. Record stock exit (POST /stock-movements with type "out")
10. Get low-stock products (GET /reports/low-stock)
11. Generate inventory value report (GET /reports/inventory-value)
12. Authenticate user and obtain JWT token (POST /auth/login)

## Data Rules
- SKU must be unique across the catalog.
- Price must be greater than 0.
- Stock cannot be negative.
- Name is required, between 2 and 200 characters.
- Category is required and must exist in the category catalog.
- Each stock movement must specify type (in/out), quantity greater than 0, and reason.
- A stock exit cannot leave inventory negative.
- Deactivated products do not appear in public searches but keep their history.
- User emails must be unique and valid.

## Non-Functional
- p95 response time < 200 ms for product lookup and search.
- JWT authentication; tokens expire after 1 hour.
- Only the administrator role can create, edit, or deactivate products.
- Rate limit of 100 requests per IP every 15 minutes.
- Pagination required on list endpoints, with a maximum of 100 items per page.
- Error responses use a consistent JSON format (code, message, details).
- Target availability of 99.9%.
- All write operations are logged.
