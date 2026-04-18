from pydantic import BaseModel

class UserArticleIn(BaseModel):
	body:str


class UserArticle(UserArticleIn):
	id:int
	user_id:int

class ArticleCommentIn(BaseModel):
	body : str
	article_id: int

class ArticleComment(ArticleCommentIn):
	id : int
	user_id:int

class ArticleWithComments(BaseModel):
	article:UserArticle
	comments:list[ArticleComment]