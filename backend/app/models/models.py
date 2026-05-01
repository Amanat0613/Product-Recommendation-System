from sqlalchemy import Column, Integer, String, Text, Numeric, DateTime, ForeignKey, JSON, Enum, Boolean, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from ..database import Base

class UserSegment(str, enum.Enum):
    PRICE_SENSITIVE = "price-sensitive"
    BRAND_LOYAL = "brand-loyal"
    TREND_FOLLOWER = "trend-follower"
    BULK_BUYER = "bulk-buyer"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    segment = Column(Enum(UserSegment), default=UserSegment.TREND_FOLLOWER)
    preferences = Column(JSON)
    created_at = Column(DateTime, server_default=func.now())

    events = relationship("Event", back_populates="user")
    orders = relationship("Order", back_populates="user")
    wishlist = relationship("Wishlist", back_populates="user")
    ratings = relationship("Rating", back_populates="user")
    offers = relationship("Offer", back_populates="user")
    alert_logs = relationship("AlertLog", back_populates="user")
    alert_preferences = relationship("AlertPreference", back_populates="user", uselist=False)

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    category = Column(String(100))
    brand = Column(String(100))
    price = Column(Numeric(10, 2))
    image_url = Column(String(500))
    embedding = Column(JSON)
    inventory = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())

    events = relationship("Event", back_populates="product")
    order_items = relationship("OrderItem", back_populates="product")
    wishlisted_by = relationship("Wishlist", back_populates="product")
    rated_by = relationship("Rating", back_populates="product")
    offers = relationship("Offer", back_populates="product")

class EventType(str, enum.Enum):
    VIEW = "view"
    CLICK = "click"
    ADD_TO_CART = "add_to_cart"
    PURCHASE = "purchase"
    DISMISS = "dismiss"

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    event_type = Column(Enum(EventType))
    event_data = Column(JSON)
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="events")
    product = relationship("Product", back_populates="events")

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    total_value = Column(Numeric(10, 2))
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="orders")
    items = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)
    price_at_purchase = Column(Numeric(10, 2))

    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")

class Wishlist(Base):
    __tablename__ = "wishlists"
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="wishlist")
    product = relationship("Product", back_populates="wishlisted_by")

class Rating(Base):
    __tablename__ = "ratings"
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), primary_key=True)
    score = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())
    __table_args__ = (CheckConstraint('score >= 1 AND score <= 5'),)

    user = relationship("User", back_populates="ratings")
    product = relationship("Product", back_populates="rated_by")

class Offer(Base):
    __tablename__ = "offers"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    type = Column(String(50))
    discount_pct = Column(Numeric(5, 2))
    product_id = Column(Integer, ForeignKey("products.id"))
    expires_at = Column(DateTime)
    claimed = Column(Boolean, default=False)

    user = relationship("User", back_populates="offers")
    product = relationship("Product", back_populates="offers")

class AlertLog(Base):
    __tablename__ = "alert_log"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    alert_type = Column(String(50))
    channel = Column(String(20), default="email")
    sent_at = Column(DateTime, server_default=func.now())
    opened = Column(Boolean, default=False)

    user = relationship("User", back_populates="alert_logs")

class AlertPreference(Base):
    __tablename__ = "alert_preferences"
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    back_in_stock = Column(Boolean, default=True)
    price_drop = Column(Boolean, default=True)
    new_arrivals = Column(Boolean, default=True)
    abandoned_cart = Column(Boolean, default=True)
    flash_sale = Column(Boolean, default=True)

    user = relationship("User", back_populates="alert_preferences")
