from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
from sqlalchemy.orm import Session
from ..models import models

class ContentBasedService:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')

    def get_similar_products(self, product_id: int, db: Session, limit: int = 5):
        products = db.query(models.Product).all()
        if not products:
            return []
        
        df = pd.DataFrame([{
            'id': p.id,
            'content': f"{p.name} {p.description or ''} {p.category or ''} {p.brand or ''}"
        } for p in products])
        
        tfidf_matrix = self.vectorizer.fit_transform(df['content'])
        
        try:
            idx = df[df['id'] == product_id].index[0]
        except IndexError:
            return []
            
        sim_scores = cosine_similarity(tfidf_matrix[idx], tfidf_matrix).flatten()
        related_indices = sim_scores.argsort()[::-1][1:limit+1]
        
        similar_ids = df.iloc[related_indices]['id'].tolist()
        return db.query(models.Product).filter(models.Product.id.in_(similar_ids)).all()

    def get_user_recommendations(self, user_id: int, db: Session, limit: int = 10):
        # Get user's viewed/clicked products
        user_events = db.query(models.Event).filter(
            models.Event.user_id == user_id,
            models.Event.event_type.in_(['view', 'click', 'purchase'])
        ).all()
        
        if not user_events:
            return []
            
        product_ids = list(set([e.product_id for e in user_events]))
        products = db.query(models.Product).all()
        
        df = pd.DataFrame([{
            'id': p.id,
            'content': f"{p.name} {p.description or ''} {p.category or ''} {p.brand or ''}"
        } for p in products])
        
        tfidf_matrix = self.vectorizer.fit_transform(df['content'])
        
        # Build user profile by averaging tf-idf vectors of products they interacted with
        user_product_indices = df[df['id'].in_(product_ids)].index
        if len(user_product_indices) == 0:
            return []
            
        user_profile = tfidf_matrix[user_product_indices].mean(axis=0)
        user_profile_array = np.asarray(user_profile)
        
        sim_scores = cosine_similarity(user_profile_array, tfidf_matrix).flatten()
        
        # Filter out already seen products
        seen_mask = df['id'].isin(product_ids)
        sim_scores[seen_mask] = -1
        
        top_indices = sim_scores.argsort()[::-1][:limit]
        rec_ids = df.iloc[top_indices]['id'].tolist()
        
        return db.query(models.Product).filter(models.Product.id.in_(rec_ids)).all()

import numpy as np
content_service = ContentBasedService()
