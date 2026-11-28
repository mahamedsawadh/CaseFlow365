
# CaseFlow365

## Enterprise Service Request Management Application

CaseFlow365 is a portfolio project designed to demonstrate
web development, business process automation, and enterprise
application development concepts.

## Business Problem

Organizations require efficient methods to receive, track,
prioritize, and resolve service requests.

CaseFlow365 aims to provide a centralized request-management
application with clear workflows and reporting capabilities.

## Technologies

Currently implemented:
- HTML5
- CSS3
- JavaScript
- Git and GitHub

Planned:
- Microsoft Dataverse
- Microsoft Power Apps
- Power Automate
- Python and REST APIs
- C# business logic examples

## Day 1 Features

- Service request submission form
- Required-field validation
- Priority selection
- JavaScript event handling
- Local request object creation
- Browser console debugging

## Current Limitations

- No persistent database
- No user authentication
- No backend API
- No production deployment

## Development Roadmap

Day 2: Interactive interface and request tracking
Day 3: Dataverse data modelling
Day 4: JavaScript business logic
Day 5: Workflow automation
Day 6: Python and APIs
Day 7: Data migration
Day 8: C# plugin concepts
Day 9: Testing and security
Day 10: Portfolio preparation
Day 11: Final review

## Data Protection

All demonstration data is synthetic.
No confidential information or real client records are used.

## Application Screenshot

![CaseFlow365](screenshots/day01-request-form.png)

## Day 2 — Interactive Dashboard

New functionality:
- JavaScript array for storing requests temporarily
- Automatic request ID generation
- Interactive request table
- Priority filtering
- Dynamic dashboard statistics
- Input validation
- Safe text rendering

Limitations:
- Requests disappear when the page is refreshed
- No Dataverse integration yet
- No authentication or authorization

Testing:
- Valid submission
- Missing required fields
- Priority filtering
- Statistics verification
- Browser refresh
- HTML injection displayed as text

### Day 2 Dashboard

![CaseFlow365 Dashboard](screenshots/day02-dashboard.png)


## Day 3 — Microsoft Dataverse and Power Apps

### Development milestone

Built a working Microsoft Power Apps model-driven
application backed by Microsoft Dataverse.

### Implemented functionality

- Created CaseFlow Team and Service Request tables
- Configured custom Priority and Status choices
- Created a lookup relationship between the tables
- Built the CaseFlow365 Request Manager application
- Customized the Service Request main form
- Configured five-column service request views
- Created High Priority Requests public view
- Created Unresolved Requests public view
- Verified persistent records after refresh
- Tested dynamic filtering after status changes

### Technical architecture

[Read the Day 3 architecture document](docs/day03-architecture.md)

### Application screenshots

#### Service Request list

![Service Request list](screenshots/day03-service-requests-view.png)

#### Service Request form

![Service Request form](screenshots/day03-service-request-form.png)

#### High Priority Requests

![High Priority Requests](screenshots/day03-high-priority-view.png)

#### Unresolved Requests

![Unresolved Requests](screenshots/day03-unresolved-view.png)

### Development status

The Microsoft Dataverse-backed application is a
working educational prototype.

The standalone JavaScript application remains
separate and is not yet integrated with Dataverse.

All data is synthetic. No confidential records
are used.
