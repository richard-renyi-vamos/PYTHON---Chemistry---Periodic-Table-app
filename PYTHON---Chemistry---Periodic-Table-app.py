import tkinter as tk
from tkinter import Toplevel, ttk, messagebox

# --- Element Data Structure ---
# Data for all 118 elements.
# Format: {symbol: [Atomic Number, Name, Atomic Mass, Group, Period, Category]}
# Positions are 1-based (Period=Row, Group=Column)
ELEMENT_DATA = {
    "H": [1, "Hydrogen", 1.008, 1, 1, "Nonmetal"],
    "He": [2, "Helium", 4.0026, 18, 1, "Noble Gas"],
    "Li": [3, "Lithium", 6.94, 1, 2, "Alkali Metal"],
    "Be": [4, "Beryllium", 9.0122, 2, 2, "Alkaline Earth Metal"],
    "B": [5, "Boron", 10.81, 13, 2, "Metalloid"],
    "C": [6, "Carbon", 12.011, 14, 2, "Nonmetal"],
    "N": [7, "Nitrogen", 14.007, 15, 2, "Nonmetal"],
    "O": [8, "Oxygen", 15.999, 16, 2, "Nonmetal"],
    "F": [9, "Fluorine", 18.998, 17, 2, "Halogen"],
    "Ne": [10, "Neon", 20.180, 18, 2, "Noble Gas"],
    "Na": [11, "Sodium", 22.990, 1, 3, "Alkali Metal"],
    "Mg": [12, "Magnesium", 24.305, 2, 3, "Alkaline Earth Metal"],
    "Al": [13, "Aluminum", 26.982, 13, 3, "Post-Transition Metal"],
    "Si": [14, "Silicon", 28.085, 14, 3, "Metalloid"],
    "P": [15, "Phosphorus", 30.974, 15, 3, "Nonmetal"],
    "S": [16, "Sulfur", 32.06, 16, 3, "Nonmetal"],
    "Cl": [17, "Chlorine", 35.45, 17, 3, "Halogen"],
    "Ar": [18, "Argon", 39.948, 18, 3, "Noble Gas"],
    "K": [19, "Potassium", 39.098, 1, 4, "Alkali Metal"],
    "Ca": [20, "Calcium", 40.078, 2, 4, "Alkaline Earth Metal"],
    "Sc": [21, "Scandium", 44.956, 3, 4, "Transition Metal"],
    "Ti": [22, "Titanium", 47.867, 4, 4, "Transition Metal"],
    "V": [23, "Vanadium", 50.942, 5, 4, "Transition Metal"],
    "Cr": [24, "Chromium", 51.996, 6, 4, "Transition Metal"],
    "Mn": [25, "Manganese", 54.938, 7, 4, "Transition Metal"],
    "Fe": [26, "Iron", 55.845, 8, 4, "Transition Metal"],
    "Co": [27, "Cobalt", 58.933, 9, 4, "Transition Metal"],
    "Ni": [28, "Nickel", 58.693, 10, 4, "Transition Metal"],
    "Cu": [29, "Copper", 63.546, 11, 4, "Transition Metal"],
    "Zn": [30, "Zinc", 65.38, 12, 4, "Transition Metal"],
    "Ga": [31, "Gallium", 69.723, 13, 4, "Post-Transition Metal"],
    "Ge": [32, "Germanium", 72.63, 14, 4, "Metalloid"],
    "As": [33, "Arsenic", 74.922, 15, 4, "Metalloid"],
    "Se": [34, "Selenium", 78.971, 16, 4, "Nonmetal"],
    "Br": [35, "Bromine", 79.904, 17, 4, "Halogen"],
    "Kr": [36, "Krypton", 83.798, 18, 4, "Noble Gas"],
    "Rb": [37, "Rubidium", 85.468, 1, 5, "Alkali Metal"],
    "Sr": [38, "Strontium", 87.62, 2, 5, "Alkaline Earth Metal"],
    "Y": [39, "Yttrium", 88.906, 3, 5, "Transition Metal"],
    "Zr": [40, "Zirconium", 91.224, 4, 5, "Transition Metal"],
    "Nb": [41, "Niobium", 92.906, 5, 5, "Transition Metal"],
    "Mo": [42, "Molybdenum", 95.96, 6, 5, "Transition Metal"],
    "Tc": [43, "Technetium", 98.0, 7, 5, "Transition Metal"],
    "Ru": [44, "Ruthenium", 101.07, 8, 5, "Transition Metal"],
    "Rh": [45, "Rhodium", 102.91, 9, 5, "Transition Metal"],
    "Pd": [46, "Palladium", 106.42, 10, 5, "Transition Metal"],
    "Ag": [47, "Silver", 107.87, 11, 5, "Transition Metal"],
    "Cd": [48, "Cadmium", 112.41, 12, 5, "Transition Metal"],
    "In": [49, "Indium", 114.82, 13, 5, "Post-Transition Metal"],
    "Sn": [50, "Tin", 118.71, 14, 5, "Post-Transition Metal"],
    "Sb": [51, "Antimony", 121.76, 15, 5, "Metalloid"],
    "Te": [52, "Tellurium", 127.60, 16, 5, "Metalloid"],
    "I": [53, "Iodine", 126.90, 17, 5, "Halogen"],
    "Xe": [54, "Xenon", 131.29, 18, 5, "Noble Gas"],
    "Cs": [55, "Cesium", 132.91, 1, 6, "Alkali Metal"],
    "Ba": [56, "Barium", 137.33, 2, 6, "Alkaline Earth Metal"],
    # 57-71 are Lanthanides, placed below the main table
    "La": [57, "Lanthanum", 138.91, 3, 6, "Lanthanide"],
    "Ce": [58, "Cerium", 140.12, 4, 9, "Lanthanide"],
    "Pr": [59, "Praseodymium", 140.91, 5, 9, "Lanthanide"],
    "Nd": [60, "Neodymium", 144.24, 6, 9, "Lanthanide"],
    "Pm": [61, "Promethium", 145.0, 7, 9, "Lanthanide"],
    "Sm": [62, "Samarium", 150.36, 8, 9, "Lanthanide"],
    "Eu": [63, "Europium", 151.96, 9, 9, "Lanthanide"],
    "Gd": [64, "Gadolinium", 157.25, 10, 9, "Lanthanide"],
    "Tb": [65, "Terbium", 158.93, 11, 9, "Lanthanide"],
    "Dy": [66, "Dysprosium", 162.50, 12, 9, "Lanthanide"],
    "Ho": [67, "Holmium", 164.93, 13, 9, "Lanthanide"],
    "Er": [68, "Erbium", 167.26, 14, 9, "Lanthanide"],
    "Tm": [69, "Thulium", 168.93, 15, 9, "Lanthanide"],
    "Yb": [70, "Ytterbium", 173.05, 16, 9, "Lanthanide"],
    "Lu": [71, "Lutetium", 174.97, 17, 9, "Lanthanide"],
    "Hf": [72, "Hafnium", 178.49, 4, 6, "Transition Metal"],
    "Ta": [73, "Tantalum", 180.95, 5, 6, "Transition Metal"],
    "W": [74, "Tungsten", 183.84, 6, 6, "Transition Metal"],
    "Re": [75, "Rhenium", 186.21, 7, 6, "Transition Metal"],
    "Os": [76, "Osmium", 190.23, 8, 6, "Transition Metal"],
    "Ir": [77, "Iridium", 192.22, 9, 6, "Transition Metal"],
    "Pt": [78, "Platinum", 195.08, 10, 6, "Transition Metal"],
    "Au": [79, "Gold", 196.97, 11, 6, "Transition Metal"],
    "Hg": [80, "Mercury", 200.59, 12, 6, "Transition Metal"],
    "Tl": [81, "Thallium", 204.38, 13, 6, "Post-Transition Metal"],
    "Pb": [82, "Lead", 207.2, 14, 6, "Post-Transition Metal"],
    "Bi": [83, "Bismuth", 208.98, 15, 6, "Post-Transition Metal"],
    "Po": [84, "Polonium", 209.0, 16, 6, "Post-Transition Metal"],
    "At": [85, "Astatine", 210.0, 17, 6, "Halogen"],
    "Rn": [86, "Radon", 222.0, 18, 6, "Noble Gas"],
    "Fr": [87, "Francium", 223.0, 1, 7, "Alkali Metal"],
    "Ra": [88, "Radium", 226.0, 2, 7, "Alkaline Earth Metal"],
    # 89-103 are Actinides, placed below the main table
    "Ac": [89, "Actinium", 227.0, 3, 7, "Actinide"],
    "Th": [90, "Thorium", 232.04, 4, 10, "Actinide"],
    "Pa": [91, "Protactinium", 231.04, 5, 10, "Actinide"],
    "U": [92, "Uranium", 238.03, 6, 10, "Actinide"],
    "Np": [93, "Neptunium", 237.0, 7, 10, "Actinide"],
    "Pu": [94, "Plutonium", 244.0, 8, 10, "Actinide"],
    "Am": [95, "Americium", 243.0, 9, 10, "Actinide"],
    "Cm": [96, "Curium", 247.0, 10, 10, "Actinide"],
    "Bk": [97, "Berkelium", 247.0, 11, 10, "Actinide"],
    "Cf": [98, "Californium", 251.0, 12, 10, "Actinide"],
    "Es": [99, "Einsteinium", 252.0, 13, 10, "Actinide"],
    "Fm": [100, "Fermium", 257.0, 14, 10, "Actinide"],
    "Md": [101, "Mendelevium", 258.0, 15, 10, "Actinide"],
    "No": [102, "Nobelium", 259.0, 16, 10, "Actinide"],
    "Lr": [103, "Lawrencium", 262.0, 17, 10, "Actinide"],
    "Rf": [104, "Rutherfordium", 4, 7, 267.0, "Transition Metal"],
    "Db": [105, "Dubnium", 5, 7, 268.0, "Transition Metal"],
    "Sg": [106, "Seaborgium", 6, 7, 271.0, "Transition Metal"],
    "Bh": [107, "Bohrium", 7, 7, 272.0, "Transition Metal"],
    "Hs": [108, "Hassium", 8, 7, 270.0, "Transition Metal"],
    "Mt": [109, "Meitnerium", 9, 7, 276.0, "Transition Metal"],
    "Ds": [110, "Darmstadtium", 10, 7, 281.0, "Transition Metal"],
    "Rg": [111, "Roentgenium", 11, 7, 280.0, "Transition Metal"],
    "Cn": [112, "Copernicium", 12, 7, 285.0, "Transition Metal"],
    "Nh": [113, "Nihonium", 13, 7, "Post-Transition Metal"],
    "Fl": [114, "Flerovium", 14, 7, "Post-Transition Metal"],
    "Mc": [115, "Moscovium", 15, 7, "Post-Transition Metal"],
    "Lv": [116, "Livermorium", 16, 7, "Post-Transition Metal"],
    "Ts": [117, "Tennessine", 17, 7, "Halogen"],
    "Og": [118, "Oganesson", 18, 7, "Noble Gas"],
}

