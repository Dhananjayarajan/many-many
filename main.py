from fastapi import FastAPI
from routers.articleRouters import router as article_router

app = FastAPI()

app.include_router(article_router)








#Create a post method to post content for our article and save it in our database
#It will receive some info from client
#It will check the data type 
#then it will save it in Dictionary

#{body : "some text", id : we will generate}


#create a get method to view all the articles
#we are going to save it in Dictionary instead of directly saving it in databse
#we will refactor all our code