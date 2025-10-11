# API Documentation

## Base URL
```
http://localhost:5000
```

## External API Integration

This chatbot supports integration with external product APIs. The `product_api.py` module provides a flexible client that supports:

### Authentication Methods:
- **Bearer Token**: Use `api_key` parameter for standard Bearer token authentication
- **X-API-PASSWORD**: Use `api_password` parameter for password-based header authentication

### Supported Endpoints:
- **GET /products**: Retrieve all products
- **GET /products/{id}**: Get specific product details
- **POST /filter-products**: Advanced product filtering (for external APIs)

### Example: External API Integration (e.g., bww-store.com)

```python
from product_api import ProductAPI

# Initialize with API password for external service
api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='your_password')

# Filter products by multiple criteria
result = api.filter_products(
    colors=['أحمر', 'أزرق'],
    sizes=['M', 'L', 'XL'],
    search='قميص',
    material='قطن'
)

products = result.get('products', [])
```

**POST /filter-products** supports the following filters:
- `colors`: List of color names (e.g., ['أحمر', 'أزرق', 'أخضر'])
- `search`: Search query string
- `product_code`: Specific product code
- `sizes`: List of sizes (e.g., ['S', 'M', 'L', 'XL'])
- `material`: Material type filter (e.g., 'قطن', 'بوليستر')
- `sku_code`: SKU code filter

**Request Headers:**
```
Accept: application/json
Content-Type: application/json
X-API-PASSWORD: your_api_password
Accept-Language: ar
```

**Request Body Example:**
```json
{
  "colors": ["أحمر", "أزرق"],
  "sizes": ["M", "L"],
  "search": "قميص",
  "material": "قطن"
}
```

**Response Example:**
```json
{
  "success": true,
  "products": [
    {
      "product_id": "TS001",
      "name": "قميص أحمر قطن",
      "price": 350,
      "color": "أحمر",
      "sizes_available": ["M", "L", "XL"],
      "material": "قطن",
      "rating": 4.5,
      "category": "قمصان"
    }
  ]
}
```

---

## Endpoints

### 1. Health Check
**GET** `/`

Check if the API is running.

**Response:**
```json
{
  "status": "active",
  "service": "E-commerce Chatbot API",
  "version": "1.0.0"
}
```

---

### 2. Chat with Bot
**POST** `/chat`

Send a message to the chatbot.

**Request Body:**
```json
{
  "user_id": "user123",
  "message": "بكام التيشيرت؟",
  "platform": "facebook"
}
```

**Response:**
```json
{
  "user_id": "user123",
  "response": {
    "type": "products",
    "text": "📦 تيشيرت قطن أبيض...",
    "products": [...]
  },
  "platform": "facebook"
}
```

---

### 3. Get Products
**GET** `/products`

Get all products or search/filter products.

**Query Parameters:**
- `q` (optional): Search query
- `category` (optional): Filter by category
- `min_price` (optional): Minimum price
- `max_price` (optional): Maximum price

**Examples:**
```
GET /products
GET /products?q=تيشيرت
GET /products?category=T-shirts
GET /products?min_price=300&max_price=500
```

**Response:**
```json
{
  "products": [
    {
      "product_id": "TS001",
      "name": "تيشيرت قطن أبيض كلاسيك",
      "price": 350,
      "sizes_available": ["M", "L", "XL"],
      "stock_quantity": {...},
      "image_url": "...",
      "category": "T-shirts",
      "tags": [...]
    }
  ]
}
```

---

### 4. Get Product by ID
**GET** `/products/<product_id>`

Get details of a specific product.

**Example:**
```
GET /products/TS001
```

**Response:**
```json
{
  "product": {
    "product_id": "TS001",
    "name": "تيشيرت قطن أبيض كلاسيك",
    "price": 350,
    ...
  }
}
```

---

### 5. Check Product Availability
**GET** `/products/<product_id>/availability`

Check if a product is available.

**Query Parameters:**
- `size` (optional): Specific size to check

**Example:**
```
GET /products/TS001/availability?size=L
```

**Response:**
```json
{
  "available": true,
  "quantity": 18,
  "size": "L",
  "product_name": "تيشيرت قطن أبيض كلاسيك",
  "message": "متوفر 18 قطعة"
}
```

---

### 6. Get Recommendations
**GET** `/recommendations/<user_id>`

Get personalized product recommendations.

**Query Parameters:**
- `limit` (optional, default: 5): Number of recommendations

**Example:**
```
GET /recommendations/user123?limit=3
```

**Response:**
```json
{
  "recommendations": [
    {
      "product_id": "TS001",
      "name": "تيشيرت قطن أبيض كلاسيك",
      ...
    }
  ]
}
```

---

### 7. Create Order
**POST** `/orders`

Create a new order.

**Request Body:**
```json
{
  "user_id": "user123",
  "items": [
    {
      "product_id": "TS001",
      "name": "تيشيرت قطن أبيض",
      "quantity": 2,
      "size": "L",
      "price": 350
    }
  ],
  "customer_info": {
    "name": "أحمد محمد",
    "phone": "01234567890",
    "address": "القاهرة، مصر"
  }
}
```

**Response:**
```json
{
  "order": {
    "order_id": "ORD-20231201-ABC123",
    "user_id": "user123",
    "items": [...],
    "status": "pending",
    "total": 700,
    "created_at": "2023-12-01T10:00:00",
    ...
  }
}
```

---

### 8. Track Order
**GET** `/orders/<order_id>`

Track an order's status.

**Example:**
```
GET /orders/ORD-20231201-ABC123
```

**Response:**
```json
{
  "tracking_info": "🚚 معلومات الطلب #ORD-20231201-ABC123\n\n..."
}
```

---

### 9. Get/Update Lead
**GET/PUT** `/leads/<user_id>`

Get or update lead information.

**GET Example:**
```
GET /leads/user123
```

**PUT Example:**
```json
{
  "stage": "interested",
  "labels": ["hot", "vip"]
}
```

**Response:**
```json
{
  "lead": {
    "user_id": "user123",
    "stage": "interested",
    "labels": ["hot", "vip"],
    ...
  }
}
```

---

### 10. Get Lead Statistics
**GET** `/leads/stats`

Get overall lead statistics.

**Response:**
```json
{
  "statistics": {
    "total_leads": 50,
    "by_stage": {
      "new": 10,
      "interested": 20,
      "converted": 15
    },
    "by_label": {
      "hot": 5,
      "warm": 15
    },
    "by_platform": {
      "facebook": 20,
      "instagram": 15,
      "whatsapp": 15
    }
  }
}
```

---

### 11. Facebook Messenger Webhook
**GET/POST** `/webhook/facebook`

Facebook Messenger webhook for receiving messages.

**GET**: Webhook verification
**POST**: Receive messages from Facebook

---

### 12. Instagram Webhook
**GET/POST** `/webhook/instagram`

Instagram webhook for receiving messages and comments.

---

### 13. WhatsApp Webhook
**GET/POST** `/webhook/whatsapp`

WhatsApp webhook for receiving messages.

---

## Error Responses

All endpoints return appropriate HTTP status codes:

- `200 OK`: Success
- `201 Created`: Resource created
- `400 Bad Request`: Invalid request
- `403 Forbidden`: Forbidden
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

**Error Response Format:**
```json
{
  "error": "Error message description"
}
```
