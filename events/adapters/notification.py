# # Import necessary libraries
# import customtkinter as ctk  # A modern, custom-themed version of Tkinter
# from tkinter import ttk, messagebox  # Standard Tkinter widgets and message boxes
# import requests  # Used for making HTTP requests to the REST API
# from datetime import datetime  # For getting the current time for status updates
# import threading  # To run the WebSocket client in a separate thread
# import time  # For adding a delay in the WebSocket reconnection logic
# import websocket  # Client library for WebSocket communication
# import json  # To parse JSON data from the WebSocket and API responses
# import subprocess  # To run external commands (not used in this specific code)
# import sys  # For system-specific parameters and functions (not directly used here)
# from local_store import LocalOrderStore  # A hypothetical local data store (not fully implemented in the provided code)

# ROBOT_TOKEN = "supersecretrobotkey123"
# API_URL = "https://gp-robo.onrender.com/api/pending_orders/"  # The API endpoint to fetch pending orders

# class RobotNotificationInterface:
#     # This is the main class for the application.
#     def __init__(self, root):
#         # Constructor method to initialize the application and its state.
#         self.root = root  # The main Tkinter window
#         self.root.title("🤖 Kitchen Orders")  # Set the window title
#         self.root.geometry("800x600")  # Set the initial window size
#         self.local_store = LocalOrderStore()  # Initialize the local data store
        
#         # Configure the custom Tkinter appearance mode and color theme.
#         ctk.set_appearance_mode("light")
#         ctk.set_default_color_theme("blue")
        
#         # Define a dictionary of colors for a consistent UI theme.
#         self.colors = {
#             'primary': "#2E8B57",   # A shade of green for the main theme
#             'secondary': "#FF6B35", # A shade of orange for accents
#             'success': "#32CD32",   # Green for success status
#             'warning': "#FFD700",   # Yellow for warnings or loading states
#             'danger': "#DC143C",    # Red for errors or critical actions
#             'neutral': "#708090",   # Gray for neutral elements
#             'background': "#F8F9FA",# A light gray for the main background
#             'card': "#FFFFFF"      # White for card-like elements
#         }

#         # Initialize state variables
#         self.orders = []  # List to hold pending order data
#         self.notification_count = 0  # Counter for pending orders
#         self.notification_panel_open = False  # Flag to track if the order panel is open
#         self.delivery_in_progress = False  # Flag to prevent multiple deliveries at once
#         self.notification_window = None  # Keep track of the panel window instance
        
#         # Set up the main GUI elements
#         self.create_main_interface()
#         self.start_ws()  # Start the WebSocket connection in a separate thread
#         self.fetch_orders() # Initial fetch to get all pending orders on startup

#     # --------------------- Websocket listener -------------------------
#     def start_ws(self):
#         def on_message(ws, message):
#             data = json.loads(message)
#             event_type = data.get("type")
#             payload = data.get("data", {})

#             if event_type == "new_order":
#                 print(f'New order received: {payload}')
#                 self.root.after(0, lambda: self.add_new_order(payload))
#             elif event_type == "order_status_update":
#                 order_id = payload.get("id")
#                 delivery_status = payload.get('status','')
#                 self.update_order_status(order_id, delivery_status)
#         def on_error(ws, error):
#             # Handles WebSocket errors.
#             print("WebSocket error:", error)
#             self.root.after(0, lambda: self.update_status("❌ WebSocket Disconnected", "error"))

#         def on_close(ws, close_status_code, close_msg):
#             # Handles WebSocket closure.
#             print("WebSocket closed")
#             self.root.after(0, lambda: self.update_status("❌ WebSocket Disconnected", "error"))

#         def run_ws():
#             # This is the main function that runs in a separate thread.
#             # It creates and runs the WebSocket connection.
#             ws = websocket.WebSocketApp(
#                 "wss://gp-robo.onrender.com/ws/orders/",
#                 on_message=on_message,
#                 on_error=on_error,
#                 on_close=on_close
#             )
#             # An infinite loop with reconnection logic to keep the connection alive.
#             while True:
#                 try:
#                     ws.run_forever(reconnect=5)
#                 except Exception as e:
#                     print(f"WebSocket connection failed: {e}. Retrying in 5 seconds...")
#                     time.sleep(5)

