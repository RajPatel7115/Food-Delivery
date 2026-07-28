@echo off
echo ====================================================
echo Starting Django Server Setup & Execution
echo ====================================================

:: 1. Create virtual environment if it does not exist
if not exist "venv" (
    echo Creating virtual environment (venv)...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment. Please ensure Python is installed and added to PATH.
        pause
        exit /b 1
    )
)

:: 2. Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment.
    pause
    exit /b 1
)

:: 3. Install requirements
echo Installing dependencies from requirements.txt...
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b 1
)

:: 4. Create default .env file if it does not exist
if not exist ".env" (
    echo Creating default .env file...
    echo SECRET_KEY=django-insecure-development-key-food-delivery > .env
    echo DEBUG=True >> .env
    echo ALLOWED_HOSTS=* >> .env
    echo GOOGLE_MAPS_API_KEY=YOUR_API_KEY_HERE >> .env
)

:: 5. Run migrations
echo Running database migrations...
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo [ERROR] Failed to run database migrations.
    pause
    exit /b 1
)

:: 6. Start the server
echo Starting development server...
echo Access the application at http://127.0.0.1:8000/api/
python manage.py runserver 127.0.0.1:8000

pause
