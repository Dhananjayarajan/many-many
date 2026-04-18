from contextlib import asynccontextmanager
from database import database
from fastapi import FastAPI
from routers.articleRouters import router as article_router
from routers.userRouters import router as user_router

async def lifespan(app : FastAPI):
	await database.connect()
	yield
	await database.disconnect()

app = FastAPI(lifespan=lifespan)

app.include_router(article_router)
app.include_router(user_router)




#Step 1 Add database schema for users -> Done
#Step 2 Create a function to find a user with user email -> done
#Step 3 Create a pydantic model for our route -> done
#Step 4 Develop a router to save customer's email and password ->done
#Step 5 Delete the database and test the register route


#Step 6 Password hashing implementation -> done
#Step 7 Delete db again and check the complete register route

#password -> admin@123 cryptographic algorithm "vtcwvtue64672@y723g4@beihbceuyfb"
#password -> admin@123 cryptographic algorithm "cwyudbcwc@cewiebf#E#^b"

#Step 8 Write function to generate jwt ->done
#Step 9 Create login route -> done
#Step 10 Create function to get current user with jwt -> done
#Step 11 Check if login functionality works

#unsecured route -> anyone can visit
#secured route -> authorized people can visit
#instagram -> login -> view post, view comment -> username, password

#Step 12 Link user with article and make routes secure -> done
#Step 13 Delete db again and check the entire functionality