#         # Start the `run_ws` function in a new daemon thread.
#         # `daemon=True` ensures the thread closes when the main program exits.
#         threading.Thread(target=run_ws, daemon=True).start()
#     # Create a new function to handle adding an order to the Treeview
#     def add_order_to_treeview(self, order):
#         order_id = order.get('id', 'N/A')
#         table_number = f"Table {order.get('table_number', 'N/A')}"
#         items = order.get('items', [])
#         items_text = ", ".join([f"{item.get('food_item', 'Unknown')}" for item in items[:2]])
#         if len(items) > 2:
#             items_text += f" +{len(items)-2} more"
#         total_qty = sum(item.get('quantity', 0) for item in items)
#         delivery_status = order.get('delivery_status', 'PENDING')
#         tag = delivery_status.lower()
        
#         # Check if the row already exists to avoid duplicates
#         existing_items = self.tree.get_children()
#         for item_id in existing_items:
#             if self.tree.item(item_id, 'values')[0] == f"#{order_id}":
#                 self.tree.delete(item_id)
#                 break
                
#         self.tree.insert(
#             "", "end",
#             values=(
#                 f"#{order_id}",
#                 table_number,
#                 items_text,
#                 total_qty,
#                 delivery_status.upper(),
#                 "Double-click"
#             ),
#             tags=(tag,)
#         )

#     def add_new_order(self, order_data):
#         # Check if the order already exists to avoid duplicates
#         if not any(o['id'] == order_data['id'] for o in self.orders):
#             self.orders.append(order_data)
#             self.update_badge(len(self.orders))
            
#         # If the notification panel is open, update the Treeview directly
#         if self.notification_panel_open:
#             self.add_order_to_treeview(order_data)
            
#         # Always update the info label
#         if self.notification_panel_open:
#             self.info_label.configure(text=f"📊 Total Orders: {len(self.orders)} | Double-click to view details")

#     def remove_order(self, order_id):
#         # Removes an order from the list by its ID.
#         self.orders = [o for o in self.orders if o["id"] != order_id]
#         self.update_badge(len(self.orders))
#         if self.notification_panel_open:
#             self.populate_orders()
#     def update_order_status(self, order_id, status):
#         # This helper function ensures the update runs on the main thread.
#         def _update():
#             order_exists = any(o['id'] == order_id for o in self.orders)
            
#             # Check if the status is 'COMPLETED'
#             if status.upper() == 'COMPLETED':
#                 # Remove the completed order from the list
#                 self.orders = [o for o in self.orders if o['id'] != order_id]
                
#                 # If the notification panel is open, update it to remove the order
#                 if self.notification_panel_open:
#                     # Remove the order directly from the Treeview
#                     for item in self.tree.get_children():
#                         if self.tree.item(item, 'values')[0].replace('#', '') == str(order_id):
#                             self.tree.delete(item)
#                             break
                    
#                     # Update the info label and badge
#                     self.update_badge(len(self.orders))
#                     self.info_label.configure(text=f"📊 Total Orders: {len(self.orders)} | Double-click to view details")

#             else:
#                 # For any other status, update the existing order in the list
#                 for order in self.orders:
#                     if order['id'] == order_id:
#                         order['delivery_status'] = status
#                         break
                
#                 # If the order didn't exist, fetch all orders again
#                 if not order_exists:
#                     self.fetch_orders()
                
#                 # If the panel is open, refresh the view
#                 if self.notification_panel_open:
#                     self.populate_orders()

#         # Schedule the update to run on the main thread
#         self.root.after(0, _update)
#     # def update_order_status(self, order_id, status):
#     #     # Updates the status of an existing order.
#     #     def _update():
#     #         # Helper function to run on the main thread.
#     #         order_exists = any(o['id'] == order_id for o in self.orders)
            
#     #         if status.upper() == 'COMPLETED':
#     #             self.orders = [o for o in self.orders if o['id'] != order_id]
#     #         else:
#     #             for order in self.orders:
#     #                 if order['id'] == order_id:
#     #                     order['delivery_status'] = status
#     #                     break
#     #             if not order_exists:
#     #                 self.fetch_orders()
            
#     #         self.update_badge(len(self.orders))
#     #         if self.notification_panel_open:
#     #             self.populate_orders()

#     #     self.root.after(0, _update)

