from django.db import models

# Create your models here.

products = [
    {"id": 5, "name": "Headphones", "description": "Wireless headphones", "price": 85, "quantity": 12},
    {"id": 6, "name": "Microphone", "description": "USB microphone", "price": 110, "quantity": 4},
    {"id": 7, "name": "Webcam", "description": "Full HD webcam", "price": 60, "quantity": 0},
    {"id": 8, "name": "SSD", "description": "1 TB solid state drive", "price": 95, "quantity": 8},
    {"id": 9, "name": "HDD", "description": "2 TB hard disk drive", "price": 65, "quantity": 6},
    {"id": 10, "name": "RAM", "description": "16 GB DDR5 memory", "price": 55, "quantity": 15},
    {"id": 11, "name": "Graphics Card", "description": "Gaming graphics card", "price": 450, "quantity": 2},
    {"id": 12, "name": "Processor", "description": "8-core processor", "price": 280, "quantity": 4},
    {"id": 13, "name": "Motherboard", "description": "ATX motherboard", "price": 150, "quantity": 0},
    {"id": 14, "name": "Power Supply", "description": "750W power supply", "price": 90, "quantity": 7},
    {"id": 15, "name": "Computer Case", "description": "ATX computer case", "price": 80, "quantity": 3},
    {"id": 16, "name": "Mouse Pad", "description": "Large gaming mouse pad", "price": 15, "quantity": 20},
    {"id": 17, "name": "USB Hub", "description": "4-port USB hub", "price": 20, "quantity": 10},
    {"id": 18, "name": "Speakers", "description": "Desktop speakers", "price": 45, "quantity": 0},
    {"id": 19, "name": "Gamepad", "description": "Wireless game controller", "price": 50, "quantity": 6},
    {"id": 20, "name": "Router", "description": "Wi-Fi router", "price": 75, "quantity": 2},
]

def get_all():
    return products
