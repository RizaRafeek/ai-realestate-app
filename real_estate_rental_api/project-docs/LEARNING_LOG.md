# Learning Log

## Day 1 — Backend Audit and Foundations

**Status: Technical review completed**

### Topics Covered
- Django project structure
- DRF request-response lifecycle
- Models, serializers and ViewSets
- Authentication and permissions
- ORM fundamentals
- QuerySets and lazy evaluation
- Filtering, search and pagination
- Backend security and architecture audit

### Concepts Understood
- Serializer responsibilities
- Parser and renderer responsibilities
- `has_permission()` vs `has_object_permission()`
- `get_queryset()` and object filtering
- ORM managers and QuerySets
- `all()`, `filter()` and `get()`
- QuerySet laziness and caching
- ORM-to-SQL relationship

### Areas Requiring More Practice
- Complex ORM queries
- SQL fundamentals
- Database indexing
- `select_related()` and `prefetch_related()`
- Database constraints and transactions
- Authentication and token management
- File validation and storage
- Automated testing
- Production configuration

### Day 1 Outcome
Existing backend reviewed, current functionality inventoried, and architectural improvements identified.

ORM fundamentals checkpoint passed.

Earlier test execution reported four passing tests. Current test source should be verified before relying on that result.

---------------------------------------------------------------------------------

# Day 3 — Serializers and Validation

## Concepts learned

### 1. Serialization and deserialization

- **Serialization:** converting Python/Django objects into a representation the client can consume, commonly JSON.
- **Deserialization:** processing incoming request data into Python data, then validating it so it can be used safely.

### 2. Parser vs serializer

- A **parser** converts the request body (for example, JSON) into Python data structures.
- A **serializer** validates incoming data and converts model instances or other Python objects into response representations.

### 3. `Serializer` vs `ModelSerializer`

- `Serializer` requires fields to be declared manually. Creation and update behaviour must be implemented when needed.
- `ModelSerializer` derives fields and validators from a Django model and provides default `create()` and `update()` implementations.

### 4. Serializer field behaviour

- **Writable (default):** accepted as input and included in output.
- **Read-only:** included in output but ignored/rejected as client-controlled input.
- **Write-only:** accepted as input but omitted from output.

### 5. How to decide which fields belong in an API

For each model field, ask:

1. Does the API need to show this field? If not, exclude it.
2. Does the client need to submit or change it? If yes, make it writable.
3. Must the client see it but not control it? Include it as read-only.
4. Is it sensitive or purely internal? Exclude it unless there is a clear API requirement.

Use an explicit `fields` list to define the API contract and avoid exposing future model fields accidentally.

### 6. Required and optional fields

- `required=False`: the client may omit the field.
- `allow_null=True`: the field accepts `None` / JSON `null`.
- `allow_blank=True`: a string field accepts an empty string.
- In `ModelSerializer`, generated behaviour is influenced by model options such as `blank`, `null`, and `default`; verify actual API behaviour.

### 7. Field-level validation

A method named `validate_<field_name>(self, value)` validates one field. It should return the validated value or raise `serializers.ValidationError`.

### 8. Nested serializers

`images = PropertyImageSerializer(many=True, read_only=True)` represents multiple related images in a property response. Because it is read-only, it does not provide nested image creation through the property endpoint.

### 9. Create and update

`ModelSerializer` supplies default `create()` and `update()` behaviour. Custom methods are only needed when the required persistence behaviour differs from the defaults.

## Day 3 takeaway

The serializer defines the API's data contract: what clients can submit, what they can see, and what validation applies.

--------------------------------------------------------------------------------------


# Day 4 — Views, ViewSets and API Design

**Status:** Completed (learning and architecture review)

## Topics Covered
- FBV vs CBV, APIView and GenericAPIView.
- ViewSets and ModelViewSet.
- Routers and automatic URL generation.
- CRUD actions and HTTP methods.
- HTTP status codes: 200, 201, 204, 400, 401, 403, 404, 405.
- Authentication vs permissions.
- Request-response lifecycle.
- `has_permission()` vs `has_object_permission()`.
- `perform_create()` and ownership validation.

