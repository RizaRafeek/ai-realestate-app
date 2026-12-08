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

----------------------------------------------------------------------------------------


# Day 3 — Project Context: Serializers and Validation

## Scope

This file records only the serializer-related implementation and decisions made on Day 3. It is not a complete project history.

## Files and implementation reviewed

### `PropertySerializer`

- Uses `ModelSerializer`.
- Exposes an explicit list of property fields.
- `id` and `agent` are read-only.
- Includes related property images through a nested, read-only `images` field.
- Field-level validation is implemented for:
  - `price_per_year`: must be greater than zero.
  - `bedroom_count`: cannot be negative.
  - `bathroom_count`: may be `None`; otherwise must be greater than zero.
  - `area_sqft`: may be `None`; otherwise must be greater than zero.

### `PropertyImageSerializer`

- Uses `ModelSerializer`.
- Exposes `id`, `image`, and `property`.
- `id` is read-only.
- Image validation rejects files larger than 5 MB.
- Accepted content types: JPEG, PNG, and WebP.

## API field decisions

- Property `id`: read-only.
- Property `agent`: read-only; assigned by the backend rather than trusted from client input.
- Property fields intended for listing details: writable unless otherwise specified.
- Nested `images`: read-only in the property serializer; image uploads use the image endpoint.
- Image `property`: writable in the image serializer so an uploaded image can be associated with a property.

## Verification reported

Manual API testing was reported for:

- Invalid price, bedroom, bathroom, and area values.
- Missing required fields.
- Optional fields such as bathroom count, area, furnishing status, and property type.
- Image size and content-type validation.

These are reported manual checks, not a claim that automated regression tests have been added.

## Deferred / not completed on Day 3

- Automated regression tests for serializer validation are deferred to the programme's testing phase.
- No custom `create()` or `update()` method was required for the current serializer behaviour.

-----------------------------------------------------------------------------------

# Project Context — AI Real Estate App

## Project Goal
Build a Dubai-first rental platform with a multi-country-capable architecture.

## Tech Stack
- Backend: Python, Django, Django REST Framework.
- Database: SQLite (development).
- Filtering: django-filter.
- Frontend: Flutter / Dart (planned).
- AI integration: Planned.

## Implemented Backend
- Property and PropertyImage models.
- Property CRUD using ModelViewSet.
- Image upload endpoint.
- Public property viewing.
- Authentication and ownership permissions.
- Server-side agent assignment.
- Serializer validation.
- Nested property images.
- Search, filtering, ordering and pagination.
- Media serving in development.

## Architecture Decisions
- ModelViewSet for standard CRUD operations.
- Router for automatic endpoint generation.
- `has_permission()` for endpoint-level access.
- `has_object_permission()` for existing-object ownership checks.
- `perform_create()` for creation-time ownership validation and agent assignment.

## Current Progress
- Day 1: Project audit — Completed.
- Day 2: Models and ORM — Completed.
- Day 3: Serializers and validation — Completed.
- Day 4: Views, ViewSets and API design — Completed (learning/review).

## Known Pending Work
- Automated regression tests.
- PostgreSQL migration.
- Environment variables and secret management.
- Authentication and security review.
- Image validation improvements.
- Image file cleanup strategy.
- Database constraints and indexing.
- Flutter integration.
- AI integration.
- Deployment and documentation.

**Important:** Do not mark features as tested or completed without evidence.

----------------------------------------------------------------------------

# Project Context — Day 5

## Authentication
- Django built-in authentication system.
- DRF default authentication classes:
  - SessionAuthentication
  - BasicAuthentication
- No explicit `DEFAULT_AUTHENTICATION_CLASSES` configured.
- Django sessions and authentication middleware enabled.

## Permissions
- `UserPermissions` protects Property operations.
- `PropertyImagePermissions` protects image operations.
- Property ownership assigned through `request.user`.
- Image uploads validate Property ownership in `perform_create()`.

## Verified Behaviour
- Public property GET access.
- Owner can update their own property.
- Non-owner receives 403 when updating or deleting another user's property.
- Non-owner cannot upload images to another user's property.
- Owner can upload images to their own property.

## Testing Notes
- Manual Postman tests performed.
- Unauthenticated access testing skipped.
- Automated regression tests remain pending.
- No backend code changes confirmed during Day 5.

----------------------------------------------------------------------------------

# Project Context

## Backend — Current Implementation

