from preprocessing import preprocess_image

def detect_fire(image, model):
    processed_image = preprocess_image(image)
    prediction = model.predict(processed_image)
    return prediction