# --- Color Mapping for Element Categories ---
# A dictionary to map element categories to visually distinct hex colors.
COLOR_MAP = {
    "Alkali Metal": "#FF6666",        # Light Red
    "Alkaline Earth Metal": "#FFDEAD",  # Navajo White
    "Transition Metal": "#FFD700",    # Gold
    "Post-Transition Metal": "#C0C0C0", # Silver/Gray
    "Metalloid": "#CCCC00",           # Olive
    "Nonmetal": "#ADD8E6",            # Light Blue
    "Halogen": "#98FB98",             # Pale Green
    "Noble Gas": "#CFCFFF",           # Lavender
    "Lanthanide": "#FFA07A",          # Light Salmon
    "Actinide": "#F08080"             # Light Coral
}

class PeriodicTableApp:
    def __init__(self, master):
        self.master = master
        master.title("Interactive Periodic Table")
        # Configure the main window style
        master.config(bg="#1E1E1E") # Dark background for modern look
        master.attributes('-zoom', True) # Optionally start maximized or near full screen

        # Set up grid layout for the periodic table
        self.table_frame = tk.Frame(master, bg="#1E1E1E", padx=10, pady=10)
        self.table_frame.pack(expand=True, fill='both')

        # Configure grid weights so the cells expand nicely
        for i in range(18):
            self.table_frame.grid_columnconfigure(i, weight=1, minsize=50)
        for i in range(11): # Rows 1 to 7 for main table, plus 9 and 10 for f-block
            self.table_frame.grid_rowconfigure(i, weight=1, minsize=60)
        
        # Add labels for Group (Column) and Period (Row) numbers
        self._create_number_labels()
        
        # Populate the table with element buttons
        self._populate_table()

    def _create_number_labels(self):
        """Creates labels for Group (1-18) and Period (1-7) numbers."""
        label_style = {'fg': 'white', 'bg': '#1E1E1E', 'font': ('Arial', 10, 'bold')}
        
        # Group numbers (Columns 1-18)
        for col in range(1, 19):
            lbl = tk.Label(self.table_frame, text=str(col), **label_style)
            # Positioned at row 0 (above the elements)
            lbl.grid(row=0, column=col, padx=2, pady=2, sticky="s")
        
        # Period numbers (Rows 1-7)
        for row in range(1, 8):
            lbl = tk.Label(self.table_frame, text=str(row), **label_style)
            # Positioned at column 0 (left of the elements)
            lbl.grid(row=row, column=0, padx=2, pady=2, sticky="e")

        # Labels for the f-block (Lanthanides/Actinides)
        lbl_l = tk.Label(self.table_frame, text="6", **label_style)
        lbl_l.grid(row=9, column=0, padx=2, pady=2, sticky="e")
        lbl_a = tk.Label(self.table_frame, text="7", **label_style)
        lbl_a.grid(row=10, column=0, padx=2, pady=2, sticky="e")
        
        # Placeholder for La/Ac transition
        placeholder = tk.Label(self.table_frame, text="*", bg="#1E1E1E", fg="white", font=('Arial', 10, 'bold'))
        placeholder.grid(row=6, column=3, columnspan=1, sticky="nsew")
        placeholder2 = tk.Label(self.table_frame, text="**", bg="#1E1E1E", fg="white", font=('Arial', 10, 'bold'))
        placeholder2.grid(row=7, column=3, columnspan=1, sticky="nsew")

        # Key for f-block placement
        key_label = tk.Label(self.table_frame, text="* 57-71, ** 89-103", bg="#1E1E1E", fg="gray", font=('Arial', 8))
        key_label.grid(row=8, column=4, columnspan=10, pady=(10, 0))


    def _populate_table(self):
        """Creates and places buttons for all elements."""
        for symbol, data in ELEMENT_DATA.items():
            Z, name, mass, group, period, category = data
            
            # Determine grid position (row is Period, column is Group)
            # Lanthanides (57-71) are period 9, Group 3-17.
            # Actinides (89-103) are period 10, Group 3-17.
            # We map period 9 -> row 9, period 10 -> row 10 in the Tkinter grid.
            # The main table uses period 1-7 -> row 1-7.
            if Z >= 58 and Z <= 71: # Lanthanides (Shifted to row 9, column offset by 2)
                 row_pos = 9
                 col_pos = group + 3
            elif Z >= 90 and Z <= 103: # Actinides (Shifted to row 10, column offset by 2)
                 row_pos = 10
                 col_pos = group + 3
            elif Z == 57: # La is at (6, 3) in main table for simplicity
                row_pos = 6
                col_pos = group
            elif Z == 89: # Ac is at (7, 3) in main table for simplicity
                row_pos = 7
                col_pos = group
            else: # Main table
                row_pos = period
                col_pos = group

            # Get color from map, default to light gray if unknown
            bg_color = COLOR_MAP.get(category, "#D3D3D3")

            # Create the button content (Atomic Number above, Symbol big, Name small below)
            button_text = f"{Z}\n\n{symbol}\n\n{name}"
            
            # Create the button
            btn = tk.Button(self.table_frame, 
                            text=button_text,
                            bg=bg_color,
                            fg='black',
                            activebackground=bg_color,
                            activeforeground='white',
                            font=('Arial', 8),
                            relief=tk.RAISED,
                            bd=2,
                            padx=5,
                            pady=5,
                            # Bind click to the detailed info function
                            command=lambda s=symbol: self.show_details(s))
            
            # Apply styling for better visualization of element details
            btn.config(font=('Arial', 14, 'bold'), height=3, width=5) # Symbol will use this size
            
            # Use grid to place the button
            # Note: Tkinter grid is 0-indexed, but our groups/periods are 1-indexed, 
            # so we use them directly for positioning.
            # +1 to the row and column from the data to account for the number labels at row/col 0
            if Z >= 58 and Z <= 71: # Lanthanides
                 btn.grid(row=row_pos, column=col_pos, padx=1, pady=1, sticky="nsew")
            elif Z >= 90 and Z <= 103: # Actinides
                 btn.grid(row=row_pos, column=col_pos, padx=1, pady=1, sticky="nsew")
            else:
                 btn.grid(row=row_pos, column=col_pos, padx=1, pady=1, sticky="nsew")


    def show_details(self, symbol):
        """Displays a new window with detailed information about the selected element."""
        Z, name, mass, group, period, category = ELEMENT_DATA[symbol]
        
        # Create a new top-level window (modal dialog)
        detail_window = Toplevel(self.master)
        detail_window.title(f"{name} ({symbol})")
        detail_window.config(bg="#333333")
        detail_window.resizable(False, False)
        
        # Center the new window on the screen (simple approximation)
        window_width = 350
        window_height = 250
        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        x = (screen_width / 2) - (window_width / 2)
        y = (screen_height / 2) - (window_height / 2)
        detail_window.geometry(f'{window_width}x{window_height}+{int(x)}+{int(y)}')

        # Style for the labels
        label_style = {'fg': 'white', 'bg': '#333333', 'font': ('Arial', 11)}
        value_style = {'fg': '#FFFF00', 'bg': '#333333', 'font': ('Arial', 11, 'bold')}

        # Frame for padding and structure
        content_frame = tk.Frame(detail_window, bg='#333333', padx=20, pady=20)
        content_frame.pack(expand=True, fill='both')

        # Element Symbol (Big)
        symbol_label = tk.Label(content_frame, text=symbol, fg='white', bg='#333333', font=('Arial', 40, 'bold'))
        symbol_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        # Element Name
        tk.Label(content_frame, text="Name:", **label_style).grid(row=1, column=0, sticky='w', padx=5, pady=2)
        tk.Label(content_frame, text=name, **value_style).grid(row=1, column=1, sticky='w', padx=5, pady=2)

        # Atomic Number
        tk.Label(content_frame, text="Atomic Number (Z):", **label_style).grid(row=2, column=0, sticky='w', padx=5, pady=2)
        tk.Label(content_frame, text=Z, **value_style).grid(row=2, column=1, sticky='w', padx=5, pady=2)

        # Atomic Mass
        tk.Label(content_frame, text="Atomic Mass:", **label_style).grid(row=3, column=0, sticky='w', padx=5, pady=2)
        tk.Label(content_frame, text=f"{mass} u", **value_style).grid(row=3, column=1, sticky='w', padx=5, pady=2)

        # Category
        tk.Label(content_frame, text="Category:", **label_style).grid(row=4, column=0, sticky='w', padx=5, pady=2)
        tk.Label(content_frame, text=category, fg=COLOR_MAP.get(category, 'white'), bg='#333333', font=('Arial', 11, 'bold')).grid(row=4, column=1, sticky='w', padx=5, pady=2)

        # Period (Row)
        tk.Label(content_frame, text="Period:", **label_style).grid(row=5, column=0, sticky='w', padx=5, pady=2)
        tk.Label(content_frame, text=period if period < 8 else f"({period})", **value_style).grid(row=5, column=1, sticky='w', padx=5, pady=2)

        # Group (Column)
        tk.Label(content_frame, text="Group:", **label_style).grid(row=6, column=0, sticky='w', padx=5, pady=2)
        tk.Label(content_frame, text=group, **value_style).grid(row=6, column=1, sticky='w', padx=5, pady=2)


if __name__ == "__main__":
    root = tk.Tk()
    app = PeriodicTableApp(root)
    root.mainloop()
