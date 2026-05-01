from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import models
from ..services.visual_search import visual_service
from pydantic import BaseModel
import json

router = APIRouter()

class ProductCreate(BaseModel):
    name: str
    description: str = None
    category: str = None
    brand: str = None
    price: float
    image_url: str = None
    inventory: int = 0

@router.post("/products")
async def create_product(
    name: str = Form(...),
    description: str = Form(None),
    category: str = Form(None),
    brand: str = Form(None),
    price: float = Form(...),
    image_url: str = Form(None),
    inventory: int = Form(0),
    image_file: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    embedding = None
    if image_file:
        content = await image_file.read()
        embedding = visual_service.generate_embedding(content)
    
    new_product = models.Product(
        name=name,
        description=description,
        category=category,
        brand=brand,
        price=price,
        image_url=image_url,
        inventory=inventory,
        embedding=embedding
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.put("/products/{product_id}")
async def update_product(
    product_id: int,
    name: str = Form(None),
    description: str = Form(None),
    category: str = Form(None),
    brand: str = Form(None),
    price: float = Form(None),
    image_url: str = Form(None),
    inventory: int = Form(None),
    image_file: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if name: product.name = name
    if description: product.description = description
    if category: product.category = category
    if brand: product.brand = brand
    if price: product.price = price
    if image_url: product.image_url = image_url
    if inventory is not None: product.inventory = inventory
    
    if image_file:
        content = await image_file.read()
        product.embedding = visual_service.generate_embedding(content)
        
    db.commit()
    db.refresh(product)
    return product
