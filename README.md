# Company Management

A comprehensive Frappe app for managing company data, organizational structure, and project workflows.

## Features

### Core Data Models

1. **User Accounts**
   - Username management
   - Email address (Login ID)
   - Role-based access (Admin, Manager, Employee)
   - User validation and authentication

2. **Company**
   - Company name and code
   - Auto-calculated statistics:
     - Number of Departments
     - Number of Employees
     - Number of Projects
   - Company details and contact information

3. **Department**
   - Department name and description
   - Company linkage
   - Department head assignment
   - Auto-calculated statistics:
     - Number of Employees
     - Number of Projects

4. **Employee**
   - Employee name and contact details
   - Company and Department linkage
   - Designation/Position tracking
   - Auto-calculated days employed
   - Comprehensive employment summary

5. **Project**
   - Project name and description
   - Company and Department linkage
   - Start and end date tracking
   - Multi-select employee assignment
   - Project status management
   - Team allocation percentages

### Key Features

- **Auto-calculated Fields**: All statistics are automatically updated
- **Data Validation**: Comprehensive validation for all fields
- **Relationship Integrity**: Ensures data consistency across linked records
- **User-friendly Interface**: Clean, responsive forms with real-time validation
- **Role-based Access**: Different access levels for different user roles

## Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app company_management
```

## Usage

### Getting Started

1. **Create a Company**: Start by creating a company record
2. **Add Departments**: Create departments within the company
3. **Add Employees**: Add employees and assign them to departments
4. **Create Projects**: Set up projects and assign team members

### Data Flow

```
Company → Departments → Employees
    ↓
Projects (with multi-employee assignment)
```

### Auto-calculated Fields

- **Company Statistics**: Automatically counts departments, employees, and projects
- **Department Statistics**: Automatically counts employees and projects
- **Employee Days Employed**: Calculated from hire date to current date
- **Project Team Size**: Counts assigned employees

## Validation Rules

### User Accounts
- Username: Minimum 3 characters, alphanumeric and underscores only
- Email: Valid email format required
- Role: Must be Admin, Manager, or Employee

### Company
- Company Code: Uppercase letters and numbers only
- Cannot be deleted if it has departments, employees, or projects

### Department
- Department Head must belong to the same company
- Cannot be deleted if it has employees or projects

### Employee
- Email format validation
- Mobile number validation
- Department must belong to the same company
- Days employed calculated from hire date

### Project
- End date cannot be before start date
- Assigned employees must belong to the same company
- Department must belong to the same company

## Development

### Project Structure

```
company_management/
├── company_management/
│   ├── doctype/
│   │   ├── user_accounts/
│   │   ├── company/
│   │   ├── department/
│   │   ├── employee/
│   │   ├── project/
│   │   └── project_employee/
│   ├── utils/
│   │   └── validations.py
│   └── hooks.py
├── README.md
└── setup.py
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/company_management
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### CI

This app can use GitHub Actions for CI. The following workflows are configured:

- CI: Installs this app and runs unit tests on every push to `develop` branch.
- Linters: Runs [Frappe Semgrep Rules](https://github.com/frappe/semgrep-rules) and [pip-audit](https://pypi.org/project/pip-audit/) on every pull request.

### Customization

The app is designed to be easily customizable:

- Add new fields to existing DocTypes
- Create custom validations in `utils/validations.py`
- Extend JavaScript functionality in DocType-specific JS files
- Add custom reports and dashboards

## API Usage

The app provides standard Frappe API endpoints for all DocTypes:

```python
# Get all companies
companies = frappe.get_all("Company")

# Get employees by company
employees = frappe.get_all("Employee", filters={"company": "Your Company"})

# Get projects by department
projects = frappe.get_all("Project", filters={"department": "IT Department"})
```

## License

MIT License

## Support

For support and questions, please contact: mohamed.arous940@gmail.com