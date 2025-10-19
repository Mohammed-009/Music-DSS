from django.shortcuts import render
from .predict import recommend_music

def home(request):

    #Display the input form and show recommendations.
    
    if request.method == "POST":
        age = int(request.POST.get("age"))
        gender = request.POST.get("gender")

        recommended_genre = recommend_music(age, gender)
        return render(request, "music.html", {"recommended_genre": recommended_genre})
        # return render(request, "recommendation/music.html", {"recommended_genre": recommended_genre})

    # return render(request, "recommendation/music.html")
    return render(request, "music.html")
