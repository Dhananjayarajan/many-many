from fastapi import APIRouter, HTTPException

from models.articles import UserArticle, UserArticleIn, ArticleComment, ArticleWithComments, ArticleCommentIn

router = APIRouter()


@router.get("/")
async def root():
	return {"message" : "Hello World!"}

article_table = {}

comment_table={}

def find_article(article_id : int):
	return article_table.get(article_id)

@router.post("/posts", response_model=UserArticle, status_code=201)
async def create_article(article : UserArticleIn):
	data = article.model_dump()
	last_record_id=len(article_table)
	new_post={**data, "id" : last_record_id}
	article_table[last_record_id] = new_post
	return new_post

@router.get("/posts", response_model=list[UserArticle])
async def get_all_articles():
	return list(article_table.values())

@router.post("/comment", response_model=ArticleComment, status_code=201)
async def create_comment(comment : ArticleCommentIn):
	article = find_article(comment.article_id)
	if not article:
		raise HTTPException(status_code=404, detail="Article not found")
	data = comment.model_dump()
	last_record_id=len(comment_table)
	new_comment={**data, "id" : last_record_id}
	comment_table[last_record_id] = new_comment
	return new_comment

@router.get("/article/{article_id}/comment", response_model=list[ArticleComment])
async def get_comment_for_article(article_id : int):
	return [
		comment for comment in comment_table.values() if comment["article_id"] == article_id
	]

@router.get("/article/{article_id}", response_model=ArticleWithComments)
async def get_article_with_comments(article_id : int):
	article = find_article(article_id)
	if not article:
		raise HTTPException(status_code=404, detail="Article not found for the given id")
	return{
		"article" : article,
		"comments" : await get_comment_for_article(article_id)
	}








#write api to comment on particular article
#write api to get all the comments for particular article
#write api to get article with comment

#/article/0/comments
#/article/1/comments