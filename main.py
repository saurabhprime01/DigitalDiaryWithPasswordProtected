import tkinter as tk
from tkinter import messagebox, scrolledtext
import os
from datetime import datetime
from getpass import getpass

# Constants
DIARY_FOLDER = "MyDiary"
PASSWORD = "diary123"  # Change this to your desired password

class DigitalDiary:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Diary with Password Protection")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Create diary folder if not exists
        if not os.path.exists(DIARY_FOLDER):
            os.makedirs(DIARY_FOLDER)
        
        self.show_login_screen()
    
    def show_login_screen(self):
        """Show password entry screen"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.configure(bg="#c6ddec")
        
        title_label = tk.Label(self.root, text="🔒 Digital Diary Login", 
                              font=('Arial', 24, 'bold'), 
                              bg="#0410EE", fg='white')
        title_label.pack(pady=50)
        
        self.password_entry = tk.Entry(self.root, show="*", width=20, 
                                     font=('Arial', 12), justify='center')
        self.password_entry.pack(pady=10)
        self.password_entry.focus()
        
        login_btn = tk.Button(self.root, text="Unlock Diary", 
                            command=self.authenticate,
                            bg="#d20404", fg='white', font=('Arial', 12, 'bold'),
                            relief='flat', padx=20, pady=10)
        login_btn.pack(pady=20)
        
        self.password_entry.bind('<Return>', lambda e: self.authenticate())
    
    def authenticate(self):
        """Verify password (3 attempts)"""
        pwd = self.password_entry.get()
        if pwd == PASSWORD:
            self.show_main_screen()
        else:
            messagebox.showerror("Access Denied", "Wrong password! Try again.")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()
    
    def show_main_screen(self):
        """Show main diary interface"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.configure(bg="#c7dff0")
        
        # Header
        header = tk.Label(self.root, text="📝 My Digital Diary", 
                         font=('Arial', 20, 'bold'), bg="#2C20D0", fg="#080932")
        header.pack(pady=10)
        
        # Date label
        self.date_label = tk.Label(self.root, text="", 
                                 font=('Arial', 12), bg="#c14a3f", fg="#2dc0cb")
        self.date_label.pack()
        self.update_date()
        
        # Text entry area
        self.entry_text = scrolledtext.ScrolledText(self.root, 
                                                  height=20, width=80,
                                                  font=('Arial', 11),
                                                  wrap=tk.WORD,
                                                  bg='white')
        self.entry_text.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Buttons frame
        btn_frame = tk.Frame(self.root, bg="#a6a6a6")
        btn_frame.pack(pady=20)
        
        save_btn = tk.Button(btn_frame, text="💾 Save Entry", 
                           command=self.save_entry,
                           bg="#2e0cef", fg='white', font=('Arial', 11, 'bold'),
                           relief='flat', padx=20, pady=8)
        save_btn.pack(side=tk.LEFT, padx=10)
        
        view_btn = tk.Button(btn_frame, text="📖 View Entries", 
                           command=self.view_entries,
                           bg="#05be17", fg='white', font=('Arial', 11, 'bold'),
                           relief='flat', padx=20, pady=8)
        view_btn.pack(side=tk.LEFT, padx=10)
        
        clear_btn = tk.Button(btn_frame, text="🗑️ Clear", 
                            command=self.clear_entry,
                            bg='#e74c3c', fg='white', font=('Arial', 11, 'bold'),
                            relief='flat', padx=20, pady=8)
        clear_btn.pack(side=tk.LEFT, padx=10)
        
        exit_btn = tk.Button(btn_frame, text="🚪 Exit", 
                           command=self.root.quit,
                           bg="#079faa", fg='white', font=('Arial', 11, 'bold'),
                           relief='flat', padx=20, pady=8)
        exit_btn.pack(side=tk.LEFT, padx=10)
    
    def update_date(self):
        """Update current date display"""
        today = datetime.now().strftime("%A, %B %d, %Y | %H:%M")
        self.date_label.config(text=today)
        self.root.after(60000, self.update_date)  # Update every minute
    
    def save_entry(self):
        """Save current entry to dated file"""
        entry = self.entry_text.get(1.0, tk.END).strip()
        if not entry:
            messagebox.showwarning("Empty Entry", "Please write something first!")
            return
        
        date_str = datetime.now().strftime("%Y-%m-%d")
        time_str = datetime.now().strftime("%H-%M-%S")
        file_path = os.path.join(DIARY_FOLDER, f"{date_str}.txt")
        
        timestamp = f"\n--- Entry at {datetime.now().strftime('%H:%M:%S')} ---\n"
        content = timestamp + entry + "\n" + "="*50
        
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(content)
        
        messagebox.showinfo("Saved!", f"Entry saved to {date_str}.txt")
        self.clear_entry()
    
    def view_entries(self):
        """Show list of diary files and view selected one"""
        files = sorted([f for f in os.listdir(DIARY_FOLDER) if f.endswith('.txt')])
        
        if not files:
            messagebox.showinfo("No Entries", "No diary entries found!")
            return
        
        # Create file list window
        file_win = tk.Toplevel(self.root)
        file_win.title("Select Diary Entry")
        file_win.geometry("400x400")
        file_win.resizable(False, False)
        
        listbox = tk.Listbox(file_win, font=('Arial', 11))
        listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        for file in files:
            listbox.insert(tk.END, file)
        
        def open_selected():
            selection = listbox.curselection()
            if selection:
                file_path = os.path.join(DIARY_FOLDER, files[selection[0]])
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # Show content in new window
                content_win = tk.Toplevel(file_win)
                content_win.title(f"Diary Entry: {files[selection[0]]}")
                content_win.geometry("600x500")
                
                text_area = scrolledtext.ScrolledText(content_win, font=('Arial', 11))
                text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
                text_area.insert(1.0, content)
                text_area.config(state=tk.DISABLED)
        
        btn = tk.Button(file_win, text="Open Selected", command=open_selected,
                       bg='#3498db', fg='white', font=('Arial', 11, 'bold'))
        btn.pack(pady=10)
    
    def clear_entry(self):
        """Clear text area"""
        self.entry_text.delete(1.0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = DigitalDiary(root)
    root.mainloop()
