# Company Management System

A comprehensive Frappe-based company management system with employee performance reviews, role-based access control, and RESTful APIs.

## Features

- **Data Models**: Company, Department, Employee, Project, Performance Review
- **Workflow Management**: Employee performance review cycle with state transitions
- **Role-Based Access Control**: Admin, Manager, and Employee roles with granular permissions
- **RESTful APIs**: Full CRUD operations for all DocTypes
- **Logging**: Comprehensive audit trail for all operations
- **Unit & Integration Tests**: Complete test coverage

## Setup Instructions

### Prerequisites

- Frappe Bench installed
- PostgreSQL database
- Python 3.8+
- Node.js 14+

### Installation

1. **Get the app**:
   ```bash
   bench get-app company_management
   ```

2. **Install the app**:
   ```bash
   bench --site <site-name> install-app company_management
   ```

3. **Start the bench**:
   ```bash
   bench start
   ```

### PostgreSQL Configuration

1. **Create database**:
   ```sql
   CREATE DATABASE company_management;
   CREATE USER company_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE company_management TO company_user;
   ```

2. **Update site config** (`sites/<site-name>/site_config.json`):
   ```json
   {
     "db_name": "company_management",
     "db_host": "localhost",
     "db_port": 5432,
     "db_username": "company_user",
     "db_password": "your_password"
   }
   ```

3. **Migrate database**:
   ```bash
   bench --site <site-name> migrate
   ```

## Sample Data Creation

### 1. Create Company
```python
# Via Frappe Console
company = frappe.get_doc({
    "doctype": "Company",
    "company_name": "Acme Corporation",
    "company_code": "ACME"
}).insert()
```

### 2. Create Department
```python
department = frappe.get_doc({
    "doctype": "Department",
    "department_name": "Engineering",
    "company": company.name
}).insert()
```

### 3. Create Employee
```python
employee = frappe.get_doc({
    "doctype": "Employee",
    "employee_name": "John Doe",
    "email_address": "john.doe@acme.com",
    "company": company.name,
    "department": department.name,
    "designation": "Senior Developer",
    "mobile_number": "+1234567890",
    "hired_on": "2023-01-15"
}).insert()
```

### 4. Create Project
```python
project = frappe.get_doc({
    "doctype": "Project",
    "project_name": "Website Redesign",
    "company": company.name,
    "department": department.name,
    "project_status": "Planning",
    "start_date": "2024-01-01",
    "end_date": "2024-06-30"
}).insert()

# Assign employee to project
project.append("assigned_employees", {
    "employee": employee.name,
    "role_in_project": "Lead Developer",
    "allocation_percentage": 100
})
project.save()
```

## API Usage Examples

### Authentication

All API requests require authentication. Use either:

1. **API Key/Secret** (recommended for production):
   ```bash
   curl -H "Authorization: token <api_key>:<api_secret>" \
        -H "Content-Type: application/json" \
        <site-url>/api/resource/Company
   ```

2. **Session Cookie** (for development):
   ```bash
   # Login first to get session cookie
   curl -c cookies.txt -d "usr=Administrator&pwd=admin" \
        <site-url>/api/method/login
   
   # Use cookie in subsequent requests
   curl -b cookies.txt -H "Content-Type: application/json" \
        <site-url>/api/resource/Company
   ```

### Company Operations

#### List Companies
```bash
curl -H "Authorization: token <api_key>:<api_secret>" \
     <site-url>/api/resource/Company
```

#### Get Single Company
```bash
curl -H "Authorization: token <api_key>:<api_secret>" \
     <site-url>/api/resource/Company/ACME-001
```

#### Create Company
```bash
curl -X POST \
     -H "Authorization: token <api_key>:<api_secret>" \
     -H "Content-Type: application/json" \
     -d '{
       "company_name": "New Corp",
       "company_code": "NEW"
     }' \
     <site-url>/api/resource/Company
```

#### Update Company
```bash
curl -X PUT \
     -H "Authorization: token <api_key>:<api_secret>" \
     -H "Content-Type: application/json" \
     -d '{
       "company_name": "Updated Corp"
     }' \
     <site-url>/api/resource/Company/NEW-001
```

#### Delete Company
```bash
curl -X DELETE \
     -H "Authorization: token <api_key>:<api_secret>" \
     <site-url>/api/resource/Company/NEW-001
```

### Employee Operations

#### Create Employee
```bash
curl -X POST \
     -H "Authorization: token <api_key>:<api_secret>" \
     -H "Content-Type: application/json" \
     -d '{
       "employee_name": "Jane Smith",
       "email_address": "jane.smith@acme.com",
       "company": "ACME-001",
       "department": "DEPT-001",
       "designation": "Product Manager",
       "mobile_number": "+1234567891",
       "hired_on": "2023-06-01"
     }' \
     <site-url>/api/resource/Employee
```

#### List Employees
```bash
curl -H "Authorization: token <api_key>:<api_secret>" \
     <site-url>/api/resource/Employee
```

#### Update Employee
```bash
curl -X PUT \
     -H "Authorization: token <api_key>:<api_secret>" \
     -H "Content-Type: application/json" \
     -d '{
       "designation": "Senior Product Manager"
     }' \
     <site-url>/api/resource/Employee/EMP-001
```

