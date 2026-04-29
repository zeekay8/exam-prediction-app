import pandas as pd
import numpy as np
import random
from collections import Counter
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import os

class ExamPredictorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Exam Topic Predictor")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize data
        self.all_topics = [
            "Algebra", "Calculus", "Geometry", "Trigonometry", 
            "Statistics", "Probability", "Linear Algebra", "Vectors",
            "Mechanics", "Thermodynamics", "Electromagnetism", "Optics", 
            "Quantum Physics", "Waves", "Nuclear Physics",
            "Organic Chemistry", "Inorganic Chemistry", "Physical Chemistry",
            "Chemical Bonding", "Periodic Table", "Chemical Kinetics", "Electrochemistry",
            "Data Structures", "Algorithms", "Programming Fundamentals",
            "Object-Oriented Programming", "Database Management", "Computer Networks",
            "Operating Systems", "Web Development"
        ]
        
        self.repeated_topics = [
            "Algebra", "Calculus", "Mechanics", "Organic Chemistry",
            "Data Structures", "Statistics", "Algorithms", "Probability"
        ]
        
        self.years = [2001, 2003, 2005, 2007, 2009, 2011, 2013, 2015, 2017, 2019]
        self.dataset = None
        
        # Create GUI
        self.create_widgets()
        
    def create_widgets(self):
        # Title Frame
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill='x')
        
        title_label = tk.Label(title_frame, text="📚 EXAM TOPIC PREDICTOR", 
                               font=('Arial', 24, 'bold'), 
                               bg='#2c3e50', fg='white')
        title_label.pack(pady=20)
        
        # Main Content Frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Button Frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=10)
        
        # Buttons
        self.create_btn = tk.Button(button_frame, text="1. Create Dataset", 
                                    command=self.create_dataset,
                                    bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                                    padx=20, pady=10)
        self.create_btn.pack(side='left', padx=5)
        
        self.save_btn = tk.Button(button_frame, text="2. Save to CSV", 
                                  command=self.save_csv,
                                  bg='#27ae60', fg='white', font=('Arial', 11, 'bold'),
                                  padx=20, pady=10, state='disabled')
        self.save_btn.pack(side='left', padx=5)
        
        self.analyze_btn = tk.Button(button_frame, text="3. Analyze Data", 
                                     command=self.analyze_data,
                                     bg='#f39c12', fg='white', font=('Arial', 11, 'bold'),
                                     padx=20, pady=10, state='disabled')
        self.analyze_btn.pack(side='left', padx=5)
        
        self.predict_btn = tk.Button(button_frame, text="4. Predict 2020", 
                                     command=self.predict_topics,
                                     bg='#e74c3c', fg='white', font=('Arial', 11, 'bold'),
                                     padx=20, pady=10, state='disabled')
        self.predict_btn.pack(side='left', padx=5)
        
        self.clear_btn = tk.Button(button_frame, text="Clear Output", 
                                   command=self.clear_output,
                                   bg='#95a5a6', fg='white', font=('Arial', 11),
                                   padx=20, pady=10)
        self.clear_btn.pack(side='left', padx=5)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill='both', expand=True, pady=10)
        
        # Output Tab
        self.output_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.output_frame, text="Output")
        
        self.output_text = scrolledtext.ScrolledText(self.output_frame, 
                                                     wrap=tk.WORD,
                                                     font=('Courier', 10),
                                                     bg='white',
                                                     height=20)
        self.output_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Data Preview Tab
        self.preview_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.preview_frame, text="Data Preview")
        
        # Treeview for data preview
        self.tree = ttk.Treeview(self.preview_frame)
        self.tree.pack(fill='both', expand=True, padx=5, pady=5)
        
        scrollbar = ttk.Scrollbar(self.preview_frame, orient='vertical', command=self.tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Status Bar
        self.status_bar = tk.Label(self.root, text="Ready", 
                                   bg='#34495e', fg='white',
                                   font=('Arial', 10), anchor='w')
        self.status_bar.pack(fill='x', side='bottom')
        
    def create_dataset(self):
        """Create the dataset"""
        self.output_text.insert(tk.END, "📚 Creating dataset with 10 years of exam topics...\n")
        self.output_text.insert(tk.END, f"   Years: {self.years[0]} to {self.years[-1]}\n")
        self.root.update()
        
        data = []
        for year in self.years:
            num_topics = random.randint(10, 12)
            year_topics = []
            
            # Add repeated topics
            num_repeated = random.randint(4, 6)
            repeated_selected = random.sample(self.repeated_topics, 
                                            min(num_repeated, len(self.repeated_topics)))
            year_topics.extend(repeated_selected)
            
            # Fill remaining slots
            remaining = num_topics - len(year_topics)
            if remaining > 0:
                other_topics = [t for t in self.all_topics if t not in year_topics]
                sample_size = min(remaining, len(other_topics))
                if sample_size > 0:
                    random_topics = random.sample(other_topics, sample_size)
                    year_topics.extend(random_topics)
            
            # Add to dataset
            for topic in year_topics:
                data.append({'Year': year, 'Topic': topic})
        
        self.dataset = pd.DataFrame(data)
        
        self.output_text.insert(tk.END, f"✅ Dataset created with {len(self.dataset)} entries!\n")
        self.output_text.insert(tk.END, f"📊 {self.dataset['Topic'].nunique()} unique topics\n\n")
        
        # Enable buttons
        self.save_btn.config(state='normal')
        self.analyze_btn.config(state='normal')
        self.predict_btn.config(state='normal')
        
        # Update status
        self.status_bar.config(text="Dataset created successfully")
        
        # Update preview
        self.update_preview()
        
    def update_preview(self):
        """Update the data preview tab"""
        if self.dataset is not None:
            # Clear existing
            for row in self.tree.get_children():
                self.tree.delete(row)
            
            # Set columns
            self.tree['columns'] = ('Year', 'Topic')
            self.tree.column('#0', width=0, stretch=False)
            self.tree.column('Year', width=100, anchor='center')
            self.tree.column('Topic', width=300, anchor='w')
            
            self.tree.heading('Year', text='Year')
            self.tree.heading('Topic', text='Topic')
            
            # Add data
            for _, row in self.dataset.head(50).iterrows():
                self.tree.insert('', 'end', values=(row['Year'], row['Topic']))
    
    def save_csv(self):
        """Save to CSV file"""
        if self.dataset is not None:
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialfile="exam_topics_dataset.csv"
            )
            
            if filename:
                self.dataset.to_csv(filename, index=False)
                self.output_text.insert(tk.END, f"✅ File saved to:\n   {filename}\n\n")
                self.status_bar.config(text=f"Saved to {os.path.basename(filename)}")
    
    def analyze_data(self):
        """Analyze the dataset"""
        if self.dataset is None:
            return
        
        self.output_text.insert(tk.END, "="*60 + "\n")
        self.output_text.insert(tk.END, "📊 DATASET ANALYSIS\n")
        self.output_text.insert(tk.END, "="*60 + "\n\n")
        
        # Topic frequency
        self.output_text.insert(tk.END, "📈 Topic Frequency:\n")
        self.output_text.insert(tk.END, "-"*40 + "\n")
        
        freq = self.dataset['Topic'].value_counts()
        meets_requirement = 0
        
        for topic, count in freq.head(15).items():
            mark = "✓" if 3 <= count <= 4 else " "
            if 3 <= count <= 4:
                meets_requirement += 1
            self.output_text.insert(tk.END, f"  {topic:25} : {count:2} times {mark}\n")
        
        self.output_text.insert(tk.END, f"\n✅ Topics appearing 3-4 times: {meets_requirement}\n\n")
        
        # Yearly summary
        self.output_text.insert(tk.END, "📅 Topics per year:\n")
        for year in self.years:
            count = len(self.dataset[self.dataset['Year'] == year])
            self.output_text.insert(tk.END, f"  {year}: {count} topics\n")
        
        self.output_text.insert(tk.END, "\n")
        self.status_bar.config(text="Analysis complete")
    
    def predict_topics(self):
        """Predict topics for 2020"""
        if self.dataset is None:
            return
        
        self.output_text.insert(tk.END, "="*60 + "\n")
        self.output_text.insert(tk.END, "🔮 PREDICTIONS FOR 2020\n")
        self.output_text.insert(tk.END, "="*60 + "\n\n")
        
        # Get most common topics
        topic_counts = self.dataset['Topic'].value_counts()
        predictions = topic_counts.head(10).index.tolist()
        
        # Add to output
        for i, topic in enumerate(predictions, 1):
            frequency = topic_counts[topic]
            self.output_text.insert(tk.END, f"{i:2}. {topic:25} (appeared {frequency} times)\n")
        
        self.output_text.insert(tk.END, "\n")
        self.output_text.insert(tk.END, "✅ Based on frequency analysis of 10 years of data\n")
        self.output_text.insert(tk.END, "   Topics that appear most often are most likely to repeat\n\n")
        
        self.status_bar.config(text="Predictions generated")
    
    def clear_output(self):
        """Clear the output text"""
        self.output_text.delete(1.0, tk.END)
        self.status_bar.config(text="Output cleared")

# ================= RUN THE GUI APP =================
if __name__ == "__main__":
    root = tk.Tk()
    app = ExamPredictorGUI(root)
    root.mainloop()