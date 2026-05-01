from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.visual_search import visual_service
from ..services.recommender import recommender_service
from ..models import models

router = APIRouter()

@router.post("/image")
async def visual_search(image_file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not image_file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
        
    content = await image_file.read()
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Image too large (max 5MB)")
        
    try:
        query_embedding = visual_service.generate_embedding(content)
        print(f"DEBUG: Generated query embedding of length {len(query_embedding)}")
    except Exception as e:
        print(f"ERROR: Failed to generate embedding: {e}")
        # Fallback if AI analysis fails
        from sqlalchemy import func
        fallback_products = db.query(models.Product).order_by(func.random()).limit(5).all()
        
        def to_dict_simple(p):
            return {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "category": p.category,
                "brand": p.brand,
                "price": float(p.price) if p.price else 0.0,
                "image_url": p.image_url,
                "inventory": p.inventory
            }
        return {"best_match": None, "similar_products": [to_dict_simple(p) for p in fallback_products]}
    
    products_with_embeddings = db.query(models.Product).filter(models.Product.embedding != None).all()
    print(f"DEBUG: Found {len(products_with_embeddings)} products with embeddings")
    
    if not products_with_embeddings:
        # Fallback: if no embeddings, return some random products to keep UI working
        from sqlalchemy import func
        fallback_products = db.query(models.Product).order_by(func.random()).limit(5).all()
        print(f"DEBUG: Returning {len(fallback_products)} fallback products")
        
        def to_dict_simple(p):
            return {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "category": p.category,
                "brand": p.brand,
                "price": float(p.price) if p.price else 0.0,
                "image_url": p.image_url,
                "inventory": p.inventory
            }
            
        return {"best_match": None, "similar_products": [to_dict_simple(p) for p in fallback_products]}
        
    results = []
    for p in products_with_embeddings:
        sim = visual_service.cosine_similarity(query_embedding, p.embedding)
        results.append({"product": p, "similarity": float(sim)})
        
    results.sort(key=lambda x: x["similarity"], reverse=True)
    print(f"DEBUG: Top similarity: {results[0]['similarity'] if results else 'N/A'}")
    
    def to_dict(p):
        return {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "category": p.category,
            "brand": p.brand,
            "price": float(p.price) if p.price else 0.0,
            "image_url": p.image_url,
            "inventory": p.inventory
        }
    
    best_match = None
    if results and results[0]["similarity"] > 0.92:
        best_match = to_dict(results[0]["product"])
        
    similar_products = [to_dict(r["product"]) for r in results[:6]]
    if best_match and similar_products and similar_products[0]["id"] == best_match["id"]:
        similar_products = similar_products[1:6]
    else:
        similar_products = similar_products[:5]
        
    print(f"DEBUG: Returning {len(similar_products)} similar products")
    return {
        "best_match": best_match,
        "similar_products": similar_products
    }
