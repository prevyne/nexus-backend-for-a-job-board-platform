# Nexus job board
This is the backend for the ProDev Job Board, a powerful platform for connecting job seekers and employers. It's built with Django and Django Rest Framework, providing a robust, secure, and efficient API for managing job postings, categories, user roles, and applications.

## Key Features
+ Job Management: Full CRUD (Create, Read, Update, Delete) operations for job postings.

+ Role-Based Access: A simple and effective permission system where Admins can manage all jobs and categories, while regular Users can browse and apply.

+ Secure Authentication: Uses JSON Web Tokens (JWT) for secure, stateless user authentication.

+ Optimized Searching: Indexed database fields for fast filtering by location, category, and job type.

+ Interactive API Docs: Comes with a live Swagger/OpenAPI documentation page for easy testing and frontend integration.

## Technologies Used
- Framework: Django / Django Rest Framework

- Database: PostgreSQL

- Authentication: JWT (Simple JWT)

- API Documentation: Swagger / OpenAPI (drf-spectacular)

## Getting Started
+To get this project up and running on your local machine, follow these steps.

### Prerequisites
- Make sure you have Python, pip, and PostgreSQL installed and running on your system.

### Installation
+ Clone the repository:

#### Bash

git clone https://github.com/your-username/nexus-backend-for-a-job-board-platform.git
cd nexus-backend-for-a-job-board-platform
Set up a virtual environment:

#### Bash

python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
Install the dependencies:

#### Bash

pip install -r requirements.txt
Configure the database:
Open nexus_job_board/settings.py and update the DATABASES section with your PostgreSQL user, password, and database name.

Run the database migrations:

#### Bash

python manage.py migrate
Create an admin account:

#### Bash

python manage.py createsuperuser
Run the server!

#### Bash

python manage.py runserver
- The API will be available at http://127.0.0.1:8000/.

## API Documentation & Usage
+The best way to explore and test the API is through the interactive documentation. Once the server is running, navigate to:

http://127.0.0.1:8000/api/docs/

### Authentication Flow
Go to the /api/token/ endpoint in the docs.

- Use the username and password of a user you created to get an access token.

- Click the "Authorize" button at the top of the page and enter Bearer <your_access_token> to authenticate your session.