#     # -------------------- Main Interface -------------------- #
#     def create_main_interface(self):
#         # This section builds the main window's layout and widgets.
#         # It uses CTkFrame to create different sections (header, content).
#         main_frame = ctk.CTkFrame(
#             self.root,
#             corner_radius=0,
#             fg_color=self.colors['background']
#         )
#         main_frame.pack(fill="both", expand=True)

#         header_frame = ctk.CTkFrame(
#             main_frame,
#             corner_radius=0,
#             fg_color=self.colors['primary'],
#             height=80
#         )
#         header_frame.pack(fill="x", padx=0, pady=0)
#         header_frame.pack_propagate(False)

#         title_label = ctk.CTkLabel(
#             header_frame,
#             text="🍽️ KITCHEN ORDERS",
#             font=("Arial", 28, "bold"),
#             text_color="white"
#         )
#         title_label.pack(side="left", padx=30, pady=20)

#         self.status_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
#         self.status_frame.pack(side="right", padx=30, pady=20)
        
#         self.connection_dot = ctk.CTkLabel(
#             self.status_frame,
#             text="●",
#             font=("Arial", 20),
#             text_color=self.colors['success']
#         )
#         self.connection_dot.pack(side="left")
        
#         self.connection_label = ctk.CTkLabel(
#             self.status_frame,
#             text="CONNECTED",
#             font=("Arial", 12, "bold"),
#             text_color="white"
#         )
#         self.connection_label.pack(side="left", padx=(5, 0))

#         content_frame = ctk.CTkFrame(
#             main_frame,
#             corner_radius=0,
#             fg_color="transparent"
#         )
#         content_frame.pack(fill="both", expand=True, padx=30, pady=30)

#         overview_card = ctk.CTkFrame(
#             content_frame,
#             corner_radius=15,
#             fg_color=self.colors['card'],
#             border_width=1,
#             border_color="#E0E0E0"
#         )
#         overview_card.pack(fill="x", pady=(0, 20))


#         buttons_frame = ctk.CTkFrame(overview_card, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=(0, 25))

#         self.view_orders_btn = ctk.CTkButton(
#             buttons_frame,
#             text="📋 VIEW ALL ORDERS",
#             font=("Arial", 18, "bold"),
#             fg_color=self.colors['primary'],
#             hover_color="#236B47",
#             corner_radius=10,
#             height=60,
#             command=self.toggle_notification_panel  # Call `toggle_notification_panel` when clicked.
#         )
#         self.view_orders_btn.pack(side="left", fill="x", expand=True)
        
#         self.last_update_frame = ctk.CTkFrame(
#             content_frame,
#             corner_radius=10,
#             fg_color=self.colors['neutral'],
#             height=50
#         )
#         self.last_update_frame.pack(fill="x")
#         self.last_update_frame.pack_propagate(False)

#         self.status_label = ctk.CTkLabel(
#             self.last_update_frame,
#             text="🕒 Ready to serve • Last updated: Never",
#             font=("Arial", 14),
#             text_color="white"
#         )
#         self.status_label.pack(expand=True)

#     # -------------------- Notification Panel -------------------- #
#     def create_notification_panel(self):
#         # Creates a new top-level window for the order list.
#         if getattr(self, "notification_window", None) is not None and self.notification_window.winfo_exists():
#             self.notification_window.lift() # Bring the window to the front if it already exists.
#             return

#         self.notification_window = ctk.CTkToplevel(self.root)
#         self.notification_window.title("📋 Kitchen Orders")
#         self.notification_window.geometry("1000x700")

#         self.notification_window.protocol("WM_DELETE_WINDOW", self.close_notification_panel) # Handle window close event.
        
#         header_frame = ctk.CTkFrame(
#             self.notification_window,
#             corner_radius=0,
#             fg_color=self.colors['primary'],
#             height=70
#         )
#         header_frame.pack(fill="x")
#         header_frame.pack_propagate(False)

#         title_label = ctk.CTkLabel(
#             header_frame,
#             text="📋 TODAY'S ORDERS",
#             font=("Arial", 24, "bold"),
#             text_color="white"
#         )
#         title_label.pack(side="left", padx=30, pady=20)
        
#         # --- START FIX: Add the refresh button back ---
#         refresh_btn = ctk.CTkButton(
#             header_frame,
#             text="🔄 REFRESH",
#             font=("Arial", 14, "bold"),
#             fg_color="#4F9D69",
#             hover_color="#3E7D53",
#             corner_radius=8,
#             height=40,
#             width=80,
#             command=self.fetch_orders  # Call the fetch_orders method to refresh the list
#         )
#         refresh_btn.pack(side="right", padx=(0, 10), pady=15)
#         # --- END FIX ---
        