### Project Operations

#### Create Project
```bash
curl -X POST \
     -H "Authorization: token <api_key>:<api_secret>" \
     -H "Content-Type: application/json" \
     -d '{
       "project_name": "Mobile App Development",
       "company": "ACME-001",
       "department": "DEPT-001",
       "project_status": "Planning",
       "start_date": "2024-02-01",
       "end_date": "2024-08-31",
       "assigned_employees": [
         {
           "employee": "EMP-001",
           "role_in_project": "Project Manager",
           "allocation_percentage": 50
         }
       ]
     }' \
     <site-url>/api/resource/Project
```

### Performance Review Operations

#### Create Performance Review
```bash
curl -X POST \
     -H "Authorization: token <api_key>:<api_secret>" \
     -H "Content-Type: application/json" \
     -d '{
       "employee": "EMP-001",
       "review_period_start": "2024-01-01",
       "review_period_end": "2024-12-31",
       "review_type": "Annual",
       "goals": "Complete project deliverables on time",
       "achievements": "Successfully delivered 3 major features"
     }' \
     <site-url>/api/resource/Performance Review
```

#### Submit for Approval
```bash
curl -X POST \
     -H "Authorization: token <api_key>:<api_secret>" \
     -H "Content-Type: application/json" \
     -d '{
       "action": "Submit for Approval"
     }' \
     <site-url>/api/resource/Performance Review/PR-001
```

## Role-Based Access Control

### Roles

1. **Company Admin**: Full CRUD access to all entities
2. **Company Manager**: CRUD on Department, Employee (limited), Projects, approve reviews
3. **Company Employee**: View own profile, projects, submit self-performance data

### Permission Matrix

| DocType | Company Admin | Company Manager | Company Employee |
|---------|---------------|-----------------|------------------|
| Company | Full CRUD | Read Only | Read Only |
| Department | Full CRUD | Full CRUD | Read Only |
| Employee | Full CRUD | Department Only | Own Record Only |
| Project | Full CRUD | Full CRUD | Read Only |
| Performance Review | Full CRUD | Approve/Reject | Own Reviews Only |

## Workflow States

### Performance Review Workflow

1. **Pending Review** → Employee creates review
2. **Review Scheduled** → Review meeting scheduled
3. **Feedback Provided** → Employee provides feedback
4. **Under Approval** → Submitted for manager approval
5. **Review Approved** → Manager approves
6. **Review Rejected** → Manager rejects (can be updated)

## Testing

### Run Unit Tests
```bash
bench --site <site-name> run-tests --app company_management
```

### Run Specific Test
```bash
bench --site <site-name> run-tests --app company_management --module company_management.doctype.company.test_company
```

### Run API Tests
```bash
bench --site <site-name> run-tests --app company_management --module company_management.tests.test_api
```

## Logging

The system automatically logs:
- All CRUD operations on configured DocTypes
- Workflow state transitions
- User actions with timestamps
- Field-level changes (excluding sensitive data)

Logs are stored in Frappe's built-in logging system and can be viewed via:
- Frappe Console
- Log files in `logs/` directory
- Database audit trail

## Requirements Checklist

### ✅ Completed Requirements

1. **Data Models**
   - [x] User Accounts DocType
   - [x] Company DocType with auto-calculated statistics
   - [x] Department DocType with auto-calculated statistics
   - [x] Employee DocType with auto-calculated days employed
   - [x] Project DocType with assigned employees
   - [x] Performance Review DocType

2. **Workflow**
   - [x] Performance Review workflow with 6 states
   - [x] State transitions with role-based permissions
   - [x] Workflow actions (Schedule, Record Feedback, Submit, Approve, Reject)

3. **Security & Permissions**
   - [x] Role-based access control (Admin, Manager, Employee)
   - [x] DocType-level permissions
   - [x] Record-level permissions (custom has_permission methods)
   - [x] Department-based access for managers
   - [x] Self-access for employees

4. **RESTful APIs**
   - [x] GET /api/resource/{DocType} (list)
   - [x] GET /api/resource/{DocType}/{id} (single)
   - [x] POST /api/resource/{DocType} (create)
   - [x] PUT /api/resource/{DocType}/{id} (update)
   - [x] DELETE /api/resource/{DocType}/{id} (delete)
   - [x] Input validation
   - [x] Authentication required

5. **Testing**
   - [x] Unit tests for field validations
   - [x] Unit tests for auto-calculations
   - [x] Integration tests for API endpoints
   - [x] Test coverage for all DocTypes

6. **Logging (Bonus)**
   - [x] CRUD operation logging
   - [x] Workflow transition logging
   - [x] Sensitive data exclusion
   - [x] User action tracking

7. **Documentation**
   - [x] Setup instructions
   - [x] PostgreSQL configuration
   - [x] Sample data creation
   - [x] API usage examples
   - [x] Requirements checklist

### 🔄 Pending Items

- [ ] Production deployment guide
- [ ] Performance optimization recommendations
- [ ] Backup and recovery procedures
- [ ] Monitoring and alerting setup

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue in the repository
- Check the Frappe documentation
- Join the Frappe community forum