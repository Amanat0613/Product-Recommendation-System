CREATE DATABASE IF NOT EXISTS recommendation_db;
USE recommendation_db;

CREATE TABLE users (
  id          BIGINT AUTO_INCREMENT PRIMARY KEY,
  email       VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  segment     ENUM('price-sensitive','brand-loyal','trend-follower','bulk-buyer') 
                DEFAULT 'trend-follower',
  preferences JSON,
  created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE products (
  id          BIGINT AUTO_INCREMENT PRIMARY KEY,
  name        VARCHAR(255) NOT NULL,
  description TEXT,
  category    VARCHAR(100),
  brand       VARCHAR(100),
  price       DECIMAL(10,2),
  image_url   VARCHAR(500),
  embedding   JSON,         -- stores list of 512 floats from CLIP
  inventory   INT DEFAULT 0,
  created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE events (
  id          BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id     BIGINT,
  product_id  BIGINT,
  event_type  ENUM('view','click','add_to_cart','purchase','dismiss'),
  event_data    JSON,
  created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE orders (
  id          BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id     BIGINT,
  total_value DECIMAL(10,2),
  created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE order_items (
  id                BIGINT AUTO_INCREMENT PRIMARY KEY,
  order_id          BIGINT,
  product_id        BIGINT,
  quantity          INT,
  price_at_purchase DECIMAL(10,2),
  FOREIGN KEY (order_id) REFERENCES orders(id),
  FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE wishlists (
  user_id     BIGINT,
  product_id  BIGINT,
  created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (user_id, product_id),
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE ratings (
  user_id     BIGINT,
  product_id  BIGINT,
  score       TINYINT CHECK (score BETWEEN 1 AND 5),
  created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (user_id, product_id),
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE offers (
  id           BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id      BIGINT,
  type         VARCHAR(50),
  discount_pct DECIMAL(5,2),
  product_id   BIGINT,
  expires_at   DATETIME,
  claimed      BOOLEAN DEFAULT FALSE,
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE alert_log (
  id          BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id     BIGINT,
  alert_type  VARCHAR(50),
  channel     VARCHAR(20) DEFAULT 'email',
  sent_at     DATETIME DEFAULT CURRENT_TIMESTAMP,
  opened      BOOLEAN DEFAULT FALSE,
  FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE alert_preferences (
  user_id       BIGINT PRIMARY KEY,
  back_in_stock BOOLEAN DEFAULT TRUE,
  price_drop    BOOLEAN DEFAULT TRUE,
  new_arrivals  BOOLEAN DEFAULT TRUE,
  abandoned_cart BOOLEAN DEFAULT TRUE,
  flash_sale    BOOLEAN DEFAULT TRUE,
  FOREIGN KEY (user_id) REFERENCES users(id)
);
