import pandas as pd
import numpy as np
from sklearn.decomposition import TruncatedSVD
from sqlalchemy.orm import Session
from ..models import models

class CollaborativeService:
    def get_recommendations(self, user_id: int, db: Session, limit: int = 10):
        # Get all interactions
        events = db.query(models.Event).filter(
            models.Event.event_type.in_(['view', 'click', 'purchase', 'add_to_cart'])
        ).all()
        
        if not events:
            return []
            
        # Map event types to weights
        weights = {
            'view': 1,
            'click': 2,
            'add_to_cart': 3,
            'purchase': 5
        }
        
        data = []
        for e in events:
            data.append({
                'user_id': e.user_id,
                'product_id': e.product_id,
                'rating': weights.get(e.event_type, 1)
            })
            
        df = pd.DataFrame(data)
        # Aggregate ratings for same user-product pairs
        df = df.groupby(['user_id', 'product_id'])['rating'].sum().reset_index()
        
        # Check if user has enough interactions
        user_interactions = df[df['user_id'] == user_id]
        if len(user_interactions) < 5:
            return self.get_popularity_based(db, limit)
            
        # Create user-item matrix
        user_item_matrix = df.pivot(index='user_id', columns='product_id', values='rating').fillna(0)
        
        # Apply SVD
        n_components = min(user_item_matrix.shape[0] - 1, user_item_matrix.shape[1] - 1, 50)
        if n_components < 1:
            return self.get_popularity_based(db, limit)
            
        svd = TruncatedSVD(n_components=n_components)
        matrix_reduced = svd.fit_transform(user_item_matrix)
        
        # Reconstruct matrix
        matrix_reconstructed = np.dot(matrix_reduced, svd.components_)
        
        # Get user index
        try:
            user_idx = user_item_matrix.index.get_loc(user_id)
        except KeyError:
            return self.get_popularity_based(db, limit)
            
        user_ratings = matrix_reconstructed[user_idx]
        
        # Filter out already interacted products
        interacted_products = user_interactions['product_id'].tolist()
        
        # Get top product IDs
        product_ids = user_item_matrix.columns.tolist()
        recommendations = []
        for i, rating in enumerate(user_ratings):
            p_id = product_ids[i]
            if p_id not in interacted_products:
                recommendations.append((p_id, rating))
        
        recommendations.sort(key=lambda x: x[1], reverse=True)
        top_ids = [r[0] for r in recommendations[:limit]]
        
        return db.query(models.Product).filter(models.Product.id.in_(top_ids)).all()

    def get_popularity_based(self, db: Session, limit: int = 10):
        # Count interactions per product
        from sqlalchemy import func
        popular_products = db.query(
            models.Event.product_id, 
            func.count(models.Event.id).label('count')
        ).group_by(models.Event.product_id).order_by(func.count(models.Event.id).desc()).limit(limit).all()
        
        product_ids = [p.product_id for p in popular_products]
        if not product_ids:
            return db.query(models.Product).limit(limit).all()
            
        return db.query(models.Product).filter(models.Product.id.in_(product_ids)).all()

collaborative_service = CollaborativeService()
