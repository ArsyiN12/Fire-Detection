def load_image(image_path):
    """Load an image from the specified path."""
    import cv2
    image = cv2.imread(image_path)
    return image

def save_results(results, output_path):
    """Save the detection results to the specified output path."""
    import json
    with open(output_path, 'w') as f:
        json.dump(results, f)

def log_message(message, log_file='log.txt'):
    """Log a message to the specified log file."""
    with open(log_file, 'a') as f:
        f.write(message + '\n')