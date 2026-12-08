# Task Tracker

## Day 1 — Backend Audit

**Status: Technical review completed**

- [x] Review project structure
- [x] Inventory backend features
- [x] Run Django development server
- [x] Execute automated tests
- [x] Resolve pagination ordering warning
- [x] Review request-response lifecycle
- [x] Understand ORM fundamentals
- [x] Review serializers and ViewSets
- [x] Review permissions and ownership
- [x] Complete architecture and security audit
- [x] Decide Dubai-first, multi-country-capable direction
- [x] Identify backend improvements

## Pending Backend Improvements

### Engineering Foundations
- [ ] Git and `.gitignore`
- [ ] Environment variables
- [ ] Rotate exposed SECRET_KEY
- [ ] PostgreSQL migration
- [ ] Database constraints

### Backend Architecture
- [ ] Structured location models
- [ ] Database indexing
- [ ] ORM query optimisation
- [ ] Image lifecycle management

### API Security
- [ ] Authentication review
- [ ] Permission and queryset review
- [ ] API throttling
- [ ] Stronger image validation
- [ ] CORS configuration
- [ ] Production security settings

### Testing and Deployment
- [ ] Expand automated tests
- [ ] Logging
- [ ] Swagger/OpenAPI
- [ ] Production configuration
- [ ] Deploy backend
- [ ] Verify deployed APIs

## Next Task — Day 2

**Git and Project Configuration**

1. Check existing Git status.
2. Understand version control.
3. Create `.gitignore`.
4. Protect secrets and exclude generated files.
5. Initialise Git if necessary.
6. Review and make the initial commit.

Continue with environment variables and secret management afterward.

**Rule:** Never mark a task complete without implementation and verification.


-----------------------------------------------------------------------------

# Day 3 — Task Tracker

## Completed

- [x] Reviewed the existing property serializer.
- [x] Identified fields clients may submit.
- [x] Identified fields that must be read-only.
- [x] Used an explicit serializer field list.
- [x] Reviewed required, optional, nullable, and blank field behaviour.
- [x] Added/reviewed field-level validation for price, bedrooms, bathrooms, and area.
- [x] Reviewed nested, read-only property images.
- [x] Reviewed image size and content-type validation.
- [x] Manually tested the reported valid and invalid API cases.

## Deferred

- [ ] Add automated regression tests for serializer validation during the dedicated testing phase.

## Day 3 status

**Completed**, based on the implementation and manual tests reported during the session.

## Next

Proceed to Day 4 from the agreed 30-day programme. Do not repeat Day 3 unless a bug is discovered.

------------------------------------------------------------------------------------------

# Task Tracker — Day 4

**Topic:** Views, ViewSets and API Design

## Part 1 — Concepts
- [x] FBV, CBV, APIView and GenericAPIView.
- [x] ViewSets and ModelViewSet.
- [x] Routers and CRUD actions.
- [x] HTTP methods and status codes.
- [x] Authentication vs permissions.

## Part 2 — Architecture
- [x] Understand URL → Router → ViewSet flow.
- [x] Review PropertyViewset.
- [x] Review PropertyImageViewSet.
- [x] Understand permission classes.
- [x] Understand `perform_create()`.

## Part 3 — Project Audit
- [x] Map Property endpoints.
- [x] Map Image endpoints.
- [x] Review supported CRUD actions.
- [x] Review authentication and ownership rules.

## Part 4 — Request Flows
- [x] Discuss Property creation.
- [x] Discuss Property retrieval.
- [x] Discuss Property update.
- [ ] Independently draw and save all three diagrams.

## Part 5 — Practical Verification
- [x] Previous manual testing reported by learner.
- [ ] Automated regression tests.
- [ ] Record actual response codes and results.

## Part 6 — Assessment
- [x] Explain ModelViewSet selection.
- [x] Explain router responsibilities.
- [x] Explain object-level permissions.
- [x] Understand create vs update status codes.

## Day 4 Result
**Learning and architecture review completed.**

No code changes confirmed. Previously performed tests were not repeated.

## Next
Proceed to Day 5 according to the agreed 30-day roadmap.

--------------------------------------------------------------------------------

# Task Tracker

## Day 5 — Authentication and Permissions

### Completed
- [x] Reviewed authentication configuration.
- [x] Understood Django session authentication.
- [x] Tested owner property update.
- [x] Tested cross-user property update restriction.
- [x] Tested cross-user property deletion restriction.
- [x] Tested cross-user image upload restriction.
- [x] Tested owner image upload.

### Pending
- [ ] Test unauthenticated GET and POST access.
- [ ] Revise `has_permission()` vs `has_object_permission()`.
- [ ] Write automated authentication and ownership tests.
- [ ] Verify image update and deletion ownership behaviour.

### Knowledge Gaps
- Precise DRF request lifecycle.
- Difference between view-level and object-level permission checks.

## Current Status
Day 5 practical manual testing completed.
Some verification and automated testing remain pending.

----------------------------------------------------------------------

# Task Tracker

## Week 1 — Backend
- [x] Day 1 — Project Audit & Setup
- [x] Day 2 — Models & ORM
- [x] Day 3 — Serializers & Validation
- [x] Day 4 — Views & ViewSets
- [x] Day 5 — Authentication & Permissions (manual testing)
- [x] Day 6 — Search, Filtering & Pagination
- [ ] Day 7 — Automated Testing & Backend Review

