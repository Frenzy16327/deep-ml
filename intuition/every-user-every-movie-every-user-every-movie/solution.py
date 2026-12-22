def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    score=[]
    for i in range(len(movies)):
        movie_scr=[]
        
        for j in range(len(tastes[0])):
            prs_scr=0
            for k in range(len(movies[i])):
                genre_score=movies[i,k]*tastes[k,j]
                prs_scr+=genre_score
            movie_scr.append(prs_scr)    
        score.append(movie_scr) 
    return score   

            