#         close_btn = ctk.CTkButton(
#             header_frame,
#             text="✕ CLOSE",
#             font=("Arial", 14, "bold"),
#             fg_color=self.colors['danger'],
#             hover_color="#B91C3C",
#             corner_radius=8,
#             height=40,
#             width=80,
#             command=self.close_notification_panel
#         )
#         close_btn.pack(side="right", padx=30, pady=15)
                
#         table_frame = ctk.CTkFrame(
#             self.notification_window,
#             corner_radius=0,
#             fg_color=self.colors['background']
#         )
#         table_frame.pack(fill="both", expand=True, padx=20, pady=20)

#         # Use `ttk.Treeview` for a table-like display of orders.
#         columns = ('Order ID', 'Table', 'Items', 'Qty', 'Status', 'Action')
#         self.tree = ttk.Treeview(
#             table_frame,
#             columns=columns,
#             show='headings',
#             height=15
#         )

#         column_widths = {
#             'Order ID': 100,
#             'Table': 80,
#             'Items': 250,
#             'Qty': 60,
#             'Status': 120,
#             'Action': 100
#         }
 
#         for col in columns:
#             self.tree.heading(col, text=col)
#             self.tree.column(col, width=column_widths.get(col, 100), minwidth=60)

#         scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
#         self.tree.configure(yscrollcommand=scrollbar.set)

#         self.tree.pack(side="left", fill="both", expand=True)
#         scrollbar.pack(side="right", fill="y")

#         # Style the `Treeview` widget.
#         style = ttk.Style()
#         style.theme_use("clam")
#         style.configure(
#             "Treeview.Heading",
#             font=("Arial", 12, "bold"),
#             background=self.colors['primary'],
#             foreground="white",
#             relief="flat"
#         )
#         style.configure(
#             "Treeview",
#             font=("Arial", 11),
#             rowheight=35,
#             fieldbackground="white"
#         )

#         # Configure tags for row coloring based on status.
#         self.tree.tag_configure('pending', background='#FFF8DC', foreground='#333')
#         self.tree.tag_configure('preparing', background='#E8E8E8', foreground='#333')
#         self.tree.tag_configure('delivering', background='#E6F3FF', foreground='#333')
#         self.tree.tag_configure('completed', background='#E8F5E8', foreground='#333')

#         info_frame = ctk.CTkFrame(
#             self.notification_window,
#             corner_radius=0,
#             fg_color=self.colors['neutral'],
#             height=50
#         )
#         info_frame.pack(fill="x")
#         info_frame.pack_propagate(False)

#         self.info_label = ctk.CTkLabel(
#             info_frame,
#             text=f"📊 Total Orders: {len(self.orders)} | Double-click to view details",
#             font=("Arial", 14),
#             text_color="white"
#         )
#         self.info_label.pack(expand=True)
        
#         self.update_badge(0)
#         self.tree.bind("<Double-1>", self.on_tree_item_double_click) # Bind a double-click event.

#     # -------------------- Panel Toggle -------------------- #
#     def toggle_notification_panel(self):
#         # Toggles the visibility of the notification panel.
#         if not self.notification_panel_open:
#             self.create_notification_panel()
#             self.notification_panel_open = True
#             self.populate_orders()
#         else:
#             self.close_notification_panel()

#     def close_notification_panel(self):
#         # Closes the notification panel window.
#         if getattr(self, "notification_window", None) is not None and self.notification_window.winfo_exists():
#             self.notification_window.destroy()
#         self.notification_panel_open = False
#         self.notification_window = None
        
#     # -------------------- Populate Orders -------------------- #
#     def populate_orders(self):
#         # Fills the `Treeview` with order data from the `self.orders` list.
#         for row in self.tree.get_children():
#             self.tree.delete(row) # Clear existing data first

#         for i, order in enumerate(self.orders):
#             order_id = order.get('id', 'N/A')
#             table_number = f"Table {order.get('table_number', 'N/A')}"
            
#             items = order.get('items', [])
#             items_text = ", ".join([f"{item.get('food_item', 'Unknown')}" for item in items[:2]])
#             if len(items) > 2:
#                 items_text += f" +{len(items)-2} more"
            
