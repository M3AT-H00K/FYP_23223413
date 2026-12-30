# FYP_23223413
Final Year Project of Jash Premkumar SHARMA (23223413). Scratch-style interface for beginners to learn machine learning.

The minimum viable product for this project is that a user will be able to construct convolutional neural networks, configure layer parameters and train models using MNIST dataset and observe training performance all with minimal prior coding experience required.

The application runs entirely on the user's computer and use the user's GPU/CPU

## Technology used

### Frontend
- Vue.js
- JavaScript
- Axios
- Chart.js
- vue-chartjs

### Backend
- Python
- FastAPI
- Uvicorn
- PyTorch
- Torchvision

## Features (currently)

- CNN architecture construction
- Configurable Conv2d, MaxPool2D, Flatten and Linear layers
- Layer deletion and reordering
- Workspace clearing
- MNIST dataset selection
- Architrcture validation
- Configurable training epochs
- CPU and NVIDIA CUDA GPU execution
- Training loss and accuracy calculation
- MNIST test-set evaluation
- Training loss and accuracy graphs

## System requirements

- Windows operating system
- Python 3.11 or later with a compatible PyTorch release
- Node.js and npm
- Internet connection for initial dependency installation
- Internet connection for the initial MNIST dataset download

An NVIDIA GPU is optional. CPU training is supported.

## Installation Instructions

### Step 1: Extract the Project

Extract the volumes by placing all parts in one directory and extract the first volume using 7-Zip

Example project structure:

FYP_23223413/
- backend/
- docs
- frontend/
- README.md
- .gitignore

### Step 2: Install Backend Dependencies

Open a PowerShell/Terminal window and cd into the backend directory

Install the Python dependencies by running:

py -m pip install -r requirements.txt

### Step 3 (OPTIONAL): NVIDIA GPU Acceleration

For NVIDIA GPU acceleration, install a CUDA-enabled version of PyTorch

Go to this website: https://pytorch.org/get-started/locally/

Run installation command provided by PyTorch

For example, a supported CUDA 13.2 install can use:

py -m pip install torch torchvision --index-url
https://download.pytorch.org/whl/cu132

GPU compatibility depends on the NVIDIA driver, GPU architecture and installed PyTorch build

Check if CUDA is available by running:

py -c "import torch; print('CUDA available:', torch.cuda.is_available())"

If not, the program will use CPU

### Step 4: Start backend

In the same backend PowerShell/Terminal window run:

py -m uvicorn main:app --reload

Do not close this terminal

### Step 5: Install Frontend Dependencies

In a second PowerShell/Terminal window, cd into the frontend folder and run:

npm install

This checks and installs dependencies for the front end

### Step 6: Start the Frontend

In the same PowerShell/Terminal window from the previous step, run:

npm run dev

Open the local address displayed by vite

keep this terminal running as well

## Using the application

Upon opening the local address, you will have the web app open on your preferred browser. 

Now you may select dataset, add CNN layers to the workspace and use the program

Note: there may be errors, this is not the final build