## Day 6 Checklist
- [x] Property-type filtering
- [x] Price-range filtering
- [x] Search
- [x] Ordering
- [x] Pagination
- [x] Combined filter testing
- [x] Independent query challenge
- [ ] Automated regression tests

----------------------------------------------------------------------------

## Day 7 — Automated Testing & Backend Review

**Status: Completed**

### Learning Objectives
- [x] Unit testing and API testing
- [x] Test cases and assertions
- [x] Test database
- [x] Positive and negative test scenarios
- [x] Regression testing

### Project Tasks
- [x] Review existing automated tests.
- [x] Test property creation.
- [x] Test property list and detail retrieval.
- [x] Test property updates and deletion.
- [x] Test ownership permissions.
- [x] Test invalid property inputs.
- [x] Test property-type filtering.
- [x] Test pagination.
- [x] Test valid image uploads.
- [x] Test rejection of images larger than 5 MB.
- [x] Test rejection of unsupported image MIME types.
- [x] Test image ownership restrictions.
- [x] Run the complete test suite.

### Verification Results
- Total automated tests: **17**
- Passed: **17**
- Failed: **0**
- Django system checks: No issues.
- Property list query count: 3 queries.

### Checkpoint
- [x] Explain why both HTTP response status and database state must be tested.

### Remaining Backend Improvements
- [ ] Add more automated test coverage where needed.
- [ ] Review authentication configuration.
- [ ] Review image file cleanup behaviour.
- [ ] Review permission and queryset security.
- [ ] Migrate SQLite to PostgreSQL.
- [ ] Review production security and deployment configuration.

---

## Next Step

Proceed to **Day 8** according to the agreed 30-day master plan.

Do not skip the remaining backend improvements; address them at the appropriate stages of the programme.

---------------------------------------------------------------------------------------
# Task Tracker

## Day 8 – Flutter Project Structure and Widgets

### Tasks
- [x] Verify Flutter installation and environment.
- [x] Create Flutter project.
- [x] Explore Flutter project structure.
- [x] Understand widget composition.
- [x] Understand StatelessWidget.
- [x] Understand StatefulWidget.
- [x] Understand the build() method.
- [x] Create basic application structure.
- [x] Build the initial Home Screen.
- [x] Identify reusable UI components.
- [x] Run and test the application.
- [x] Complete the Day 8 knowledge check.

### Knowledge Check
- Score: 14/15
- [x] Understand application entry point.
- [x] Understand root widget and MaterialApp.
- [x] Understand widget tree and BuildContext.
- [x] Understand state management fundamentals.
- [ ] Reinforce all benefits of reusable widgets.

### Bugs / Pending Issues
- No confirmed Day 8 implementation bugs.
- No pending Day 8 implementation tasks.

### Overall Status
Day 8: Completed

### Next
Day 9 – Flutter Layouts and Navigation.

---------------------------------------------------------------------

# Task Tracker

## Day 9 – Flutter Layouts and Navigation

- [x] Understand Row and Column.
- [x] Implement Container and Padding.
- [x] Understand Expanded and Flexible.
- [x] Implement Expanded in the layout.
- [x] Understand ListView.builder.
- [x] Implement GridView.builder.
- [x] Use Scaffold and AppBar.
- [x] Implement navigation between screens.
- [x] Create reusable PropertyCard widget.
- [x] Pass property data through constructors.
- [x] Test layout at different screen widths.
- [x] Complete 15-question quiz (15/15).
- [x] Explain Flutter's layout and rendering process.

## Day 9 Status
- Completed

## Next
- [ ] Begin Day 10 tasks.

-----------------------------------------------------------------------------

# Task Tracker

## Days 1–7: Backend
- [x] Day 1 – Project setup and backend audit
- [x] Day 2 – Django models and ORM
- [x] Day 3 – Serializers and validation
- [x] Day 4 – API architecture and review
- [x] Day 5 – Authentication and permissions
- [x] Day 6 – Filtering, searching and pagination
- [x] Day 7 – Backend testing and review

## Days 8–16: Flutter Frontend
- [x] Day 8 – Flutter fundamentals
- [x] Day 9 – Layouts, widgets and navigation
- [x] Day 10 – State, forms and validation


## Current Status
- Completed: Days 1–10
- Current: Day 10 completed
- Next: Day 11

----------------------------------------------------------------------
## Day 11 Verification
* [x] HTTP GET request to Django API
* [x] JSON decoding
* [x] Dart model conversion
* [x] FutureBuilder implementation
* [x] Loading and error handling
* [x] Property cards displaying API data
* [x] CORS configured and verified

--------------------------------------------------------------------
# Day 13 — Registration Integration

## Completed Tasks
- [x] Connected Flutter registration form to Django registration API.
- [x] Implemented registration success and error SnackBars.
- [x] Displayed backend validation errors in the UI.
- [x] Implemented registration loading state.
- [x] Disabled Register button during API requests.
- [x] Added CircularProgressIndicator.
- [x] Added mounted checks for safe asynchronous UI updates.
- [x] Tested successful registration.
- [x] Tested weak-password validation.
- [x] Tested duplicate-email validation.
- [x] Reviewed secure token storage utility.
- [x] Committed and pushed Day 13 changes to GitHub.
--------------------------------------------------------------------------