#             total_qty = sum(item.get('quantity', 0) for item in items)
#             delivery_status = order.get('delivery_status', 'PENDING')
            
#             tag = delivery_status.lower()
#             if tag not in ('pending', 'delivering', 'completed'):
#                 tag = 'preparing' # Fallback for other statuses like 'PREPARING'

#             # --- START FIX: Correct the values tuple to match the columns ---
#             self.tree.insert(
#                 "", "end",
#                 values=(
#                     f"#{order_id}",
#                     table_number,
#                     items_text,       # Correct `items_text`
#                     total_qty,         # Correct `total_qty`
#                     delivery_status.upper(),
#                     "Double-click"
#                 ),
#                 tags=(tag,) # Apply the tag for styling.
#             )
#             # --- END FIX ---

#         self.info_label.configure(
#             text=f"📊 Total Orders: {len(self.orders)} | Double-click to view details"
#         )

#     # -------------------- Show Order Detail -------------------- #
#     def show_order_detail(self, order_id):
#         # Creates a new window to show detailed information for a single order.
#         order = next((o for o in self.orders if o['id'] == order_id), None)
#         if not order:
#             messagebox.showerror("Error", "Order not found")
#             return

#         detail_window = ctk.CTkToplevel(self.root)
#         detail_window.title(f"Order #{order_id} - Table {order['table_number']}")
#         detail_window.geometry("700x500")

#         header_frame = ctk.CTkFrame(
#             detail_window,
#             corner_radius=0,
#             fg_color=self.colors['primary'],
#             height=60
#         )
#         header_frame.pack(fill="x")
#         header_frame.pack_propagate(False)

#         title_label = ctk.CTkLabel(
#             header_frame,
#             text=f"🍽️ Order #{order_id} - Table {order['table_number']}",
#             font=("Arial", 20, "bold"),
#             text_color="white"
#         )
#         title_label.pack(expand=True)

#         items_frame = ctk.CTkFrame(detail_window, fg_color=self.colors['background'])
#         items_frame.pack(fill="both", expand=True, padx=20, pady=20)

#         columns = ('Item', 'Quantity', 'Special Instructions')
#         items_tree = ttk.Treeview(items_frame, columns=columns, show='headings')
        
#         column_widths = {'Item': 200, 'Quantity': 80, 'Special Instructions': 300}
#         for col in columns:
#             items_tree.heading(col, text=col)
#             items_tree.column(col, width=column_widths[col])

#         items_tree.pack(fill="both", expand=True, pady=(0, 20))

#         # --- START FIX: The KeyError fix is here. The for loop was trying to access 
#         # `order['items']` which was causing the error because the `order` was not a valid dictionary.
#         # The previous `on_tree_item_double_click` function was getting the `order_id` but the
#         # `self.orders` list wasn't properly updated with the correct order data.
#         # The fix is to ensure the Treeview has the correct order ID in its values,
#         # and that `on_tree_item_double_click` correctly extracts it. The `populate_orders` function
#         # has also been corrected to populate the Treeview properly.
#         try:
#             for item in order['items']:
#                 items_tree.insert("", "end", values=(
#                     item.get('food_item', 'N/A'),
#                     f"x{item.get('quantity', 0)}",
#                     item.get('instruction', 'None')
#                 ))
#         except KeyError:
#             # This should not be reached with the fix, but is a good practice for robustness.
#             messagebox.showerror("Error", "Could not load item details for this order.")
#             detail_window.destroy()
#             return

#         # Dynamically create the action button based on the order status
#         current_status = order.get('delivery_status', '').upper()
#         if current_status in ('PENDING', 'PREPARING','READY','DELIVERING'):
#             # This button starts the delivery process.
#             ctk.CTkButton(
#                 items_frame,
#                 text="🚚 START DELIVERY",
#                 font=("Arial", 16, "bold"),
#                 fg_color=self.colors['success'],
#                 hover_color="#2EB92E",
#                 height=50,
#                 command=lambda: self.start_delivery(order, detail_window)
#             ).pack(pady=10)
#         elif current_status == 'DELIVERING':
#             # This button confirms the food has been collected.
#             ctk.CTkButton(
#                 items_frame,
#                 text="✅ FOOD COLLECTED",
#                 font=("Arial", 16, "bold"),
#                 fg_color=self.colors['success'],
#                 hover_color="#2EB92E",
#                 height=50,
#                 command=lambda: self.confirm_delivery(order, detail_window)
#             ).pack(pady=10)