### Filtering
- `PropertyFilter` with `DjangoFilterBackend`.
- Filters: `property_type`, `min_price`, `max_price`.

### Search
- DRF `SearchFilter`.
- Fields: `title`, `description`, `location`.

### Ordering
- DRF `OrderingFilter`.
- Fields: `price_per_year`, `area_sqft`, `bedroom_count`.

### Pagination
- `PageNumberPagination`.
- `page_size = 2`.

### Verification
- Filtering, search, ordering and pagination manually tested.
- Combined filters tested successfully.
- Two-bedroom apartment under AED 60,000 query verified.
- Automated regression tests pending.

---------------------------------------------------------------------------------------

# Day 7 Update — Backend Testing

## Backend Testing Status

The Django backend currently has 17 automated tests.

All 17 tests passed in the latest full test run.

### Verified Functionality

**Property API**
- Public property listing.
- Public single-property retrieval.
- Authenticated property creation.
- Owner-only property updates.
- Owner-only property deletion.
- Protection against cross-agent modifications.

**Validation**
- Negative property prices rejected.
- Missing required title rejected.
- Oversized images rejected.
- Unsupported image MIME types rejected.

**Image Management**
- Valid image upload by property owner.
- Unauthorized image upload rejected.
- Image ownership restrictions verified.

**Filtering and Pagination**
- Property-type filtering tested.
- Pagination tested.
- Property listing query count verified at 3 queries.

## Current Test Environment

- Django 5.2.19
- Django REST Framework
- SQLite
- Python automated tests using `APITestCase`
- Pillow for image generation in tests

## Known Considerations

- The image upload view currently performs an ownership check before saving.
- Explicitly passing the ownership-checked property object to `serializer.save(property=property)` was suggested but has not been confirmed as implemented.
- MIME type validation alone does not guarantee that uploaded files are genuine images.
- Physical image file cleanup and production image storage still need review.

## Current Project Milestone

**Week 1 — Backend Development: Completed**

The backend has implemented and tested its core property management, permissions, filtering, pagination and image validation functionality.

Next milestone: Flutter application development, following the agreed 30-day master plan.
----------------------------------------------------------------------------------------

# Project Context

## Project
AI Real Estate Rental App

## Frontend
- Framework: Flutter
- Language: Dart
- Flutter version: 3.47.9
- Dart version: 3.13.7

## Project Structure
- `real_estate_rental_api/` – Django REST API backend
- `real_estate_rental_app/` – Flutter frontend

## Current Flutter Implementation

### `main.dart`
- `main()` is the application entry point.
- `runApp()` attaches the root widget to the Flutter framework.
- `RentalApp` is the root widget.
- `MaterialApp` configures the application.
- `HomeScreen` is the initial screen.
- `Scaffold` provides the basic screen structure.

### Widgets Created
- `RentalApp` – StatelessWidget
- `HomeScreen` – StatelessWidget

### Current UI
- AppBar title: Property Rentals
- Body: Welcome to the Real Estate Rental App

## Concepts Covered
- Flutter project structure
- Widget tree and composition
- StatelessWidget and StatefulWidget
- State and setState()
- BuildContext
- build() method
- Reusable widgets
- MaterialApp and Scaffold

## Current Status
- Flutter environment configured.
- Basic application created and running.
- Day 8 completed.
- Next milestone: Day 9 – Layouts and Navigation.

--------------------------------------------------------------------

# Project Context – AI Real Estate Rental App

## Frontend Progress
- Flutter frontend development is in progress.
- Day 8: Flutter fundamentals and basic widgets completed.
- Day 9: Layouts, navigation and reusable widgets completed.

## Current Frontend Implementation
- HomeScreen with Scaffold and AppBar.
- Property listing using GridView.builder.
- Reusable PropertyCard StatelessWidget.
- Property images displayed using Image.network().
- DetailsScreen for individual property navigation.
- Navigation implemented using Navigator.push() and Navigator.pop().
- Property data passed through constructor parameters.

## Current Knowledge
- Row, Column, Container and Padding.
- Expanded and Flexible.
- ListView and GridView.
- StatelessWidget and widget reuse.
- Basic navigation and responsive layout behaviour.

## Next Milestone
- Day 10: Continue frontend development according to the 30-day plan.

--------------------------------------------------------------------------

# AI Real Estate Rental App

## Project Overview
- Dubai-first real estate rental platform.
- Backend: Django REST Framework.
- Frontend: Flutter.
- AI integration planned for Days 17–21.

