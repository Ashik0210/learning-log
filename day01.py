def pack_shipment(total_items, box_capacity):
    if box_capacity <= 0 or total_items < 0:
        return None
    full_boxes = total_items // box_capacity
    leftover_items = total_items % box_capacity
    return full_boxes, leftover_items

print(pack_shipment(25, 6))
print(pack_shipment(12, 4))
print(pack_shipment(5, 0))

def classify_orders(order_values, threshold):
    if not order_values:
        return (0, 0, 0.0)

    high_count = 0
    low_count = 0
    total_value = 0
        
    for order in order_values:
        total_value = total_value + order

        if order >= threshold:
            high_count = high_count + 1
        else:
            low_count = low_count + 1
        
    average_value = total_value / len(order_values)
    
    return high_count, low_count, average_value

print(classify_orders([10, 25, 40, 15], 20))
print(classify_orders([50, 60], 100))
print(classify_orders([], 20))
