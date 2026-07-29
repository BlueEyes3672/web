-- Laptop catalog schema for LaptopExpertSystem
CREATE DATABASE IF NOT EXISTS laptop_expert
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE laptop_expert;

CREATE TABLE IF NOT EXISTS laptops (
  id VARCHAR(64) PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  brand VARCHAR(64) NOT NULL,
  cpu VARCHAR(128) NOT NULL,
  gpu VARCHAR(128) NOT NULL,
  ram VARCHAR(32) NOT NULL,
  ssd VARCHAR(32) NOT NULL,
  screen DECIMAL(4, 1) NOT NULL,
  battery INT NOT NULL,
  price DECIMAL(6, 2) NOT NULL,
  category VARCHAR(64) NOT NULL,
  image VARCHAR(512) NOT NULL DEFAULT '',
  link VARCHAR(512) NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
