import os

# Create the registration folder
os.makedirs('users/templates/registration', exist_ok=True)

# Create login.html in the registration folder
login_html = '''{% extends "learning_logs/base.html" %}

{% block page_header %}
    <h1>🔐 Login</h1>
{% endblock page_header %}

{% block content %}
    <div class="row">
        <div class="col-md-6">
            <div class="card">
                <div class="card-body">
                    {% if form.errors %}
                        <div class="alert alert-danger">
                            Your username and password didn't match. Please try again.
                        </div>
                    {% endif %}
                    
                    <form method="post" action="{% url 'login' %}">
                        {% csrf_token %}
                        <div class="mb-3">
                            <label for="id_username" class="form-label">Username</label>
                            <input type="text" name="username" id="id_username" class="form-control" required>
                        </div>
                        <div class="mb-3">
                            <label for="id_password" class="form-label">Password</label>
                            <input type="password" name="password" id="id_password" class="form-control" required>
                        </div>
                        <button type="submit" class="btn btn-primary">Login</button>
                        <input type="hidden" name="next" value="{% url 'learning_logs:index' %}" />
                    </form>
                    
                    <div class="mt-3">
                        <p>Don't have an account? <a href="{% url 'users:register' %}">Register here</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
{% endblock content %}'''

# Write the file
with open('users/templates/registration/login.html', 'w') as f:
    f.write(login_html)

print("✅ Fixed! Login template created successfully.")
print("Now restart your server: python manage.py runserver")