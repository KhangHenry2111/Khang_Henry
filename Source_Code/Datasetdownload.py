import kagglehub

# Download latest version
path = kagglehub.dataset_download("alexanderyyy/pills-detection-dataset")

print("Path to dataset files:", path)