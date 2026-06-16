import tkinter as tk
from tkinter import messagebox, simpledialog
import tkinter.font as tkFont

# Calculator operation functions
def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

# Calculator GUI Class
class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Joyce Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.config(bg="#2c3e50")
        
        self.expression = ""
        self.result = None
        
        # Create menu bar
        self.create_menu()
        
        # Create display
        self.create_display()
        
        # Create buttons
        self.create_buttons()
    
    def create_menu(self):
        """Create menu bar with options"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Clear All", command=self.clear_all)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Operations menu
        ops_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Operations", menu=ops_menu)
        ops_menu.add_command(label="Addition (+)", command=self.show_operation_info)
        ops_menu.add_command(label="Subtraction (-)", command=self.show_operation_info)
        ops_menu.add_command(label="Multiplication (*)", command=self.show_operation_info)
        ops_menu.add_command(label="Division (/)", command=self.show_operation_info)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
    
    def create_display(self):
        """Create the display area"""
        display_frame = tk.Frame(self.root, bg="#34495e", height=100)
        display_frame.pack(fill=tk.BOTH, padx=10, pady=10)
        
        # Display label
        self.display_var = tk.StringVar(value="0")
        custom_font = tkFont.Font(family="Courier", size=18, weight="bold")
        
        display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=custom_font,
            bg="#34495e",
            fg="#ecf0f1",
            relief=tk.SUNKEN,
            borderwidth=3,
            anchor="e",
            padx=10,
            pady=20
        )
        display.pack(fill=tk.BOTH, expand=True)
    
    def create_buttons(self):
        """Create calculator buttons"""
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button layout
        buttons = [
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["C", "←", "√", "%"]
        ]
        
        button_font = tkFont.Font(family="Courier", size=14, weight="bold")
        
        for row in buttons:
            row_frame = tk.Frame(button_frame, bg="#2c3e50")
            row_frame.pack(fill=tk.BOTH, expand=True, pady=5)
            
            for button_text in row:
                # Determine button color based on type
                if button_text in ["÷", "×", "-", "+", "=", "√", "%"]:
                    bg_color = "#e74c3c"  # Red for operations
                    fg_color = "#fff"
                elif button_text in ["C", "←"]:
                    bg_color = "#f39c12"  # Orange for clear/backspace
                    fg_color = "#fff"
                else:
                    bg_color = "#3498db"  # Blue for numbers
                    fg_color = "#fff"
                
                btn = tk.Button(
                    row_frame,
                    text=button_text,
                    font=button_font,
                    bg=bg_color,
                    fg=fg_color,
                    relief=tk.RAISED,
                    borderwidth=2,
                    command=lambda x=button_text: self.on_button_click(x)
                )
                btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
    
    def on_button_click(self, char):
        """Handle button clicks"""
        if char == "C":
            self.clear_all()
        elif char == "←":
            self.backspace()
        elif char == "=":
            self.calculate()
        elif char == "÷":
            self.expression += "/"
            self.display_var.set(self.expression)
        elif char == "×":
            self.expression += "*"
            self.display_var.set(self.expression)
        elif char == "√":
            self.square_root()
        elif char == "%":
            self.percentage()
        else:
            self.expression += str(char)
            self.display_var.set(self.expression)
    
    def calculate(self):
        """Calculate the result"""
        try:
            self.result = eval(self.expression)
            self.display_var.set(str(self.result))
            self.expression = str(self.result)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero!")
            self.clear_all()
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression: {str(e)}")
            self.clear_all()
    
    def clear_all(self):
        """Clear all input"""
        self.expression = ""
        self.result = None
        self.display_var.set("0")
    
    def backspace(self):
        """Remove last character"""
        self.expression = self.expression[:-1]
        self.display_var.set(self.expression if self.expression else "0")
    
    def square_root(self):
        """Calculate square root"""
        try:
            num = float(self.expression) if self.expression else 0
            if num < 0:
                messagebox.showerror("Error", "Cannot calculate square root of negative number!")
                return
            self.result = num ** 0.5
            self.display_var.set(str(self.result))
            self.expression = str(self.result)
        except ValueError:
            messagebox.showerror("Error", "Invalid input for square root!")
    
    def percentage(self):
        """Convert to percentage"""
        try:
            num = float(self.expression) if self.expression else 0
            self.result = num / 100
            self.display_var.set(str(self.result))
            self.expression = str(self.result)
        except ValueError:
            messagebox.showerror("Error", "Invalid input for percentage!")
    
    def show_operation_info(self):
        """Show information about operations"""
        messagebox.showinfo(
            "Operations",
            "Basic Operations:\n"
            "+ : Addition\n"
            "- : Subtraction\n"
            "× : Multiplication\n"
            "÷ : Division\n"
            "√ : Square Root\n"
            "% : Percentage\n"
            "← : Backspace\n"
            "C : Clear All"
        )
    
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo(
            "About",
            "Menu-Driven GUI Calculator\n\n"
            "A simple calculator with graphical interface\n"
            "Supports: +, -, ×, ÷, √, %\n"
            "Version: 1.0"
        )
    
    def show_instructions(self):
        """Show instructions"""
        messagebox.showinfo(
            "Instructions",
            "How to use the calculator:\n\n"
            "1. Click number buttons to enter values\n"
            "2. Click operation buttons (+, -, ×, ÷)\n"
            "3. Click = to get the result\n"
            "4. Use ← to delete last digit\n"
            "5. Use C to clear everything\n"
            "6. Use √ for square root\n"
            "7. Use % to convert to percentage"
        )

# Main execution
if __name__ == "__main__":
    root = tk.Tk()
    calc = CalculatorGUI(root)
    root.mainloop()
