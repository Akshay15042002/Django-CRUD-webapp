# Django REST Framework CRUD Web API

A robust RESTful Web API built with Django and Django REST Framework (DRF). This project implements complete CRUD (Create, Read, Update, Delete) operations using architecture optimized for code reusability and scalability.

## 🛠️ Architecture & Technical Stack

- **Framework:** [Django](https://djangoproject.com)
- **Toolkit:** [Django REST Framework (DRF)](https://django-rest-framework.org)
- **Design Pattern:** Generic ViewSets combined with DRF Mixins.
- **Data Serialization:** ModelSerializers for automated data validation and JSON parsing.

### Why Generic ViewSets & Mixins?
Instead of writing repetitive boilerplate code for standard database interactions, this project leverages DRF's reusable class components:
*   `ListModelMixin` & `RetrieveModelMixin` -> Maps to **GET** (Fetch all / Fetch single)
*   `CreateModelMixin` -> Maps to **POST** (Create new record)
*   `UpdateModelMixin` -> Maps to **PUT / PATCH** (Modify existing record)
*   `DestroyModelMixin` -> Maps to **DELETE** (Remove record)

---

## 🚀 API Endpoints & HTTP Mapping

The `GenericViewSet` automatically routes the standard HTTP methods to their corresponding Mixin actions:


| HTTP Method | URI Endpoint | DRF Mixin Action | Description |
| :--- | :--- | :--- | :--- |
| **GET** | `/api/items/` | `ListModelMixin` | Retrieve list of all items |
| **POST** | `/api/items/` | `CreateModelMixin` | Create a new item record |
| **GET** | `/api/items/<id>/` | `RetrieveModelMixin` | Fetch a single item by ID |
| **PUT** | `/api/items/<id>/` | `UpdateModelMixin` | Update all fields of an item |
| **PATCH** | `/api/items/<id>/` | `UpdateModelMixin` | Partially update an item |
| **DELETE** | `/api/items/<id>/` | `DestroyModelMixin` | Delete an item record |

---

## 💻 Getting Started

Follow these steps to set up and run the project locally.

### 1. Prerequisites
Ensure you have Python installed (version 3.10+ recommended).

### 2. Installation & Setup
Clone the repository and navigate into the root directory:
```bash
git clone github.com
cd YOUR_REPO_NAME
```

Create and activate a virtual environment:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

Install the required dependencies:
```bash
pip install django djangorestframework
```

### 3. Database Migrations
Initialize your local database tracking and apply schemas:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Run the Server
Launch the local Django development server:
```bash
python manage.py runserver
```
The API browser will now be active at: `127.0.0`

---

## 🧪 Testing the API
You can easily test the endpoints using the built-in, interactive **Django REST Framework Web UI** by navigating directly to your routed endpoint in any browser. 

Alternatively, use external API clients like **Postman**, **Insomnia**, or **cURL**:

```bash
# Example: Fetching all items via cURL
curl -X GET 127.0.0
```
