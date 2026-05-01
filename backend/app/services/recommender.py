from sqlalchemy.orm import Session
from sqlalchemy import func
from .collaborative import collaborative_service
from .content_based import content_service
from .visual_search import visual_service
from ..config import settings
from ..models import models
import numpy as np

class RecommenderService:
    def get_personalized_recommendations(self, user_id: int, db: Session, limit: int = 20):
        weights = settings.RECOMMENDATION_WEIGHTS
        
        # 1. Collaborative Filtering
        collab_recs = collaborative_service.get_recommendations(user_id, db, limit=limit*2)
        
        # 2. Content-Based Filtering
        content_recs = content_service.get_user_recommendations(user_id, db, limit=limit*2)
        
        # 3. Visual Similarity (Based on last viewed/purchased product)
        visual_recs = []
        last_event = db.query(models.Event).filter(
            models.Event.user_id == user_id,
            models.Event.event_type.in_(['view', 'purchase'])
        ).order_by(models.Event.created_at.desc()).first()
        
        if last_event:
            product = db.query(models.Product).filter(models.Product.id == last_event.product_id).first()
            if product and product.embedding:
                visual_recs = self.get_visually_similar(product.embedding, db, limit=limit*2)

        # Blending logic
        scores = {}
        
        def update_scores(recs, weight):
            for i, p in enumerate(recs):
                # Rank-based scoring (simple)
                score = weight * (1.0 / (i + 1))
                if p.id in scores:
                    scores[p.id]['score'] += score
                else:
                    scores[p.id] = {'product': p, 'score': score}

        update_scores(collab_recs, weights.get('collaborative', 0.4))
        update_scores(content_recs, weights.get('content', 0.35))
        update_scores(visual_recs, weights.get('visual', 0.25))
        
        # Convert to list and sort
        final_recs = sorted(scores.values(), key=lambda x: x['score'], reverse=True)
        
        # Diversity filter: max 3 from same category
        seen_categories = {}
        diverse_recs = []
        for item in final_recs:
            p = item['product']
            cat = p.category or 'unknown'
            if seen_categories.get(cat, 0) < 3:
                diverse_recs.append(p)
                seen_categories[cat] = seen_categories.get(cat, 0) + 1
            if len(diverse_recs) >= limit:
                break
                
        # Fallback: If no personalized recommendations, return random products
        if not diverse_recs:
            diverse_recs = db.query(models.Product).order_by(func.random()).limit(limit).all()
                
        return diverse_recs

    def get_visually_similar(self, query_embedding, db: Session, limit: int = 5):
        products = db.query(models.Product).filter(models.Product.embedding != None).all()
        if not products:
            return []
            
        results = []
        for p in products:
            sim = visual_service.cosine_similarity(query_embedding, p.embedding)
            results.append((p, sim))
            
        results.sort(key=lambda x: x[1], reverse=True)
        return [r[0] for r in results[:limit]]

recommender_service = RecommenderService()