## Progress

### Backend
- Days 1–7: Completed.

### Flutter Frontend
- Day 8: Completed.
- Day 9: Completed.
- Day 10: Completed.

### Day 10 Implementation
- Login form with validation.
- Registration form with validation.
- Property Enquiry form with validation.
- TextEditingController and dispose().
- Form state management using setState().
- All three forms tested successfully.

## Current Development Stage
- Flutter frontend development.
- Next milestone: Day 11 – Asynchronous Programming and API Fundamentals.

## Development Approach
- Documentation-first learning.
- Independent implementation and debugging.
- Test features before marking them complete.
- Avoid unnecessary complexity.

--------------------------------------------------------------------

# Project Context

## Current Technology Stack
* Backend: Django 5.2 + Django REST Framework
* Frontend: Flutter
* Database: SQLite
* API communication: HTTP + JSON

## Flutter API Integration
* `property.dart` – Property model and JSON conversion.
* `property_service.dart` – API request and property list.
* `fetchProperties()` – Fetches properties from Django.
* `PropertyList` – Displays properties using FutureBuilder and GridView.builder.

### API Endpoint
`http://127.0.0.1:8000/listing/listings/`

### Current Integration Status
* Flutter successfully fetches property data from Django.
* JSON response is converted into Dart Property objects.
* Property cards display title, location, annual rent and bedroom count.
* CORS configured for Flutter Web.

### Latest Progress
* Backend Days 1–7: Completed
* Flutter Days 8–10: Completed
* Flutter Day 11: Completed

-----------------------------------------------------------------------
# AI Real Estate Rental App — Project Context

## Project Overview
- **Goal:** Build a portfolio-quality real estate rental platform.
- **Initial Market:** Dubai, with a data model supporting multiple countries.
- **Inspiration:** Property Finder.
- **Learning Goal:** Develop practical software engineering skills through independent implementation.

## Tech Stack

### Backend
- Python
- Django 5.2
- Django REST Framework
- SQLite (PostgreSQL planned)
- Simple JWT
- django-filter
- Pillow

### Frontend
- Flutter
- Dart
- HTTP package
- flutter_secure_storage

## Project Structure

### Backend
- `listings/models.py` — Database models.
- `listings/serializers.py` — API serialization and validation.
- `listings/views.py` — API request handling.
- `listings/permissions.py` — Authentication and access control.
- `listings/filters.py` — Property filtering.
- `listings/tests.py` — Backend tests.
- `media/properties/` — Uploaded property images.

### Frontend
- `lib/registration.dart` — Registration screen.
- `lib/login.dart` — Login screen (created; implementation pending).
- `lib/services/auth_service.dart` — Authentication API requests.
- `lib/services/token_storage.dart` — Secure JWT token storage utilities.
- `lib/config/api_config.dart` — Backend base URL.

## Backend Features

- Property CRUD API.
- Property image upload and management.
- Property filtering, searching and ordering.
- Pagination.
- Authentication and ownership permissions.
- User registration.
- JWT authentication and refresh token rotation.

## Important Models

- **Property:** Stores property details, pricing, location and agent ownership.
- **PropertyImage:** Stores images associated with properties.
- **UserProfile:** Stores additional user information and role.
- **User:** Django's built-in authentication user model.

## User Roles
- `AGENT` — Manages owned property listings.
- `TENANT` — Searches and views properties.
- Public registration defaults to `TENANT`.

## Important API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/listing/register/` | Register a user |
| POST | `/api/token/` | Obtain JWT tokens |
| POST | `/api/token/refresh/` | Refresh JWT tokens |
| GET | `/listing/listings/` | Retrieve property listings |

## Authentication
- JWT access tokens authenticate protected requests.
- Refresh tokens obtain new access tokens.
- Refresh token rotation is enabled.
- Flutter token storage utility is implemented but runtime testing is pending.

## Current Project Status

- Backend foundation and core APIs completed.
- Flutter registration integration completed and tested.
- Login UI and JWT integration are next.
- Property listing and detail screens are pending.
- AI integration is planned for a later phase.

## Development Practices
- Implement features independently.
- Follow official documentation.
- Keep frontend UI and API communication separated.
- Validate inputs on the backend.
- Test features before marking them complete.
- Commit and push completed work to GitHub.
- Update project documentation regularly.

--------------------------------------------------------------