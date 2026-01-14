from app import db

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50))
    datetime = db.Column(db.String(50))
    platform = db.Column(db.String(50))
    link = db.Column(db.String(200))
    mode = db.Column(db.String(20))
    source = db.Column(db.String(20))

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "datetime": self.datetime,
            "platform": self.platform,
            "link": self.link,
            "mode": self.mode,
            "source": self.source
        }
