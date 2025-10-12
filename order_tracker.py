"""
Order Tracking System
Manages order creation and tracking
"""
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json
import random
import string
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_ORDERS_PATH = BASE_DIR / "data" / "orders.json"


class OrderStatus:
    """Order status constants"""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class OrderTracker:
    """Manages order tracking"""

    def __init__(self, storage_path: Optional[str] = None):
        """Initialize order tracker"""
        self.storage_path = Path(storage_path) if storage_path else DEFAULT_ORDERS_PATH
        self.orders = self._load_orders()
    
    def _load_orders(self) -> Dict:
        """Load orders from storage"""
        if self.storage_path.exists():
            try:
                with self.storage_path.open('r', encoding='utf-8') as file_handle:
                    return json.load(file_handle)
            except Exception:
                return {}
        return {}
    
    def _save_orders(self):
        """Save orders to storage"""
        try:
            with self.storage_path.open('w', encoding='utf-8') as file_handle:
                json.dump(self.orders, file_handle, ensure_ascii=False, indent=2)
        except Exception as exc:
            print(f"Error saving orders: {exc}")
    
    def _generate_order_id(self) -> str:
        """Generate unique order ID"""
        timestamp = datetime.now().strftime('%Y%m%d')
        random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        return f"ORD-{timestamp}-{random_part}"
    
    def create_order(self, user_id: str, items: List[Dict], 
                    customer_info: Dict = None) -> Dict:
        """
        Create a new order
        
        Args:
            user_id: Customer user ID
            items: List of order items (product_id, quantity, size)
            customer_info: Customer information (name, phone, address)
            
        Returns:
            Order data
        """
        order_id = self._generate_order_id()
        
        # Calculate total
        total = sum(item.get('price', 0) * item.get('quantity', 1) for item in items)
        
        order = {
            'order_id': order_id,
            'user_id': user_id,
            'items': items,
            'customer_info': customer_info or {},
            'status': OrderStatus.PENDING,
            'total': total,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
            'status_history': [{
                'status': OrderStatus.PENDING,
                'timestamp': datetime.now().isoformat(),
                'note': 'تم إنشاء الطلب'
            }]
        }
        
        self.orders[order_id] = order
        self._save_orders()
        
        return order
    
    def get_order(self, order_id: str) -> Optional[Dict]:
        """
        Get order by ID
        
        Args:
            order_id: Order identifier
            
        Returns:
            Order data or None
        """
        return self.orders.get(order_id)
    
    def update_order_status(self, order_id: str, status: str, note: str = None):
        """
        Update order status
        
        Args:
            order_id: Order identifier
            status: New status
            note: Optional note
        """
        if order_id not in self.orders:
            return
        
        self.orders[order_id]['status'] = status
        self.orders[order_id]['updated_at'] = datetime.now().isoformat()
        
        # Add to status history
        self.orders[order_id]['status_history'].append({
            'status': status,
            'timestamp': datetime.now().isoformat(),
            'note': note or self._get_status_message(status)
        })
        
        self._save_orders()
    
    def _get_status_message(self, status: str) -> str:
        """Get status message in Arabic"""
        messages = {
            OrderStatus.PENDING: 'في انتظار التأكيد',
            OrderStatus.CONFIRMED: 'تم تأكيد الطلب',
            OrderStatus.PROCESSING: 'جاري تجهيز الطلب',
            OrderStatus.SHIPPED: 'تم شحن الطلب',
            OrderStatus.DELIVERED: 'تم توصيل الطلب',
            OrderStatus.CANCELLED: 'تم إلغاء الطلب'
        }
        return messages.get(status, 'تم تحديث حالة الطلب')
    
    def get_order_tracking_info(self, order_id: str) -> str:
        """
        Get formatted tracking information
        
        Args:
            order_id: Order identifier
            
        Returns:
            Formatted tracking info
        """
        order = self.get_order(order_id)
        
        if not order:
            return f"❌ رقم الطلب {order_id} غير موجود.\nمتأكد من رقم الطلب؟"
        
        status_emoji = {
            OrderStatus.PENDING: '⏳',
            OrderStatus.CONFIRMED: '✅',
            OrderStatus.PROCESSING: '📦',
            OrderStatus.SHIPPED: '🚚',
            OrderStatus.DELIVERED: '🎉',
            OrderStatus.CANCELLED: '❌'
        }
        
        current_status = order.get('status')
        emoji = status_emoji.get(current_status, '📋')
        
        info = f"{emoji} معلومات الطلب #{order_id}\n\n"
        info += f"📅 تاريخ الطلب: {self._format_date(order.get('created_at'))}\n"
        info += f"💰 المبلغ الإجمالي: {order.get('total')} جنيه\n"
        info += f"📊 الحالة الحالية: {self._get_status_message(current_status)}\n\n"
        
        # Show items
        info += "📦 المنتجات:\n"
        for i, item in enumerate(order.get('items', []), 1):
            info += f"{i}. {item.get('name', 'منتج')} "
            info += f"(المقاس: {item.get('size', 'N/A')}, "
            info += f"الكمية: {item.get('quantity', 1)})\n"
        
        # Show tracking history
        history = order.get('status_history', [])
        if len(history) > 1:
            info += "\n📍 تاريخ الشحن:\n"
            for record in history:
                date = self._format_date(record.get('timestamp'))
                note = record.get('note', '')
                info += f"• {date}: {note}\n"
        
        # Estimated delivery
        if current_status in [OrderStatus.CONFIRMED, OrderStatus.PROCESSING, OrderStatus.SHIPPED]:
            estimated = self._estimate_delivery(order.get('created_at'))
            info += f"\n📅 التوصيل المتوقع: {estimated}"
        
        return info
    
    def _format_date(self, iso_date: str) -> str:
        """Format ISO date to Arabic-friendly format"""
        try:
            dt = datetime.fromisoformat(iso_date)
            return dt.strftime('%Y/%m/%d %H:%M')
        except:
            return iso_date
    
    def _estimate_delivery(self, order_date: str) -> str:
        """Estimate delivery date"""
        try:
            dt = datetime.fromisoformat(order_date)
            estimated = dt + timedelta(days=5)
            return estimated.strftime('%Y/%m/%d')
        except:
            return "3-5 أيام عمل"
    
    def get_user_orders(self, user_id: str) -> List[Dict]:
        """
        Get all orders for a user
        
        Args:
            user_id: User identifier
            
        Returns:
            List of user's orders
        """
        return [
            order for order in self.orders.values()
            if order.get('user_id') == user_id
        ]
    
    def get_orders_by_status(self, status: str) -> List[Dict]:
        """
        Get all orders with specific status
        
        Args:
            status: Order status
            
        Returns:
            List of orders
        """
        return [
            order for order in self.orders.values()
            if order.get('status') == status
        ]
    
    def cancel_order(self, order_id: str, reason: str = None):
        """
        Cancel an order
        
        Args:
            order_id: Order identifier
            reason: Cancellation reason
        """
        if order_id in self.orders:
            current_status = self.orders[order_id].get('status')
            
            # Can only cancel pending or confirmed orders
            if current_status in [OrderStatus.PENDING, OrderStatus.CONFIRMED]:
                note = f"تم الإلغاء{': ' + reason if reason else ''}"
                self.update_order_status(order_id, OrderStatus.CANCELLED, note)
                return True
        
        return False
