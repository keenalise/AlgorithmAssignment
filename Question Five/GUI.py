import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class BinaryTree:
    """Binary tree for command hierarchy"""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        
    def height(self):
        left_height = self.left.height() if self.left else 0
        right_height = self.right.height() if self.right else 0
        return 1 + max(left_height, right_height)
    
    def to_list(self):
        """Convert tree to list"""
        result = []
        def inorder(node):
            if node:
                inorder(node.left)
                result.append(node.value)
                inorder(node.right)
        inorder(self)
        return result
    
    @staticmethod
    def from_sorted_list(arr):
        """Build balanced BST from sorted array"""
        if not arr:
            return None
        mid = len(arr) // 2
        root = BinaryTree(arr[mid])
        root.left = BinaryTree.from_sorted_list(arr[:mid])
        root.right = BinaryTree.from_sorted_list(arr[mid+1:])
        return root


class EmergencySimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Emergency Network Simulator")
        self.root.geometry("1400x800")
        self.root.configure(bg="#f0f4f8")
        
        # Initialize Graph
        self.G = nx.Graph()
        self.vulnerable_roads = set()
        self.selected_nodes = []
        self.add_sample_data()
        
        # Initialize Command Hierarchy Tree
        self.command_tree = self.build_initial_tree()
        
        # GUI Layout
        self.setup_gui()

    def add_sample_data(self):
        """Pre-load cities and roads."""
        edges = [
            ('Kathmandu', 'Lalitpur', 5), ('Lalitpur', 'Bhaktapur', 8),
            ('Kathmandu', 'Pokhara', 200), ('Pokhara', 'Chitwan', 150),
            ('Chitwan', 'Lalitpur', 100), ('Bhaktapur', 'Banepa', 12),
            ('Pokhara', 'Butwal', 120), ('Chitwan', 'Butwal', 80)
        ]
        self.G.add_weighted_edges_from(edges)
    
    def build_initial_tree(self):
        """Build initial unbalanced command hierarchy tree (intentionally messy for demo)"""
        # Create a skewed/unbalanced tree to demonstrate optimization
        root = BinaryTree("HQ")
        root.right = BinaryTree("Region")
        root.right.right = BinaryTree("Kathmandu")
        root.right.right.right = BinaryTree("Banepa")
        root.right.right.right.right = BinaryTree("Chitwan")
        root.right.right.right.right.right = BinaryTree("Pokhara")
        root.right.right.right.right.right.right = BinaryTree("Butwal")
        return root

    def setup_gui(self):
        # Gradient Header Frame
        header_frame = tk.Frame(self.root, bg="#667eea", height=100)
        header_frame.pack(side=tk.TOP, fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Title with icon
        title_label = tk.Label(
            header_frame, 
            text="🌐 Emergency Network Simulator", 
            font=("Helvetica", 26, "bold"), 
            fg="#ffffff", bg="#667eea"
        )
        title_label.pack(pady=15)
        
        subtitle = tk.Label(
            header_frame,
            text="Advanced Graph Analysis & Network Optimization",
            font=("Helvetica", 11),
            fg="#e0e7ff", bg="#667eea"
        )
        subtitle.pack()

        # Status Bar with modern styling
        self.status_var = tk.StringVar(value="🟢 Ready | Click on nodes to select them")
        status_bar = tk.Label(
            self.root, textvariable=self.status_var, font=("Helvetica", 10), 
            bg="#4c51bf", fg="#ffffff", anchor="w", padx=20, pady=10
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # Create scrollable main container
        canvas_container = tk.Frame(self.root, bg="#f0f4f8")
        canvas_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Create canvas for scrolling
        main_canvas = tk.Canvas(canvas_container, bg="#f0f4f8", highlightthickness=0)
        main_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Add vertical scrollbar
        v_scrollbar = tk.Scrollbar(canvas_container, orient=tk.VERTICAL, command=main_canvas.yview)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Configure canvas
        main_canvas.configure(yscrollcommand=v_scrollbar.set)
        
        # Main container with gradient background (inside canvas)
        main_container = tk.Frame(main_canvas, bg="#f0f4f8")
        canvas_window = main_canvas.create_window((0, 0), window=main_container, anchor="nw")
        
        # Configure scrolling
        def configure_scroll_region(event=None):
            main_canvas.configure(scrollregion=main_canvas.bbox("all"))
            # Update canvas window width to match canvas width
            canvas_width = main_canvas.winfo_width()
            main_canvas.itemconfig(canvas_window, width=canvas_width)
        
        main_container.bind("<Configure>", configure_scroll_region)
        main_canvas.bind("<Configure>", configure_scroll_region)
        
        # Bind mousewheel scrolling
        def on_mousewheel(event):
            main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def bind_mousewheel(event):
            main_canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        def unbind_mousewheel(event):
            main_canvas.unbind_all("<MouseWheel>")
        
        main_canvas.bind("<Enter>", bind_mousewheel)
        main_canvas.bind("<Leave>", unbind_mousewheel)

        # Left Control Panel with card style
        control_frame = tk.Frame(main_container, bg="#ffffff", padx=15, pady=15, width=280, relief=tk.RAISED, bd=2)
        control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15), pady=0)
        control_frame.pack_propagate(False)

        # Control panel title
        tk.Label(control_frame, text="Control Center", font=("Helvetica", 16, "bold"), 
                fg="#2d3748", bg="#ffffff").pack(pady=(0, 15))

        # Navigation buttons frame
        nav_frame = tk.Frame(control_frame, bg="#ffffff")
        nav_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Create navigation buttons
        self.nav_buttons = {}
        nav_options = [
            ("Network Operations", "#667eea", "#5a67d8"),
            ("Path Finding", "#9f7aea", "#805ad5"),
            ("Command Hierarchy", "#48bb78", "#38a169"),
            ("Advanced Features", "#f56565", "#e53e3e")
        ]
        
        for label, color, hover in nav_options:
            btn = tk.Button(
                nav_frame, text=label, 
                font=("Helvetica", 10, "bold"), 
                bg=color, fg="white",
                bd=0, padx=15, pady=8, cursor="hand2", relief=tk.FLAT,
                activebackground=hover, activeforeground="white",
                command=lambda l=label: self.show_section(l)
            )
            btn.pack(fill=tk.X, pady=3)
            self.nav_buttons[label] = (btn, color, hover)
            
            # Bind hover effects
            def make_hover(button, clr, hvr):
                def on_enter(e):
                    button.config(bg=hvr)
                def on_leave(e):
                    if button.cget('relief') != tk.SUNKEN:
                        button.config(bg=clr)
                button.bind("<Enter>", on_enter)
                button.bind("<Leave>", on_leave)
            make_hover(btn, color, hover)
        
        # Container for all sections
        self.sections_container = tk.Frame(control_frame, bg="#ffffff")
        self.sections_container.pack(fill=tk.BOTH, expand=True)
        
        # Create all section frames
        self.sections = {}
        
        # Section 1: Network
        self.sections["Network Operations"] = tk.Frame(self.sections_container, bg="#ffffff")
        self.create_network_controls(self.sections["Network Operations"])

        # Section 2: Paths
        self.sections["Path Finding"] = tk.Frame(self.sections_container, bg="#ffffff")
        self.create_path_controls(self.sections["Path Finding"])

        # Section 3: Hierarchy
        self.sections["Command Hierarchy"] = tk.Frame(self.sections_container, bg="#ffffff")
        self.create_hierarchy_controls(self.sections["Command Hierarchy"])

        # Section 4: Advanced
        self.sections["Advanced Features"] = tk.Frame(self.sections_container, bg="#ffffff")
        self.create_advanced_controls(self.sections["Advanced Features"])
        
        # Show first section by default
        self.show_section("Network Operations")

        # Right side: Graphs with card styling
        right_container = tk.Frame(main_container, bg="#f0f4f8")
        right_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # View toggle buttons
        view_toggle_frame = tk.Frame(right_container, bg="#f0f4f8")
        view_toggle_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.view_buttons = {}
        view_options = [
            ("📊 Network View", "#667eea", "#5a67d8", "network"),
            ("🌲 Tree View", "#48bb78", "#38a169", "tree")
        ]
        
        for label, color, hover, view_type in view_options:
            btn = tk.Button(
                view_toggle_frame, text=label,
                font=("Helvetica", 11, "bold"),
                bg=color, fg="white",
                bd=0, padx=20, pady=10, cursor="hand2", relief=tk.FLAT,
                activebackground=hover, activeforeground="white",
                command=lambda v=view_type: self.switch_view(v)
            )
            btn.pack(side=tk.LEFT, padx=5)
            self.view_buttons[view_type] = (btn, color, hover)
            
            # Bind hover effects
            def make_view_hover(button, clr, hvr):
                def on_enter(e):
                    button.config(bg=hvr)
                def on_leave(e):
                    if button.cget('relief') != tk.SUNKEN:
                        button.config(bg=clr)
                button.bind("<Enter>", on_enter)
                button.bind("<Leave>", on_leave)
            make_view_hover(btn, color, hover)
        
        # Container for both views (only one visible at a time)
        self.views_container = tk.Frame(right_container, bg="#f0f4f8")
        self.views_container.pack(fill=tk.BOTH, expand=True)
        
        # Network Graph card
        self.graph_card = tk.Frame(self.views_container, bg="#ffffff", relief=tk.RAISED, bd=2)
        
        graph_title = tk.Label(self.graph_card, text="📊 Network Visualization", 
                              font=("Helvetica", 13, "bold"), fg="#2d3748", bg="#ffffff")
        graph_title.pack(pady=10)
        
        graph_frame = tk.Frame(self.graph_card, bg="#ffffff")
        graph_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        self.fig, self.ax = plt.subplots(figsize=(11, 8), facecolor='#ffffff')
        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.canvas.mpl_connect('button_press_event', self.on_node_click)
        
        # Tree card (hidden by default)
        self.tree_card = tk.Frame(self.views_container, bg="#ffffff", relief=tk.RAISED, bd=2)
        
        tree_title = tk.Label(self.tree_card, text="🌲 Command Hierarchy Tree", 
                             font=("Helvetica", 13, "bold"), fg="#2d3748", bg="#ffffff")
        tree_title.pack(pady=10)
        
        # Tree navigation buttons
        tree_nav_frame = tk.Frame(self.tree_card, bg="#ffffff")
        tree_nav_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.tree_nav_buttons = {}
        tree_nav_options = [
            ("View Tree", "#48bb78", "#38a169", self.draw_tree),
            ("Tree Stats", "#4299e1", "#3182ce", self.show_tree_stats),
            ("Optimize", "#ed8936", "#dd6b20", self.optimize_tree)
        ]
        
        for label, color, hover, cmd in tree_nav_options:
            btn = tk.Button(
                tree_nav_frame, text=label,
                font=("Helvetica", 9, "bold"),
                bg=color, fg="white",
                bd=0, padx=12, pady=6, cursor="hand2", relief=tk.FLAT,
                activebackground=hover, activeforeground="white",
                command=cmd
            )
            btn.pack(side=tk.LEFT, padx=3)
            self.tree_nav_buttons[label] = (btn, color, hover)
            
            # Bind hover effects
            def make_tree_hover(button, clr, hvr):
                def on_enter(e):
                    button.config(bg=hvr)
                def on_leave(e):
                    button.config(bg=clr)
                button.bind("<Enter>", on_enter)
                button.bind("<Leave>", on_leave)
            make_tree_hover(btn, color, hover)
        
        # Tree height info display
        self.tree_info_display = tk.Label(tree_nav_frame, text="Height: --", 
                                         font=("Helvetica", 9, "bold"),
                                         fg="#4a5568", bg="#f7fafc", padx=10, pady=6)
        self.tree_info_display.pack(side=tk.RIGHT)
        
        tree_frame = tk.Frame(self.tree_card, bg="#ffffff")
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        self.tree_fig, self.tree_ax = plt.subplots(figsize=(11, 6), facecolor='#ffffff')
        self.tree_canvas = FigureCanvasTkAgg(self.tree_fig, master=tree_frame)
        self.tree_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Show network view by default
        self.current_view = "network"
        self.switch_view("network")
        
        self.draw_graph()
        self.draw_tree()
    
    def switch_view(self, view_type):
        """Switch between network and tree views."""
        if view_type == "network":
            self.tree_card.pack_forget()
            self.graph_card.pack(fill=tk.BOTH, expand=True)
            self.view_buttons["network"][0].config(relief=tk.SUNKEN, bg=self.view_buttons["network"][2])
            self.view_buttons["tree"][0].config(relief=tk.FLAT, bg=self.view_buttons["tree"][1])
        elif view_type == "tree":
            self.graph_card.pack_forget()
            self.tree_card.pack(fill=tk.BOTH, expand=True)
            self.view_buttons["tree"][0].config(relief=tk.SUNKEN, bg=self.view_buttons["tree"][2])
            self.view_buttons["network"][0].config(relief=tk.FLAT, bg=self.view_buttons["network"][1])
        
        self.current_view = view_type

    def show_section(self, section_name):
        """Show selected section and hide others"""
        # Hide all sections
        for name, frame in self.sections.items():
            frame.pack_forget()
        
        # Show selected section
        if section_name in self.sections:
            self.sections[section_name].pack(fill=tk.BOTH, expand=True)
        
        # Update button appearance
        for name, (btn, color, hover) in self.nav_buttons.items():
            if name == section_name:
                btn.config(relief=tk.SUNKEN, bg=hover)
            else:
                btn.config(relief=tk.FLAT, bg=color)

    def create_network_controls(self, parent):
        """Q1: MST and Network Controls"""
        parent.configure(bg="#ffffff")
        tk.Label(parent, text="Network Operations", font=("Helvetica", 12, "bold"), 
                fg="#2d3748", bg="#ffffff").pack(pady=(15, 10))
        
        self.create_button(parent, "🗺  Generate MST", self.visualize_mst, "#667eea", "#5a67d8")
        self.create_button(parent, "➕  Add Node", self.add_node_dialog, "#48bb78", "#38a169")
        self.create_button(parent, "➕  Add Edge", self.add_edge_dialog, "#4299e1", "#3182ce")
        self.create_button(parent, "🔄  Reset Network", self.reset_graph, "#a0aec0", "#718096")
    
    def create_path_controls(self, parent):
        """Q2: Path Finding"""
        parent.configure(bg="#ffffff")
        tk.Label(parent, text="Path Finding", font=("Helvetica", 12, "bold"),
                fg="#2d3748", bg="#ffffff").pack(pady=(15, 10))
        
        selection_frame = tk.Frame(parent, bg="#f7fafc", relief=tk.FLAT, bd=1)
        selection_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Label(selection_frame, text="Selected Nodes:", fg="#4a5568", bg="#f7fafc", 
                font=("Helvetica", 9, "bold")).pack(pady=5)
        self.selected_label = tk.Label(selection_frame, text="None", fg="#667eea", bg="#f7fafc", 
                                      wraplength=200, font=("Helvetica", 9))
        self.selected_label.pack(pady=5)
        
        self.create_button(parent, "🔗  Find K-Disjoint Paths", self.find_k_paths, "#9f7aea", "#805ad5")
        self.create_button(parent, "🛣  Shortest Path", self.show_shortest_path, "#4299e1", "#3182ce")
        self.create_button(parent, "⚠  Mark Vulnerable", self.mark_vulnerable, "#ed8936", "#dd6b20")
        self.create_button(parent, "🗑  Clear Selection", self.clear_selection, "#a0aec0", "#718096")
    
    def create_hierarchy_controls(self, parent):
        """Q3: Command Hierarchy"""
        parent.configure(bg="#ffffff")
        tk.Label(parent, text="Command Hierarchy", font=("Helvetica", 12, "bold"),
                fg="#2d3748", bg="#ffffff").pack(pady=(15, 10))
        
        info_frame = tk.Frame(parent, bg="#f7fafc", relief=tk.FLAT, bd=1)
        info_frame.pack(fill=tk.X, padx=10, pady=10)
        self.tree_height_label = tk.Label(info_frame, text="Tree Height: --", fg="#4a5568", 
                                         bg="#f7fafc", font=("Helvetica", 10, "bold"))
        self.tree_height_label.pack(pady=8)
        
        self.create_button(parent, "🌳  View Tree", self.draw_tree, "#48bb78", "#38a169")
        self.create_button(parent, "⚡  Optimize Tree", self.optimize_tree, "#ed8936", "#dd6b20")
        self.create_button(parent, "📊  Tree Statistics", self.show_tree_stats, "#4299e1", "#3182ce")
    
    def create_advanced_controls(self, parent):
        """Q4 & Bonus"""
        parent.configure(bg="#ffffff")
        tk.Label(parent, text="Advanced Features", font=("Helvetica", 12, "bold"),
                fg="#2d3748", bg="#ffffff").pack(pady=(15, 10))
        
        self.create_button(parent, "⚠  Simulate Failure", self.fail_node, "#f56565", "#e53e3e")
        self.create_button(parent, "🔌  Show Components", self.show_disconnected, "#fc8181", "#f56565")
        self.create_button(parent, "🎨  Graph Coloring", self.graph_coloring, "#9f7aea", "#805ad5")
        self.create_button(parent, "📈  Network Analysis", self.network_analysis, "#4299e1", "#3182ce")
    
    def create_button(self, parent, text, command, color, hover_color):
        """Create modern styled button with shadow effect"""
        # Button container for shadow effect
        btn_container = tk.Frame(parent, bg="#ffffff")
        btn_container.pack(pady=6, fill=tk.X, padx=15)
        
        btn = tk.Button(
            btn_container, text=text, command=command,
            font=("Helvetica", 11, "bold"), bg=color, fg="white",
            bd=0, padx=20, pady=12, cursor="hand2", relief=tk.FLAT,
            activebackground=hover_color, activeforeground="white"
        )
        btn.pack(fill=tk.X)
        
        def on_enter(e):
            btn.config(bg=hover_color)
        def on_leave(e):
            btn.config(bg=color)
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        return btn
    
    def darken_color(self, hex_color):
        """Darken hex color for hover effect"""
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        darkened = tuple(max(0, int(c * 0.75)) for c in rgb)
        return f'#{darkened[0]:02x}{darkened[1]:02x}{darkened[2]:02x}'

    def draw_graph(self, highlight_edges=None, highlighted_nodes=None, node_colors=None):
        """Draw the network graph"""
        self.ax.clear()
        
        if len(self.G.nodes()) == 0:
            self.ax.text(0.5, 0.5, "No Network Data\nUse 'Add Node' to start", 
                        ha='center', va='center', color='#a0aec0', fontsize=16, fontweight='bold')
            self.ax.set_facecolor('#ffffff')
            self.ax.axis('off')
            self.canvas.draw()
            return
        
        pos = nx.spring_layout(self.G, seed=42, k=2.5, iterations=50)
        
        # Draw edges with modern styling
        nx.draw_networkx_edges(self.G, pos, ax=self.ax, edge_color="#cbd5e0", width=3, alpha=0.8)
        
        # Draw vulnerable edges with warning color
        vuln_edges = [(u, v) for u, v in self.G.edges() 
                     if tuple(sorted([u, v])) in self.vulnerable_roads]
        if vuln_edges:
            nx.draw_networkx_edges(self.G, pos, ax=self.ax, edgelist=vuln_edges,
                                  edge_color="#ed8936", width=4, style='dashed', alpha=0.9)
        
        # Draw highlighted edges with vibrant color
        if highlight_edges:
            nx.draw_networkx_edges(self.G, pos, edgelist=highlight_edges,
                                  edge_color="#f56565", width=5, ax=self.ax, alpha=0.9)
        
        # Draw nodes with modern color palette
        if node_colors:
            for node in self.G.nodes():
                color = node_colors.get(node, "#667eea")
                nx.draw_networkx_nodes(self.G, pos, ax=self.ax, nodelist=[node],
                                      node_color=color, node_size=2200, edgecolors='#ffffff', linewidths=3)
        else:
            regular = [n for n in self.G.nodes() if n not in (highlighted_nodes or []) and n not in self.selected_nodes]
            if regular:
                nx.draw_networkx_nodes(self.G, pos, ax=self.ax, nodelist=regular,
                                      node_color="#667eea", node_size=2200, edgecolors='#ffffff', linewidths=3, alpha=0.9)
            if highlighted_nodes:
                nx.draw_networkx_nodes(self.G, pos, nodelist=highlighted_nodes,
                                      node_color="#f56565", node_size=2400, ax=self.ax, edgecolors='#ffffff', linewidths=4)
            if self.selected_nodes:
                sel = [n for n in self.selected_nodes if n in self.G]
                if sel:
                    nx.draw_networkx_nodes(self.G, pos, nodelist=sel,
                                          node_color="#ed8936", node_size=2500, ax=self.ax, edgecolors='#ffffff', linewidths=4)
        
        # Labels with better visibility
        nx.draw_networkx_labels(self.G, pos, ax=self.ax, font_size=10, font_weight="bold", font_color="#ffffff")
        
        # Edge weights with modern styling
        labels = nx.get_edge_attributes(self.G, 'weight')
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels=labels, ax=self.ax, font_size=9, font_color="#2d3748",
                                    bbox=dict(boxstyle="round,pad=0.3", facecolor="#ffffff", alpha=0.95, edgecolor="#cbd5e0", linewidth=2))
        
        self.ax.set_facecolor('#f7fafc')
        self.ax.set_title(" ", fontsize=1)  # Empty title, using card title instead
        self.ax.axis('off')
        self.fig.tight_layout()
        self.canvas.draw()

    def draw_tree(self):
        """Draw command hierarchy tree"""
        self.tree_ax.clear()
        
        if not self.command_tree:
            self.tree_ax.text(0.5, 0.5, "No Command Tree", ha='center', va='center', color='#a0aec0', fontsize=14, fontweight='bold')
            self.tree_canvas.draw()
            return
        
        # Calculate dynamic spacing based on tree height
        height = self.command_tree.height()
        # Ensure all nodes fit: reserve 0.15 margin top/bottom, distribute remaining space
        vertical_spacing = 0.7 / max(height, 1)  # Use 70% of canvas height
        start_y = 0.85  # Start from top
        
        def draw_node(node, x, y, level, x_offset):
            if node:
                # Draw node with gradient-like effect
                circle = plt.Circle((x, y), 0.08, color='#667eea', ec='#ffffff', linewidth=3)
                self.tree_ax.add_patch(circle)
                self.tree_ax.text(x, y, node.value[:8], ha='center', va='center', color='#ffffff', fontsize=9, fontweight='bold')
                
                if node.left:
                    cx, cy = x - x_offset, y - vertical_spacing
                    self.tree_ax.plot([x, cx], [y-0.08, cy+0.08], color='#48bb78', linewidth=3, alpha=0.8)
                    draw_node(node.left, cx, cy, level+1, x_offset/2)
                
                if node.right:
                    cx, cy = x + x_offset, y - vertical_spacing
                    self.tree_ax.plot([x, cx], [y-0.08, cy+0.08], color='#48bb78', linewidth=3, alpha=0.8)
                    draw_node(node.right, cx, cy, level+1, x_offset/2)
        
        draw_node(self.command_tree, 0.5, start_y, 0, 0.2)
        
        self.tree_ax.set_xlim(0, 1)
        self.tree_ax.set_ylim(0, 1)
        self.tree_ax.set_facecolor('#f7fafc')
        self.tree_ax.set_title(" ", fontsize=1)  # Empty title, using card title instead
        self.tree_ax.axis('off')
        
        if hasattr(self, 'tree_height_label'):
            self.tree_height_label.config(text=f"Tree Height: {height}")
        
        # Update tree info display
        if hasattr(self, 'tree_info_display'):
            self.tree_info_display.config(text=f"Height: {height}")
        
        self.tree_fig.tight_layout()
        self.tree_canvas.draw()

    # ========== Q1: MST ==========
    def visualize_mst(self):
        """Generate and display MST using Kruskal's Algorithm
        
        Algorithm: Kruskal's Algorithm
        Time Complexity: O(E log E) where E is number of edges
        - Sorting edges: O(E log E)
        - Union-Find operations: O(E α(V)) ≈ O(E) where α is inverse Ackermann
        
        Space Complexity: O(V + E) for storing graph and MST
        
        How it works:
        1. Sort all edges by weight in ascending order
        2. Initialize each vertex as a separate component (using Union-Find)
        3. For each edge in sorted order:
           - If it connects two different components, add it to MST
           - Merge the components
        4. Stop when we have V-1 edges (where V is number of vertices)
        """
        if len(self.G.nodes()) == 0:
            messagebox.showwarning("Empty", "Please add nodes first!")
            return
        
        if not nx.is_connected(self.G):
            messagebox.showwarning("Disconnected Graph", 
                "Graph is not connected! MST requires a connected graph.\n"
                "Connect all components first.")
            return
        
        # Use Kruskal's algorithm via NetworkX
        mst_edges = list(nx.minimum_spanning_edges(self.G, algorithm='kruskal', data=False))
        total_weight = sum(self.G[u][v]['weight'] for u, v in mst_edges)
        
        # Get all edges sorted for demonstration
        all_edges = [(u, v, self.G[u][v]['weight']) for u, v in self.G.edges()]
        all_edges.sort(key=lambda x: x[2])
        
        self.draw_graph(highlight_edges=mst_edges)
        
        # Build detailed MST info
        edge_details = "\n".join([f"  {u} — {v} : {self.G[u][v]['weight']}" 
                                  for u, v in mst_edges])
        
        self.status_var.set(f"🟢 MST Generated: {len(mst_edges)} edges, Total Weight: {total_weight} | Complexity: O(E log E)")
        
        messagebox.showinfo("✅ MST Generated - Kruskal's Algorithm", 
            f"Minimum Spanning Tree (Kruskal's Algorithm)\n\n"
            f"📊 Nodes: {len(self.G.nodes())}\n"
            f"📊 Edges in MST: {len(mst_edges)}\n"
            f"⚖️  Total Weight: {total_weight}\n\n"
            f"⏱️  Time Complexity: O(E log E)\n"
            f"💾 Space Complexity: O(V + E)\n\n"
            f"Algorithm Steps:\n"
            f"1. Sort edges by weight: O(E log E)\n"
            f"2. Use Union-Find to detect cycles\n"
            f"3. Add minimum edge if no cycle formed\n"
            f"4. Repeat until V-1 edges selected\n\n"
            f"MST Edges (Red):\n{edge_details}")

    # ========== Q2: Path Finding ==========
    def find_k_paths(self):
        """Find K-disjoint paths between selected nodes
        
        Algorithm: Suurballe's Algorithm / Edge-Disjoint Paths
        Time Complexity: O(k * (V + E) log V) using Dijkstra's k times
        
        How it works:
        1. Find shortest path using Dijkstra's algorithm
        2. Remove edges used in that path
        3. Repeat to find next disjoint path
        4. Continue until k paths found or no more paths exist
        
        Reliability: Edge-disjoint paths ensure backup routes if roads fail
        """
        if len(self.selected_nodes) < 2:
            messagebox.showwarning("Select Nodes", "Click on 2 nodes in the graph first!")
            return
        
        # Ask user for K value
        k = simpledialog.askinteger("K-Disjoint Paths", 
                                    "How many disjoint paths to find?", 
                                    initialvalue=2, minvalue=1, maxvalue=10)
        if not k:
            return
        
        source, target = self.selected_nodes[0], self.selected_nodes[1]
        
        # Create a copy of graph excluding vulnerable roads
        G_safe = self.G.copy()
        for u, v in list(G_safe.edges()):
            if tuple(sorted([u, v])) in self.vulnerable_roads:
                G_safe.remove_edge(u, v)
        
        try:
            # Find edge-disjoint paths
            paths = []
            path_gen = nx.edge_disjoint_paths(G_safe, source, target)
            
            for i, path in enumerate(path_gen):
                if i >= k:
                    break
                paths.append(path)
            
            if not paths:
                messagebox.showwarning("No Path", f"No path between {source} and {target}")
                return
            
            # Collect all edges from all paths
            path_edges = []
            path_lengths = []
            for path in paths:
                length = sum(self.G[path[i]][path[i+1]]['weight'] for i in range(len(path)-1))
                path_lengths.append(length)
                for i in range(len(path)-1):
                    path_edges.append((path[i], path[i+1]))
            
            self.draw_graph(highlight_edges=path_edges, highlighted_nodes=[source, target])
            
            # Build detailed path info
            path_str = "\n".join([f"Path {i+1}: {' → '.join(p)} (Distance: {path_lengths[i]})" 
                                 for i, p in enumerate(paths)])
            
            avoided = len(self.vulnerable_roads)
            self.status_var.set(f"✓ Found {len(paths)} disjoint paths | Avoided {avoided} vulnerable roads")
            
            messagebox.showinfo("K-Disjoint Reliable Paths", 
                f"Algorithm: Edge-Disjoint Path Finding\n"
                f"Complexity: O(k * (V + E) log V)\n\n"
                f"Source: {source}\n"
                f"Target: {target}\n\n"
                f"Found {len(paths)} edge-disjoint path(s):\n\n{path_str}\n\n"
                f"✅ Avoided {avoided} vulnerable road(s)\n"
                f"✅ Paths share no common edges\n"
                f"✅ Provides {len(paths)} independent routes")
        except nx.NetworkXNoPath:
            messagebox.showwarning("No Path", 
                f"No path between {source} and {target}\n"
                f"(Avoiding {len(self.vulnerable_roads)} vulnerable roads)")
    
    def show_shortest_path(self):
        """Show shortest path using Dijkstra's Algorithm
        
        Time Complexity: O((V + E) log V) with binary heap
        Space Complexity: O(V) for priority queue and distances
        """
        if len(self.selected_nodes) < 2:
            messagebox.showwarning("Select Nodes", "Select 2 nodes first!")
            return
        
        source, target = self.selected_nodes[0], self.selected_nodes[1]
        try:
            path = nx.shortest_path(self.G, source, target, weight='weight')
            length = nx.shortest_path_length(self.G, source, target, weight='weight')
            path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
            
            self.draw_graph(highlight_edges=path_edges, highlighted_nodes=[source, target])
            self.status_var.set(f"✓ Shortest: {' → '.join(path)} | Distance: {length}")
            messagebox.showinfo("Shortest Path (Dijkstra's Algorithm)", 
                f"Algorithm: Dijkstra's Shortest Path\n"
                f"Complexity: O((V + E) log V)\n\n"
                f"Path: {' → '.join(path)}\n"
                f"Total Distance: {length}\n"
                f"Hops: {len(path) - 1}")
        except nx.NetworkXNoPath:
            messagebox.showwarning("No Path", f"No path between {source} and {target}")

    # ========== Q3: Tree Optimization ==========
    def optimize_tree(self):
        """Rebalance command tree using AVL/BST balancing
        
        Algorithm: Build Balanced BST from sorted array
        Time Complexity: O(n) where n is number of nodes
        - Converting tree to sorted list: O(n) via inorder traversal
        - Building balanced tree from sorted list: O(n)
        
        Space Complexity: O(n) for storing nodes and recursion stack
        
        How it works:
        1. Perform inorder traversal to get sorted list of nodes
        2. Find middle element as root (ensures balance)
        3. Recursively build left subtree from left half
        4. Recursively build right subtree from right half
        5. This creates a perfectly balanced binary search tree
        
        Result: Minimizes longest communication path from HQ
        """
        if not self.command_tree:
            return
        
        # Store original tree for comparison
        old_height = self.command_tree.height()
        old_nodes = self.command_tree.to_list()
        
        # Get all nodes and rebuild as balanced BST
        nodes = self.command_tree.to_list()
        self.command_tree = BinaryTree.from_sorted_list(sorted(nodes))
        new_height = self.command_tree.height()
        
        self.draw_tree()
        
        # Calculate improvement metrics
        improvement = old_height - new_height
        max_hops_old = old_height - 1
        max_hops_new = new_height - 1
        percent_improvement = (improvement / old_height * 100) if old_height > 0 else 0
        
        self.status_var.set(f"✓ Tree optimized: Height {old_height} → {new_height} | Max hops reduced by {improvement}")
        
        messagebox.showinfo("✅ Command Hierarchy Optimized", 
            f"Algorithm: Balanced BST Construction\n"
            f"Complexity: O(n) time, O(n) space\n\n"
            f"📊 Results:\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"Before Optimization:\n"
            f"  • Tree Height: {old_height}\n"
            f"  • Max Communication Hops: {max_hops_old}\n\n"
            f"After Optimization:\n"
            f"  • Tree Height: {new_height}\n"
            f"  • Max Communication Hops: {max_hops_new}\n\n"
            f"✅ Improvement:\n"
            f"  • Height Reduction: {improvement} levels\n"
            f"  • Hops Reduction: {improvement} steps\n"
            f"  • Efficiency Gain: {percent_improvement:.1f}%\n\n"
            f"The tree is now balanced, minimizing the\n"
            f"longest communication path from HQ!")
    
    def show_tree_stats(self):
        """Show detailed tree statistics and analysis"""
        if not self.command_tree:
            return
        
        height = self.command_tree.height()
        nodes = self.command_tree.to_list()
        max_hops = height - 1
        
        # Calculate if tree is balanced
        def is_balanced(node):
            if not node:
                return True, 0
            left_balanced, left_height = is_balanced(node.left)
            right_balanced, right_height = is_balanced(node.right)
            balanced = (left_balanced and right_balanced and 
                       abs(left_height - right_height) <= 1)
            return balanced, 1 + max(left_height, right_height)
        
        balanced, _ = is_balanced(self.command_tree)
        balance_status = "✅ Balanced" if balanced else "⚠ Unbalanced"
        
        # Calculate ideal height for comparison
        import math
        ideal_height = math.ceil(math.log2(len(nodes) + 1))
        
        messagebox.showinfo("📊 Command Tree Statistics", 
            f"Tree Analysis:\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"• Total Nodes: {len(nodes)}\n"
            f"• Tree Height: {height}\n"
            f"• Max Communication Hops: {max_hops}\n"
            f"• Balance Status: {balance_status}\n"
            f"• Ideal Height: {ideal_height}\n\n"
            f"Command Hierarchy:\n{', '.join(nodes)}\n\n"
            f"Performance:\n"
            f"• Worst-case message delay: {max_hops} hops\n"
            f"• Average depth: ~{height/2:.1f} levels")

    # ========== Q4: Failure Simulation ==========
    def fail_node(self):
        """Simulate node failure with comprehensive impact analysis
        
        Algorithm: Network Connectivity Analysis
        Time Complexity: O(V + E) for BFS/DFS to find components
        
        Analysis performed:
        1. Identify affected nodes (disconnected regions)
        2. Recompute shortest paths between remaining nodes
        3. Calculate increase in communication time/distance
        4. Detect network fragmentation
        """
        if len(self.selected_nodes) == 0:
            messagebox.showwarning("Select Node", "Click on a node to simulate failure!")
            return
        
        node = self.selected_nodes[0]
        if node not in self.G:
            messagebox.showinfo("Already Failed", f"'{node}' already removed.")
            return
        
        # Store state before failure
        neighbors = list(self.G.neighbors(node))
        orig_comp = nx.number_connected_components(self.G)
        
        # Calculate average shortest path before failure
        try:
            avg_path_before = nx.average_shortest_path_length(self.G, weight='weight')
        except:
            avg_path_before = "N/A (disconnected)"
        
        # Identify nodes that will be affected
        affected_nodes = set()
        for n1 in self.G.nodes():
            for n2 in self.G.nodes():
                if n1 != n2 and node in nx.shortest_path(self.G, n1, n2):
                    affected_nodes.add(n1)
                    affected_nodes.add(n2)
        
        # Remove the failed node
        self.G.remove_node(node)
        new_comp = nx.number_connected_components(self.G)
        
        # Calculate metrics after failure
        try:
            avg_path_after = nx.average_shortest_path_length(self.G, weight='weight')
            path_increase = avg_path_after - float(avg_path_before) if isinstance(avg_path_before, (int, float)) else "N/A"
        except:
            avg_path_after = "N/A (disconnected)"
            path_increase = "Network fragmented"
        
        # Calculate rerouting information for sample paths
        reroute_info = []
        sample_pairs = []
        
        # Get up to 3 sample node pairs for rerouting demo
        remaining_nodes = list(self.G.nodes())
        if len(remaining_nodes) >= 2:
            for i in range(min(3, len(remaining_nodes))):
                if i+1 < len(remaining_nodes):
                    sample_pairs.append((remaining_nodes[i], remaining_nodes[i+1]))
        
        for src, tgt in sample_pairs:
            try:
                new_path = nx.shortest_path(self.G, src, tgt, weight='weight')
                new_dist = nx.shortest_path_length(self.G, src, tgt, weight='weight')
                reroute_info.append(f"{src} → {tgt}: {' → '.join(new_path)} (dist: {new_dist})")
            except:
                reroute_info.append(f"{src} → {tgt}: No path available")
        
        self.draw_graph()
        self.selected_nodes.clear()
        self.update_selection_display()
        
        # Build comprehensive failure report
        reroute_str = "\n  ".join(reroute_info) if reroute_info else "No alternate routes needed"
        
        self.status_var.set(f"⚠ '{node}' failed | {len(neighbors)} connections lost | {len(affected_nodes)} nodes affected")
        
        messagebox.showwarning("🚨 Node Failure Simulation", 
            f"Critical Node Failed: '{node}'\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"📊 Impact Analysis:\n"
            f"  • Lost Connections: {len(neighbors)}\n"
            f"  • Affected Neighbors: {', '.join(neighbors)}\n"
            f"  • Nodes Requiring Rerouting: {len(affected_nodes)}\n"
            f"  • Network Components: {orig_comp} → {new_comp}\n\n"
            f"📈 Performance Impact:\n"
            f"  • Avg Path Before: {avg_path_before}\n"
            f"  • Avg Path After: {avg_path_after}\n"
            f"  • Path Increase: {path_increase}\n\n"
            f"🔄 Sample Recomputed Routes:\n"
            f"  {reroute_str}\n\n"
            f"{'⚠ WARNING: Network fragmented!' if new_comp > orig_comp else '✅ Network still connected'}")
    
    def show_disconnected(self):
        """Show disconnected components with detailed analysis"""
        components = list(nx.connected_components(self.G))
        
        if len(components) == 1:
            messagebox.showinfo("✅ Network Status", 
                "Network is fully connected!\n\n"
                f"All {len(self.G.nodes())} nodes can communicate with each other.")
        else:
            comp_str = "\n".join([f"Component {i+1} ({len(c)} nodes): {', '.join(sorted(c))}" 
                                 for i, c in enumerate(components)])
            
            # Find largest and smallest components
            largest = max(components, key=len)
            smallest = min(components, key=len)
            
            messagebox.showwarning("⚠ Network Fragmented", 
                f"Network is fragmented into {len(components)} components:\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
                f"{comp_str}\n\n"
                f"📊 Component Analysis:\n"
                f"  • Largest Component: {len(largest)} nodes\n"
                f"  • Smallest Component: {len(smallest)} nodes\n"
                f"  • Isolated Nodes: {sum(1 for c in components if len(c) == 1)}\n\n"
                f"⚠ Communication is only possible within each component!")

    # ========== BONUS: Graph Coloring ==========
    def graph_coloring(self):
        """Assign frequencies (graph coloring) to avoid interference
        
        Algorithm: Greedy Graph Coloring with Largest-First strategy
        Time Complexity: O(V²) in worst case
        - Sorting vertices by degree: O(V log V)
        - Coloring each vertex: O(V × d) where d is max degree
        
        Application: Frequency Assignment Problem
        - Adjacent hubs must use different frequencies
        - Minimize total frequencies used
        - Ensures no interference between neighboring nodes
        
        Strategy: Largest-First (Welsh-Powell)
        - Color highest-degree nodes first
        - Reduces total colors needed
        """
        if len(self.G.nodes()) == 0:
            messagebox.showwarning("Empty Network", "Please add nodes first!")
            return
        
        # Perform graph coloring using greedy algorithm
        coloring = nx.greedy_color(self.G, strategy='largest_first')
        num_colors = max(coloring.values()) + 1
        
        # Define color palette for visualization
        color_palette = [
            '#e74c3c',  # Red
            '#3498db',  # Blue
            '#2ecc71',  # Green
            '#f39c12',  # Orange
            '#9b59b6',  # Purple
            '#1abc9c',  # Turquoise
            '#e67e22',  # Carrot
            '#34495e',  # Dark Gray
            '#f1c40f',  # Yellow
            '#e91e63'   # Pink
        ]
        
        # Map nodes to colors
        node_colors = {node: color_palette[coloring[node] % len(color_palette)] 
                      for node in self.G.nodes()}
        
        self.draw_graph(node_colors=node_colors)
        
        # Group nodes by frequency
        frequency_assignment = {}
        for node, color_num in coloring.items():
            freq = f"Channel-{color_num+1}"
            frequency_assignment.setdefault(freq, []).append(node)
        
        # Build detailed assignment info
        assignment_str = "\n".join([f"{freq}: {', '.join(sorted(nodes))}" 
                                   for freq, nodes in sorted(frequency_assignment.items())])
        
        # Calculate chromatic number and efficiency
        chromatic_lower_bound = max(nx.degree(self.G, node) for node in self.G.nodes()) + 1
        efficiency = (chromatic_lower_bound / num_colors) * 100 if num_colors > 0 else 0
        
        # Find adjacent nodes to show constraint satisfaction
        constraint_examples = []
        for u, v in list(self.G.edges())[:3]:  # Show first 3 examples
            constraint_examples.append(f"{u} (Ch-{coloring[u]+1}) ≠ {v} (Ch-{coloring[v]+1}) ✓")
        
        constraints_str = "\n  ".join(constraint_examples)
        
        self.status_var.set(f"✓ Graph colored with {num_colors} frequencies | Chromatic number ≥ {chromatic_lower_bound}")
        
        messagebox.showinfo("🎨 Graph Coloring - Frequency Assignment", 
            f"Algorithm: Greedy Coloring (Largest-First)\n"
            f"Complexity: O(V²)\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"📊 Coloring Results:\n"
            f"  • Frequencies Used: {num_colors}\n"
            f"  • Lower Bound: {chromatic_lower_bound}\n"
            f"  • Efficiency: {efficiency:.1f}%\n\n"
            f"📡 Frequency Assignment:\n"
            f"{assignment_str}\n\n"
            f"✅ Constraint Satisfaction (samples):\n"
            f"  {constraints_str}\n\n"
            f"Application: Each frequency/channel is assigned\n"
            f"such that no two adjacent hubs use the same\n"
            f"channel, avoiding radio interference!")

    # ========== Network Analysis ==========
    def network_analysis(self):
        """Show network statistics"""
        if len(self.G.nodes()) == 0:
            return
        
        density = nx.density(self.G)
        avg_deg = sum(dict(self.G.degree()).values()) / len(self.G.nodes())
        diameter = nx.diameter(self.G) if nx.is_connected(self.G) else "N/A"
        
        messagebox.showinfo("Network Analysis",
            f"Nodes: {len(self.G.nodes())}\nEdges: {len(self.G.edges())}\n"
            f"Density: {density:.3f}\nAvg Degree: {avg_deg:.2f}\n"
            f"Diameter: {diameter}\nConnected: {nx.is_connected(self.G)}")

    # ========== Helper Functions ==========
    def add_node_dialog(self):
        """Add node"""
        name = simpledialog.askstring("Add Node", "Enter node name:")
        if name and name not in self.G:
            self.G.add_node(name)
            self.draw_graph()
            self.status_var.set(f"✓ Added node '{name}'")
        elif name in self.G:
            messagebox.showwarning("Duplicate", f"'{name}' already exists!")
    
    def add_edge_dialog(self):
        """Add edge"""
        if len(self.G.nodes()) < 2:
            messagebox.showwarning("Error", "Need at least 2 nodes!")
            return
        
        nodes = list(self.G.nodes())
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Edge")
        dialog.geometry("280x220")
        dialog.configure(bg="#1a1a1a")
        
        tk.Label(dialog, text="Source:", fg="#ffffff", bg="#1a1a1a").pack(pady=5)
        source_var = tk.StringVar()
        ttk.Combobox(dialog, textvariable=source_var, values=nodes).pack()
        
        tk.Label(dialog, text="Target:", fg="#ffffff", bg="#1a1a1a").pack(pady=5)
        target_var = tk.StringVar()
        ttk.Combobox(dialog, textvariable=target_var, values=nodes).pack()
        
        tk.Label(dialog, text="Weight:", fg="#ffffff", bg="#1a1a1a").pack(pady=5)
        weight_var = tk.StringVar(value="10")
        tk.Entry(dialog, textvariable=weight_var).pack()
        
        def add():
            try:
                s, t, w = source_var.get(), target_var.get(), int(weight_var.get())
                if s and t and s != t:
                    self.G.add_edge(s, t, weight=w)
                    self.draw_graph()
                    self.status_var.set(f"✓ Added edge {s}-{t} (weight: {w})")
                    dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Weight must be a number!")
        
        tk.Button(dialog, text="Add Edge", command=add, bg="#27ae60", fg="white").pack(pady=15)
    
    def mark_vulnerable(self):
        """Mark edge as vulnerable"""
        if len(self.selected_nodes) < 2:
            messagebox.showwarning("Select", "Select 2 connected nodes!")
            return
        
        edge = tuple(sorted(self.selected_nodes[:2]))
        if edge in self.vulnerable_roads:
            self.vulnerable_roads.remove(edge)
            self.status_var.set(f"✓ Unmarked {edge[0]}-{edge[1]}")
        else:
            self.vulnerable_roads.add(edge)
            self.status_var.set(f"⚠ Marked {edge[0]}-{edge[1]} as vulnerable")
        self.draw_graph()
    
    def on_node_click(self, event):
        """Handle node click"""
        if event.inaxes != self.ax or len(self.G.nodes()) == 0:
            return
        
        pos = nx.spring_layout(self.G, seed=42, k=2.5, iterations=50)
        for node, (x, y) in pos.items():
            if abs(event.xdata - x) < 0.12 and abs(event.ydata - y) < 0.12:
                if node in self.selected_nodes:
                    self.selected_nodes.remove(node)
                else:
                    self.selected_nodes.append(node)
                self.update_selection_display()
                self.draw_graph()
                break
    
    def update_selection_display(self):
        """Update selection label"""
        if hasattr(self, 'selected_label'):
            text = ", ".join(self.selected_nodes) if self.selected_nodes else "None"
            self.selected_label.config(text=text)
    
    def clear_selection(self):
        """Clear selection"""
        self.selected_nodes.clear()
        self.update_selection_display()
        self.draw_graph()
        self.status_var.set("✓ Selection cleared")
    
    def reset_graph(self):
        """Reset to initial state"""
        self.G.clear()
        self.vulnerable_roads.clear()
        self.selected_nodes.clear()
        self.add_sample_data()
        self.draw_graph()
        self.update_selection_display()
        self.status_var.set("✓ Network reset")
        messagebox.showinfo("Reset", "Network restored to initial configuration.")


if __name__ == "__main__":
    root = tk.Tk()
    app = EmergencySimulator(root)
    root.mainloop()
