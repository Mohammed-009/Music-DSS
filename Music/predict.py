from joblib import load

# Load the trained model
model = load('C:/Users/HP/Desktop/Entertainment/Recommended_music.joblib')

# Genre mapping
genre_mapping = {0: 'Rock', 1: 'Pop', 2: 'Jazz', 3: 'Classical'}

def recommend_music(age, gender):
    
    #Predict the music genre based on age and gender.

    gender_value = 0 if gender.lower() == "male" else 1
    predicted_genre = model.predict([[age, gender_value]])[0]
    return genre_mapping[predicted_genre]
