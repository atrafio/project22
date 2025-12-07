class Movie(Base):
    __tablename__ = "movies"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text)
    year = Column(Integer, nullable=False)
    genre = Column(String(100), nullable=False)
    director = Column(String(255))
    rating = Column(Float, default=0.0)
    duration = Column(Integer)  # в минутах
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)