## Project Understanding
- `ModelViewSet` handles standard CRUD operations.
- Routers map URLs and HTTP methods to ViewSet actions.
- Property GET requests are public.
- Write operations require authentication and ownership.
- Property ownership is assigned using `request.user`.
- Image uploads verify ownership of the associated Property before saving.

## Request Flows
- **Create:** URL → Router → ViewSet → Permissions → Serializer → `perform_create()` → ORM → Database → 201.
- **Retrieve:** URL → Router → ViewSet → Permissions → ORM → Serializer → 200.
- **Update:** URL → Router → ViewSet → Permissions → Serializer → ORM → Database → 200.

## Assessment
- Part 1: 9/10 (final quiz).
- Part 2: 14/15.
- Main revision area: 401 vs 403 vs 405.

## Pending
- Independently document the three request-flow diagrams.
- Complete automated regression tests.
- Verify actual response codes through recorded test evidence.

**Note:** No code changes were made during Day 4.


-----------------------------------------------------------------------------------


# Day 5 — Authentication and Permissions

## Authentication Concepts
-**Basic:** credentials -> base64code(credentials)     --not used in production
-**Digest**  credentials -> MD5 hashing(credentials)       --outdated
-**API Key Authentication** -> api server mid layer  -> key hashed and scope both saved in database   (key leakage: anyone can access)
-**Session-based**  credentials -> create session -> session id (Redis) -> set session cookie
   for future : request with cookie -> lookup session -> check session valid/invalid(authorization)

## Topics Covered
- Authentication vs Authorization.
- Django sessions and session cookies.
- DRF SessionAuthentication and BasicAuthentication defaults.
- `request.user` and authenticated requests.
- Custom permission classes.
- Object-level permissions.
- Ownership-based access control.

## Practical Work
- Reviewed existing authentication configuration.
- Tested property updates using two users.
- Verified owner-only property modifications.
- Tested unauthorized property deletion.
- Tested image uploads against property ownership.

## Key Learnings
- Authentication identifies the requesting user.
- Authorization determines what the user can access or modify.
- SessionAuthentication identifies users through session cookies.
- `perform_create()` assigns ownership using `request.user`.
- Object-level permissions enforce property ownership.

## Assessment
- Owner can update their own property.
- Another user cannot update or delete that property.
- Image uploads are restricted to property owners.

## Pending Revision
- Difference between `has_permission()` and `has_object_permission()`.
- Automated regression tests for authentication and ownership.

--------------------------------------------------------------------------

# Day 6 — Search, Filtering & Pagination

## Completed
- Implemented property-type filtering using `Meta.fields`.
- Verified minimum and maximum price filters (`gte`, `lte`).
- Configured search across title, description and location.
- Tested ascending and descending price ordering.
- Verified pagination (`page_size = 2`).
- Tested combined filters, ordering and pagination.
- Completed two-bedroom apartment under AED 60,000 challenge.

## Key Learnings
- `Meta.fields` generates model-field filters.
- Explicit filters support custom lookups.
- `SearchFilter` uses `search_fields` and `?search=`.
- `OrderingFilter` uses `?ordering=`; `-` means descending.
- Backend filtering reduces network traffic and client-side processing.

## Testing
- All features manually verified through Postman.
- Automated regression tests pending.

----------------------------------------------------------------------------------------

# Day 7 — Automated Testing & Backend Review

## Concepts Learned

### 1. API Testing
- Use `APITestCase` to test API endpoints.
- Send GET, POST, PATCH and DELETE requests.
- Verify expected HTTP response status codes.

### 2. Assertions
- `assertEqual()` checks equality.
- `assertIn()` checks whether a key exists.
- `assertTrue()` and `assertFalse()` check conditions.
- `assertGreater()` checks numerical comparisons.

