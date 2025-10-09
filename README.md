# StuartC195 -- Django Racing Blog

A Django-based web application for recording race results, adding
comments, and listing upcoming events.

------------------------------------------------------------------------

## 📂 Project Structure

    StuartC195/
    │── manage.py
    │── requirements.txt
    │── Dockerfile
    │── docs/              # Sphinx documentation
    │── <StuartC195>      # Django app

------------------------------------------------------------------------

## ⚙️ Setup with Virtual Environment (venv)

1.  **Clone the repository**

    ``` bash
    git clone https://github.com/YaBoiStui/StuartC195Capstone
    cd StuartC195Capstone
    ```

2.  **Create and activate virtual environment**

    -   Windows (PowerShell):

        ``` powershell
        python -m venv venv
        .\venv\Scripts\activate
        ```

    -   macOS/Linux (bash/zsh):

        ``` bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install dependencies**

    ``` bash
    pip install -r requirements.txt
    ```

4.  **Apply migrations**

    ``` bash
    python manage.py migrate
    ```

5.  **Run the server**

    ``` bash
    python manage.py runserver
    ```

    Then visit <http://127.0.0.1:8000>.

------------------------------------------------------------------------

## 🐳 Setup with Docker

1.  **Build the image**

    ``` bash
    docker build -t stuartc195 .
    ```

2.  **Run migrations (first time only)**

    ``` bash
    docker run --rm stuartc195 python manage.py migrate
    ```

3.  **Run the container**

    ``` bash
    docker run -p 8000:8000 stuartc195
    ```

4.  **Access in browser** Visit <http://127.0.0.1:8000>.

------------------------------------------------------------------------

## 📘 Documentation

Sphinx-generated documentation is available in the `docs/` folder. To
rebuild:

``` bash
sphinx-build -b html docs docs/_build
```

Open `docs/_build/index.html` in your browser to view.

------------------------------------------------------------------------

## 📄 License

This project is for educational purposes as part of the HyperionDev
Bootcamp.
