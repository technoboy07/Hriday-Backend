Here's a README file for your GitHub repository:

---

# ECG Image Processing Server

This repository contains the server-side application for processing ECG images received from an Android app. The server is set up with Apache, uses Flask for handling requests, and processes the images with a custom machine learning model.

## Table of Contents
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Folder Structure](#folder-structure)
- [Dependencies](#dependencies)
- [Contributing](#contributing)
- [License](#license)

## Installation

### Prerequisites
1. Apache2
2. Python 3.x
3. Ngrok (for port forwarding)

### Steps
1. Clone the repository:
   ```sh
   git clone https://github.com/yourusername/your-repo-name.git
   cd your-repo-name
   ```

2. Set up a virtual environment:
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the required dependencies:
   ```sh
   pip install -r requirements.txt
   ```

4. Configure Apache to serve the Flask application. Add the following configuration to your Apache `.conf` file:
   ```apache
   <VirtualHost *:80>
       ServerName localhost
       WSGIDaemonProcess your-app user=www-data group=www-data threads=5
       WSGIScriptAlias / /path/to/your-repo-name/app.wsgi

       <Directory /path/to/your-repo-name>
           WSGIProcessGroup your-app
           WSGIApplicationGroup %{GLOBAL}
           Require all granted
       </Directory>

       Alias /static /path/to/your-repo-name/static
       <Directory /path/to/your-repo-name/static/>
           Require all granted
       </Directory>
   </VirtualHost>
   ```

5. Restart Apache:
   ```sh
   sudo systemctl restart apache2
   ```

6. Set up Ngrok for port forwarding:
   ```sh
   ngrok http 80
   ```

## Configuration

- **app.wsgi**: Entry point for the Apache server to interface with the Flask application.
- **app.py**: Main Flask application file that handles incoming requests and coordinates image processing.

## Usage

1. The Android app sends an ECG image to the Flask server.
2. The Flask server saves the image to the `upload` folder.
3. The server invokes `ECG_model_call.py` to process the image.
4. `ECG_model_call.py` computes the Wasserstein distance between the uploaded image and training images in the `dataset` directory.
5. The result is sent back to the Flask application.
6. The Flask application returns the result to the Android app.

## Folder Structure
```
your-repo-name/
├── app.py
├── app.wsgi
├── ECG_model_call.py
├── upload/
│   └── [uploaded ECG images]
├── dataset/
│   └── abnormal-ecg
|       └──[abnormal-ecg-images]
|   └── normal-ecg
|       └──[normal-ecg-images]
├── requirements.txt
└── README.md
```

## Dependencies

- Flask
- Apache2
- Ngrok
- Other dependencies listed in `requirements.txt`

## Contributing

Contributions are welcome! Please open an issue or submit a pull request with your improvements.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
