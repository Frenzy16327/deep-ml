def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    Total_score=[]
    
    for i in movies:
        score=0
        for j in range (len(taste)):
            score+=taste[j]*i[j]
        Total_score.append(score)
    return Total_score

