# Project Context — AI Real Estate App

## Project Overview
Building a Dubai-first, multi-country-capable AI real estate rental platform.

## Technology Stack
- Backend: Django + Django REST Framework
- Database: PostgreSQL (migration pending)
- Frontend: Flutter
- AI: Python-based AI integration
- Deployment: Production hosting

## Existing Backend

### Models
- Property
- PropertyImage

### Implemented Features
- Property CRUD APIs
- Property image upload
- Nested property images
- Public property viewing
- Authenticated property creation and modification
- Property ownership permissions
- Price filtering
- Search and ordering
- Pagination
- Basic image validation

### API Routes
- `/listing/listings/`
- `/listing/listings/<id>/`
- `/listing/images/`
- `/listing/images/<id>/`

## Technical Decisions
- Dubai is the initial target market.
- Architecture should support multiple countries.
- Property discovery remains public.
- Only authenticated owners can modify their properties.
- PostgreSQL will replace SQLite.
- Flutter will be the frontend.
- AI integration follows core application development.

## Known Improvements
- Git and `.gitignore`
- Environment variables and secret management
- PostgreSQL migration
- Database constraints and indexing
- Structured location models
- ORM query optimisation
- Improved image validation and storage
- Authentication and API security
- Expanded automated tests
- Logging and API documentation
- Production deployment

**Note:** Identified improvements are not yet implemented.