### 3. Database State Verification
- HTTP responses alone do not prove that database operations behaved correctly.
- Verify persisted data after create, update and delete operations.
- Verify that unauthorized operations do not modify database records.

### 4. Permissions Testing
- Test authenticated and unauthenticated requests.
- Verify that users cannot modify another user's property.
- Verify ownership restrictions on image uploads.

### 5. File Upload Testing
- Generate test images in memory using Pillow.
- Use `SimpleUploadedFile` to simulate uploads.
- Test valid images, oversized files and unsupported MIME types.

### 6. Regression Testing
- Run the complete test suite after adding or changing functionality.
- A passing test suite helps detect unintended changes to existing behaviour.

## Practical Work Completed

- Added property retrieval tests.
- Added property update and delete tests.
- Added cross-agent ownership tests.
- Added invalid property input tests.
- Added filtering and pagination tests.
- Added image upload validation tests.
- Added image ownership tests.
- Verified the complete test suite.

## Final Test Results

- Tests discovered: 17
- Tests passed: 17
- Tests failed: 0
- Database query count for property listing: 3
- Django system checks: No issues.

## Key Engineering Takeaway

Testing both the HTTP response and database state provides stronger verification than checking either one independently.

A successful API response does not automatically prove that the intended database operation occurred correctly.

## Day 7 Status

Completed. Backend testing and review milestone passed.

------------------------------------------------------------------------

# Learning Log

## Day 8 – Flutter Project Structure and Widgets

### Completed
- Verified Flutter and Dart installation.
- Explored Flutter project structure.
- Understood `main()` and `runApp()`.
- Understood `MaterialApp`, `Scaffold`, and `BuildContext`.
- Learned widget composition and the widget tree.
- Understood `StatelessWidget` and `StatefulWidget`.
- Learned the purpose of `build()` and `setState()`.
- Created the basic application structure.
- Built the initial Home Screen.
- Understood the purpose of reusable widgets.

### Implementation
- Created the Flutter project: `real_estate_rental_app`.
- Replaced the default counter application.
- Created `RentalApp` as the root widget.
- Created `HomeScreen` using `StatelessWidget`.
- Successfully ran and tested the application in Chrome.

### Knowledge Check
- Completed a 15-question Day 8 quiz.
- Score: 14/15.
- Review point: Reusable widgets also make design changes easier because updates can be made in one component.

### Status
Day 8 implementation completed. Knowledge checkpoint completed with one minor concept to reinforce.

-------------------------------------------------------------------------

## Day 9

- flex: Divides remaining space proportionally based on the sum of all flex values.
- Expanded: Forces a child to stretch and fill 100% of its flex share (FlexFit.tight).
- Flexible: Lets a child stay at its natural size unless it needs to shrink to avoid overflow (FlexFit.loose).
- ListView vs. GridView (Real Estate): ListView is better on phones so property cards get full width for photos and details; GridView suits tablets and web.
- Column vs. ListView: Column doesn't scroll and overflows past screen height, whereas ListView scrolls automatically.
- ListView(children: [...]): Creates all widget objects upfront, so use it only for short, static lists.
- ListView.builder: Builds and recycles items lazily on screen, making it essential for hundreds of dynamic listings.

## Topics Covered
- Row and Column: mainAxisAlignment and crossAxisAlignment.
- Container and Padding: margin vs padding.
- Expanded and Flexible: space allocation and fit behaviour.
- ListView.builder and GridView.builder.
- Scaffold and AppBar.
- Navigation using Navigator.push() and Navigator.pop().
- Reusable widgets using StatelessWidget.
- Passing data through constructors.
- Basic responsive layout testing.

## Implementation
- Built the property listing home screen.
- Displayed properties using GridView.builder.
- Created a reusable PropertyCard widget.
- Displayed property images using Image.network().
- Implemented navigation to DetailsScreen.
- Passed property names through constructor parameters.
- Tested layout behaviour at different browser widths.

