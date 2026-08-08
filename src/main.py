import os
import sys
import ctypes
import tkinter as tk
from tkinter import ttk, messagebox

def get_dll_path():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(__file__)  # 现在是项目根目录

    candidates = [
        os.path.join(base_path, "bin", "solver.dll"),   # 新位置
        os.path.join(base_path, "solver.dll"),
        os.path.join(base_path, "..", "bin", "solver.dll"),  # 兼容旧结构
    ]
    for path in candidates:
        if os.path.exists(path):
            return os.path.abspath(path)
    return None

dll_path = get_dll_path()
if dll_path is None:
    print("错误：找不到 solver.dll，请确保已编译并放置正确。")
    sys.exit(1)

try:
    lib = ctypes.CDLL(dll_path)
    lib.solve_linear.argtypes = [
        ctypes.POINTER(ctypes.c_double),
        ctypes.c_int,
        ctypes.c_int,
        ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double)
    ]
    lib.solve_linear.restype = ctypes.c_int
except OSError as e:
    print(f"加载 DLL 失败：{e}")
    sys.exit(1)

def parse_fraction(s):
    s = s.strip()
    if not s:
        return 0.0
    if '/' in s:
        parts = s.split('/')
        if len(parts) == 2:
            try:
                return float(parts[0]) / float(parts[1])
            except ZeroDivisionError:
                return 0.0
    try:
        return float(s)
    except ValueError:
        return 0.0

def solve_linear(A, b):
    m = len(A)
    n = len(A[0]) if m > 0 else 0
    if m == 0 or n == 0:
        raise ValueError("矩阵不能为空")
    A_flat = [x for row in A for x in row]
    A_arr = (ctypes.c_double * len(A_flat))(*A_flat)
    b_arr = (ctypes.c_double * m)(*b)
    result_arr = (ctypes.c_double * n)()
    ret = lib.solve_linear(A_arr, m, n, b_arr, result_arr)
    if ret == 0:
        return list(result_arr)
    elif ret == -1:
        return None
    else:
        raise ValueError("参数错误")

class MatrixSolverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("线性方程组求解器 (C++ 内核)")
        self.root.geometry("820x650")
        self.root.configure(bg='#f5f6fa')
        self.root.resizable(True, True)

        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TFrame', background='#f5f6fa')
        style.configure('TLabel', background='#f5f6fa', font=('Segoe UI', 10))
        style.configure('TButton', font=('Segoe UI', 10, 'bold'), padding=6)
        style.configure('Accent.TButton', foreground='white', background='#2980b9')
        style.map('Accent.TButton', background=[('active', '#3498db')])
        style.configure('Danger.TButton', foreground='white', background='#e74c3c')
        style.map('Danger.TButton', background=[('active', '#c0392b')])

        self.m = tk.IntVar(value=2)
        self.n = tk.IntVar(value=2)
        self.entries = []
        self.status_var = tk.StringVar(value="就绪")

        self.create_widgets()
        self.build_matrix()

    def create_widgets(self):
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        title_frame.pack(fill=tk.X, side=tk.TOP)
        tk.Label(title_frame, text="线性方程组求解器 (m 个方程，n 个未知数)",
                 font=('Segoe UI', 16, 'bold'), bg='#2c3e50', fg='white').pack(pady=15)

        ctrl_frame = ttk.Frame(self.root, padding=10)
        ctrl_frame.pack(fill=tk.X, pady=5)

        ttk.Label(ctrl_frame, text="方程数 (m):", font=('Segoe UI', 11)).pack(side=tk.LEFT, padx=(0, 5))
        spin_m = ttk.Spinbox(ctrl_frame, from_=1, to=100, textvariable=self.m, width=5)
        spin_m.pack(side=tk.LEFT, padx=(0, 15))

        ttk.Label(ctrl_frame, text="未知数 (n):", font=('Segoe UI', 11)).pack(side=tk.LEFT, padx=(0, 5))
        spin_n = ttk.Spinbox(ctrl_frame, from_=1, to=100, textvariable=self.n, width=5)
        spin_n.pack(side=tk.LEFT, padx=(0, 15))

        ttk.Button(ctrl_frame, text="生成矩阵", style='Accent.TButton',
                   command=self.build_matrix).pack(side=tk.LEFT, padx=5)
        ttk.Button(ctrl_frame, text="求解", style='Accent.TButton',
                   command=self.on_solve).pack(side=tk.LEFT, padx=5)
        ttk.Button(ctrl_frame, text="清空输入", style='Danger.TButton',
                   command=self.clear_entries).pack(side=tk.LEFT, padx=5)

        ttk.Label(ctrl_frame, textvariable=self.status_var, font=('Segoe UI', 10, 'italic'),
                  foreground='#27ae60').pack(side=tk.RIGHT, padx=10)

        input_frame = ttk.LabelFrame(self.root, text="输入方程", padding=10)
        input_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)

        canvas_frame = ttk.Frame(input_frame)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(canvas_frame, bg='#f5f6fa', highlightthickness=0)
        v_scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        h_scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        self.canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)

        self.canvas.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        canvas_frame.grid_rowconfigure(0, weight=1)
        canvas_frame.grid_columnconfigure(0, weight=1)

        self.scrollable_frame = ttk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        def on_mousewheel(event):
            self.canvas.yview_scroll(-int(event.delta / 120), "units")
        self.canvas.bind_all("<MouseWheel>", on_mousewheel)

        result_frame = ttk.LabelFrame(self.root, text="解", padding=10)
        result_frame.pack(fill=tk.X, padx=15, pady=5)

        self.result_text = tk.Text(result_frame, height=3, font=('Consolas', 12), wrap=tk.WORD,
                                   bg='#ecf0f1', fg='#2c3e50', relief=tk.FLAT)
        self.result_text.pack(fill=tk.BOTH, expand=True)
        self.result_text.config(state=tk.DISABLED)

        copy_btn = ttk.Button(result_frame, text="复制结果", command=self.copy_result)
        copy_btn.pack(anchor=tk.E, pady=(5,0))

        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W,
                               font=('Segoe UI', 9))
        status_bar.pack(fill=tk.X, side=tk.BOTTOM, pady=(2,0))

    def build_matrix(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.entries.clear()

        m = self.m.get()
        n = self.n.get()
        if m < 1:
            m = 1
        elif m > 100:
            m = 100
        if n < 1:
            n = 1
        elif n > 100:
            n = 100
        self.m.set(m)
        self.n.set(n)

        header = ttk.Frame(self.scrollable_frame)
        header.pack(pady=5)
        ttk.Label(header, text="", width=4).pack(side=tk.LEFT)
        for j in range(n):
            ttk.Label(header, text=f"x{j+1}", width=8, anchor=tk.CENTER,
                      font=('Segoe UI', 10, 'bold')).pack(side=tk.LEFT, padx=1)
        ttk.Label(header, text="= b", width=8, anchor=tk.CENTER,
                  font=('Segoe UI', 10, 'bold')).pack(side=tk.LEFT, padx=1)

        for i in range(m):
            row_frame = ttk.Frame(self.scrollable_frame)
            row_frame.pack(pady=2)
            ttk.Label(row_frame, text=f"行{i+1}", width=4, font=('Segoe UI', 9)).pack(side=tk.LEFT)
            row_entries = []
            for j in range(n + 1):
                e = ttk.Entry(row_frame, width=10, justify=tk.RIGHT, font=('Segoe UI', 10))
                e.pack(side=tk.LEFT, padx=1)
                e.insert(0, "0")
                row_entries.append(e)
            self.entries.append(row_entries)

        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        self.status_var.set(f"矩阵已更新 (m={m}, n={n})")

    def clear_entries(self):
        for row_entries in self.entries:
            for e in row_entries:
                e.delete(0, tk.END)
                e.insert(0, "0")
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.config(state=tk.DISABLED)
        self.status_var.set("已清空")

    def on_solve(self):
        try:
            m = self.m.get()
            n = self.n.get()
            if m < 1: m = 1
            elif m > 100: m = 100
            if n < 1: n = 1
            elif n > 100: n = 100
            self.m.set(m)
            self.n.set(n)

            A = []
            b = []
            for i in range(m):
                row = []
                for j in range(n):
                    val = parse_fraction(self.entries[i][j].get())
                    row.append(val)
                A.append(row)
                b_val = parse_fraction(self.entries[i][n].get())
                b.append(b_val)

            result = solve_linear(A, b)
            if result is None:
                self.result_text.config(state=tk.NORMAL)
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, "⚠️ 无解或有无穷多解")
                self.result_text.config(state=tk.DISABLED)
                self.status_var.set("无唯一解")
            else:
                sol_str = "解: " + ", ".join([f"x{k+1} = {result[k]:.8g}" for k in range(n)])
                self.result_text.config(state=tk.NORMAL)
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, sol_str)
                self.result_text.config(state=tk.DISABLED)
                self.status_var.set("求解成功")
        except Exception as e:
            messagebox.showerror("错误", f"求解过程中发生异常：{e}")
            self.status_var.set("错误")

    def copy_result(self):
        content = self.result_text.get(1.0, tk.END).strip()
        if content:
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.status_var.set("结果已复制到剪贴板")

if __name__ == "__main__":
    root = tk.Tk()
    app = MatrixSolverApp(root)
    root.mainloop()