#     def on_tree_item_double_click(self, event):
#         # Event handler for double-clicking a row in the `Treeview`.
#         selected_item = self.tree.selection()
#         if not selected_item:
#             return
        
#         item_values = self.tree.item(selected_item[0])['values']
#         # --- START FIX: Use a more robust way to get order_id from the treeview values ---
#         try:
#             # The first value in the row should be the order ID, e.g. "#1234"
#             order_id_str = item_values[0].replace('#', '')
#             order_id = int(order_id_str)
#             self.show_order_detail(order_id)
#         except (ValueError, IndexError):
#             messagebox.showerror("Error", "Could not retrieve order ID.")
#         # --- END FIX ---
        
#     def start_delivery(self, order, parent_window):
#         # Updates status to DELIVERING via a REST API call.
#         if self.delivery_in_progress:
#             messagebox.showwarning("In Progress", "Another delivery is already in progress.")
#             return

#         self.delivery_in_progress = True
#         try:
#             resp = requests.post(
#                 "https://gp-robo.onrender.com/api/update_status/",
#                 json={"order_id": order["id"], "status": "DELIVERING"},
#                 headers={"X-Robot-Token": ROBOT_TOKEN},
#                 timeout=10
#             )
#             if resp.status_code == 200:
#                 parent_window.destroy()
#                 # Show the "Food Collected" UI to confirm the next step.
#                 self.show_food_collected_ui(order)

#             else:
#                 messagebox.showerror("Error", f"Failed to update status ({resp.status_code})")
#         except Exception as e:
#             messagebox.showerror("Error", str(e))
#         finally:
#             self.delivery_in_progress = False
    
#     def show_food_collected_ui(self, order):
#         # Creates a simple top-level window with a single button.
#         collect_window = ctk.CTkToplevel(self.root)
#         collect_window.title("📦 Delivery Awaiting")
#         collect_window.geometry("500x200")
#         collect_window.resizable(False, False)
        
#         ctk.CTkButton(
#             collect_window,
#             text="✅ FOOD COLLECTED",
#             font=("Arial", 18, "bold"),
#             fg_color=self.colors['success'],
#             hover_color="#2EB92E",
#             height=60,
#             command=lambda: self.confirm_delivery(order, collect_window) # Calls `confirm_delivery` when clicked.
#         ).pack(fill="x", padx=30, pady=50) # Added pady to center the button.
        
#     # def confirm_delivery(self, order, parent_window):
#     #     # Sends an API request to mark the order as completed.
#     #     try:
#     #         resp = requests.post(
#     #             "https://gp-robo.onrender.com/api/order_complete/",
#     #             json={"order_id": order["id"]},
#     #             headers={"X-Robot-Token": ROBOT_TOKEN},
#     #             timeout=10
#     #         )
#     #         if resp.status_code == 200:
#     #             parent_window.destroy()
#     #             # messagebox.showinfo("Success", f"Order #{order['id']} marked as COMPLETED.")
#     #         else:
#     #             messagebox.showerror("Error", f"Failed to mark order as completed ({resp.status_code})")
#     #     except Exception as e:
#     #         messagebox.showerror("Error", f"Failed to mark order as completed: {e}")
#     def confirm_delivery(self, order, parent_window):
#         try:
#             resp = requests.post(
#                 "https://gp-robo.onrender.com/api/order_complete/",
#                 json={"order_id": order["id"]},
#                 headers={"X-Robot-Token": ROBOT_TOKEN},
#                 timeout=10
#             )
#             if resp.status_code == 200:
#                 parent_window.destroy()
#                 # Immediately update the local state and UI after successful API call
#                 self.update_order_status(order["id"], "COMPLETED")
#             else:
#                 messagebox.showerror("Error", f"Failed to mark order as completed ({resp.status_code})")
#         except Exception as e:
#             messagebox.showerror("Error", f"Failed to mark order as completed: {e}")
#     # -------------------- Fetch Orders -------------------- #
#     def fetch_orders(self):
#         # Fetches pending orders from the REST API in a background thread.
#         def fetch_in_background():
#             headers = {'X-Robot-Token': ROBOT_TOKEN}
#             try:
#                 response = requests.get(API_URL, headers=headers, timeout=10)
#                 if response.status_code == 200:
#                     new_orders = response.json().get('orders', [])
#                     self.root.after(0, lambda: self.update_orders(new_orders)) # Update GUI on the main thread.
#                 else:
#                     self.root.after(0, lambda: self.update_status(f"❌ Error: HTTP {response.status_code}", "error"))
#             except Exception as e:
#                 self.root.after(0, lambda: self.update_status(f"❌ Connection Error", "error"))

