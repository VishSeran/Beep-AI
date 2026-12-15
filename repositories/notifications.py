
from sqlalchemy.orm import Session


class NotificationRepository:
    
    def __init__(self, db:Session):
        self.db = db
        
    