## Key Learnings
- Constraints go down, sizes go up, parent sets position.
- Expanded forces its child to fill allocated space.
- Flexible allows its child to use less space.
- Reusable widgets reduce duplicated UI code.
- Constructor parameters allow widgets to display different data.

## Assessment
- Day 9 quiz: 15/15.
- Layout and rendering checkpoint completed.

## Status
- Day 9 completed.

--------------------------------------------------------------------------


## Day 10

- Put validation logic inside the field whose input you want to validate


### Topics Covered
- StatefulWidget and setState()
- Form and TextFormField
- TextEditingController
- Form validation
- DropdownButtonFormField
- Controller disposal using dispose()

### Tasks Completed
- Implemented Login form with email and password validation.
- Implemented Registration form with password confirmation.
- Implemented Property Enquiry form.
- Added name, email, phone and message validation.
- Added property selection dropdown.
- Tested all three forms successfully.
- Verified UI updates using setState().

### Key Understanding
- setState() notifies Flutter that widget state has changed and triggers a rebuild.
- Controllers manage and retrieve input values.
- Form validation checks user input before submission.
- dispose() releases controller resources.

### Checkpoint
Passed: Explained why setState() triggers a UI rebuild.

-----------------------------------------------------------------------

## Day 11

how it works in your project:
1. User opens the property listings screen in Flutter.
2. Flutter sends an HTTP GET request to your Django API.
3. Django receives the request and retrieves properties from the database.
4. Django returns an HTTP response containing JSON data.
5. Flutter receives the JSON and displays the properties.

# Day 11 – Async, HTTP & JSON

## Asynchronous Programming
- `Future<T>` – represents a value available later.
- `async` – marks a function as asynchronous.
- `await` – waits for a Future without blocking the Flutter UI.
- `Future<void>` – asynchronous function with no return value.

## HTTP & API
- HTTP – protocol for frontend-backend communication.
- JSON – format for exchanging data.
- REST API – convention for designing APIs.
- Methods: `GET` (retrieve), `POST` (create), `PUT/PATCH` (update), `DELETE` (delete).
- Status codes: `200` (success), `404` (not found), `500` (server error).

## JSON & Django REST Framework
- `response.body` – contains the API response as a JSON string.
- `jsonDecode()` – converts JSON into Dart data structures.
- Paginated DRF response:
  - `count` – total records.
  - `next` / `previous` – pagination URLs.
  - `results` – list of records.
- `data['results']` – extracts property records.

## Dart Model Conversion
- `factory Property.fromJson()` – converts a JSON Map into a Property object.
- Django JSON keys use `snake_case`; Dart variables use `camelCase`.
- `double.parse()` – converts numeric strings into doubles.
- `.map()` – transforms each collection item.
- `.toList()` – collects transformed items into a new List.
- `Future<Property>` – Future returning one Property.
- `Future<List<Property>>` – Future returning multiple Property objects.

## API Data Flow

HTTP Response
    ↓
response.body
    ↓
jsonDecode()
    ↓
data['results']
    ↓
.map(Property.fromJson)
    ↓
.toList()
    ↓
List<Property>

### Topics Learned
* Future, async/await
* HTTP requests and REST API methods
* JSON decoding using `jsonDecode()`
* JSON-to-Dart object conversion using factory constructors
* `FutureBuilder` for asynchronous UI
* Loading, success and error states

### Practical Work
* Connected Flutter to the Django properties API.
* Created `Property` model and `fromJson()` factory.
* Implemented `fetchProperties()` using HTTP GET.
* Displayed API data using `FutureBuilder` and `GridView.builder`.
* Added property title, location, annual rent and bedroom count.
* Configured CORS for Flutter Web.

### Result
* Successfully fetched and displayed live property data from Django.
* Verified property cards in Chrome.

### Status
* Day 11 completed

-----------------------------------------------------------------

## Day 12 and 13