#         threading.Thread(target=fetch_in_background, daemon=True).start()
#         self.update_status("🔄 Fetching orders...", "loading")

#     # -------------------- Update Orders & Badge -------------------- #
#     def update_orders(self, new_orders):
#         old_count = len(self.orders)
#         self.orders = new_orders
#         new_count = len(self.orders)
        
#         self.update_badge(new_count)
        
#         if self.notification_panel_open:
#             for row in self.tree.get_children():
#                 self.tree.delete(row)
#             for order in self.orders:
#                 self.add_order_to_treeview(order)
                
#         now = datetime.now().strftime("%H:%M")
#         self.update_status(f"Ready to serve • Updated: {now} •", "success")
#     def update_badge(self, count):
#         # Updates the numerical display of pending orders.
#         self.notification_count = count
#         # self.order_count_label.configure(text=str(count))
        
#         if count > 0:
#             self.view_orders_btn.configure(text=f"📋 VIEW ORDERS ({count})")
#         else:
#             self.view_orders_btn.configure(text="📋 VIEW ALL ORDERS")

#     def update_status(self, message, status_type="info"):
#         # Updates the connection status dot and label on the main interface.
#         colors = {
#             "success": self.colors['success'],
#             "error": self.colors['danger'],
#             "loading": self.colors['warning'],
#             "info": self.colors['neutral']
#         }
        
#         if status_type == "success":
#             self.connection_dot.configure(text_color=self.colors['success'])
#             self.connection_label.configure(text="CONNECTED")
#         elif status_type == "error":
#             self.connection_dot.configure(text_color=self.colors['danger'])
#             self.connection_label.configure(text="ERROR")
#         elif status_type == "loading":
#             self.connection_dot.configure(text_color=self.colors['warning'])
#             self.connection_label.configure(text="UPDATING")
            
#         self.status_label.configure(text=message)




# --------------------ROBOT CLIENT----------------------- #
# # -------------------- Run App -------------------- #
# if __name__ == "__main__":
#     # This block runs the application when the script is executed directly.
#     root = ctk.CTk() # Create the main window instance.
#     app = RobotNotificationInterface(root) # Create an instance of the application.
#     root.mainloop() # Start the Tkinter event loop.
# class App:
#     def __init__(self, root):
#         self.model = OrderManager()
#         self.view = RobotUI(root, self)
#         self.model.add_listener(self.on_model_update)
#         self.model.fetch_orders()
#         self.model.start_ws()
#         self.delivery_lock = threading.Lock()

#     def on_model_update(self, pending, completed):
#         self.view.refresh_orders(pending, completed)

#     def refresh_orders(self):
#         self.model.fetch_orders()

#     def start_delivery(self, order_id, modal_window):
#         """Mark order as DELIVERING and open FOOD COLLECTED modal."""
#         if self.delivery_lock.locked():
#             messagebox.showwarning("Delivery in Progress", "Finish current delivery first!")
#             return

#         with self.delivery_lock:
#             ok = self.model.update_order_status(order_id, "DELIVERING")
#             if ok:
#                 modal_window.destroy()
#                 self.show_food_collected(order_id)

#     def show_food_collected(self, order_id):
#         """Open FOOD COLLECTED modal for the order."""
#         collect_window = ctk.CTkToplevel(self.view.root)
#         collect_window.title("📦 Delivery Awaiting")
#         collect_window.geometry("400x200")
#         ctk.CTkButton(
#             collect_window,
#             text="✅CLICK HERE IF FOOD IS COLLECTED",
#             fg_color=self.view.colors['success'],
#             command=lambda: self.food_collected(order_id, collect_window)
#         ).pack(fill="x", padx=40, pady=50)

#     def food_collected(self, order_id, modal_window):
#         """Mark order COMPLETED, remove from pending, close modal."""
#         ok = self.model.update_order_status(order_id, "COMPLETED")
#         if ok:
#             modal_window.destroy()
#             messagebox.showinfo("Success", f"Order #{order_id} marked as COMPLETED")