from pydantic import BaseModel

class TechCrunchHeadlineArticles(BaseModel):
    
    title: str
    href: str