The login flow will be:
1. Flutter sends username and password to Django's /api/token/.
2. Django returns access and refresh tokens.
3. Flutter saves both using saveTokens().
4. Login succeeds and the user proceeds to the home screen.

flutter analyze : check for broken imports and things like that


## Completed Tasks
- [x] Connected Flutter registration form to Django registration API.
- [x] Implemented success and failure SnackBars.
- [x] Displayed backend validation errors in the UI.
- [x] Implemented registration loading state.
- [x] Disabled Register button during API requests.
- [x] Added CircularProgressIndicator during registration.
- [x] Used finally to reset loading state.
- [x] Added mounted checks for safe asynchronous UI updates.
- [x] Tested successful registration, weak password and duplicate email.
- [x] Reviewed secure token storage utility.
- [x] Documented Flutter-to-Django registration flow.
- [x] Committed and pushed Day 13 changes to GitHub.

## Concepts Learned

- **JSON decoding (`jsonDecode`)** — Converts JSON response strings into Dart objects so backend data can be accessed.
- **ScaffoldMessenger** — Provides a way to display SnackBars and other temporary messages in the Flutter UI.
- **SnackBar** — Displays temporary feedback such as registration success or backend validation errors.
- **setState()** — Notifies Flutter that widget state has changed and the UI needs rebuilding.
- **Ternary operator (`condition ? value1 : value2`)** — Selects a value based on a condition; used to disable the Register button while loading.
- **mounted** — Checks whether a StatefulWidget's State is still attached to the widget tree before using its context or updating it.
- **try-catch-finally** — Handles exceptions and guarantees cleanup code runs after the request.
- **Asynchronous UI handling** — Prevents unsafe UI updates when an HTTP request finishes after a widget is disposed.
- **CircularProgressIndicator** — Displays a visual loading indicator while an operation is running.
- **TextEditingController** — Reads and manages the values entered into form fields.
- **dispose()** — Releases resources held by controllers when the widget is removed.

## Project Components and Their Purpose

- **AuthService (`auth_service.dart`)** — Keeps registration HTTP communication separate from the registration screen UI.
- **ApiConfig (`api_config.dart`)** — Centralises the backend base URL so API endpoints can reuse one configuration.
- **UserRegistrationSerializer (Django)** — Validates registration data, checks password confirmation and creates the user.
- **User.objects.create_user()** — Creates a Django user while hashing the password instead of storing it as plain text.
- **UserProfile (Django model)** — Stores additional user information, including the user's role, separately from Django's built-in User model.
- **TENANT default role** — Assigns public registrations the tenant role instead of allowing users to choose privileged agent access.
- **flutter_secure_storage** — Provides secure storage for authentication credentials on the client device.
- **token_storage.dart** — Provides reusable functions to save, retrieve and delete access and refresh tokens.
- **Access token** — Authenticates requests to protected backend endpoints.
- **Refresh token** — Obtains a new access token when the current access token expires.
- **JWT refresh rotation** — Replaces the refresh token when refreshing; Flutter must store the newly returned token pair.
- **CORS configuration** — Allows the Flutter web application to make requests to the Django backend from its configured browser origin.

## Registration Flow

1. Flutter validates the registration form.
2. AuthService sends a POST request to `/listing/register/`.
3. Django routes the request to the registration view.
4. UserRegistrationSerializer validates the submitted data.
5. Django creates the User and hashes the password.
6. Django creates the related UserProfile with the TENANT role.
7. Django returns HTTP 201 with user details.
8. Flutter processes the response and displays a success SnackBar.
9. If validation fails, Django returns HTTP 400 and Flutter displays the relevant error.

## Verification

- [x] Registration API integration tested.
- [x] Successful registration tested.
- [x] Weak-password validation tested.
- [x] Duplicate-email validation tested.
- [x] Backend error messages displayed correctly.
- [x] Registration loading state tested.
- [x] Day 13 code committed and pushed.

---------------------------------------------------------------------
