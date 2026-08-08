# 线性方程组求解器（C++ 内核 + Python GUI）

一个跨平台的线性方程组求解工具，使用 C++ 实现高斯‑若尔当消元算法，并通过 Python 的 Tkinter 提供友好的图形界面。支持任意 **m × n** 系数矩阵（方程数 m 与未知数个数 n 可不等），并能够导出为独立的 Windows / Linux 可执行文件。

---

## ✨ 特性

- 🔢 **灵活矩阵输入**：独立设置方程数和未知数个数（均不超过 100），支持小数（如 `3.14`）和分数（如 `1/2`）。
- ⚡ **高性能后端**：C++ 实现列主元高斯‑若尔当消元，计算稳定迅速。
- 🖥️ **跨平台 UI**：基于 Python 标准库 Tkinter，在 Windows 和 Linux 上均可运行。
- 🧩 **单文件分发**：使用 PyInstaller 打包为独立可执行文件，无需 Python 环境。
- 📂 **纯源码仓库**：只提交源代码，编译产物（`.dll` / `.so`）通过 `.gitignore` 忽略，由用户自行构建。

---

## 📁 目录结构

```
equation-calculator/
├── src/                         # 源代码
│   ├── lib/                     # C++ 核心库
│   │   ├── deflib.h             # 类型定义 (ll, EPS, 结果结构体)
│   │   ├── matrix.h             # 矩阵类（整数存储，基础运算）
│   │   ├── getans.h             # 高斯-若尔当消元与求解函数
│   │   ├── input_to_matrix.h    # 输入结构体转矩阵
│   │   └── dll_export.cpp       # DLL/共享库导出接口
│   ├── bin/                     # 编译产物存放目录（自动生成）
│   │   └── solver.dll           # Windows 动态库（需自行编译）
│   └── main.py                  # Python GUI 主程序
├── .gitignore
├── LICENSE                      # MIT 许可证
└── README.md                    # 本文件
```

---

## 🔧 构建 C++ 后端

### Windows (MinGW)

1. **安装 64 位 MinGW**  
   推荐从 [winlibs.com](https://winlibs.com/) 下载 `x86_64-posix-seh` 版本，解压到如 `C:\mingw64`，并将 `bin` 目录加入系统 `PATH`。

2. **编译**  
   进入 `src/lib/` 目录，在 PowerShell 中执行：
```powershell
g++ -shared -o ../bin/solver.dll dll_export.cpp -static -std=c++11
```
   成功后，`src/bin/solver.dll` 将生成。

### Linux (GCC)

1. **安装 g++**：
```bash
sudo apt install build-essential   # Ubuntu/Debian
# 或 sudo dnf install gcc-c++      # Fedora
```

2. **编译**  
   进入 `src/lib/` 目录，执行：
```bash
g++ -shared -fPIC -o ../bin/libsolver.so dll_export.cpp -static-libstdc++ -static-libgcc -std=c++11
```
   成功后，`src/bin/libsolver.so` 将生成。

---

## 🚀 运行图形界面

### 开发模式（需要 Python 3.8+）

在项目根目录执行：
```bash
python src/main.py
```
界面启动后，设置 `m`（方程数）和 `n`（未知数个数），点击"生成矩阵"填写增广矩阵，点击"求解"即可得到解向量。

### 打包为独立可执行文件（可选）

#### Windows
```bash
pip install pyinstaller
pyinstaller -F -w --add-data "src/bin/solver.dll;." src/main.py
```
生成的 `dist/main.exe` 即为独立程序。

#### Linux
```bash
pyinstaller -F -w --add-data "src/bin/libsolver.so:." src/main.py
```
生成的 `dist/main` 为可执行文件。

---

## 🧪 使用说明

1. 启动程序后默认显示 2×2 矩阵。
2. 修改"方程数 (m)"或"未知数 (n)"后，点击"生成矩阵"刷新表格。
3. 在表格中输入系数和常数项，支持小数（如 `3.14`）和分数（如 `1/2`）。
4. 点击 **"求解"**，结果将显示在下方的"解向量"区域。
   - 若方程组有**唯一解**，输出解向量。
   - 若无解或无穷多解，提示"无解或有无穷多解"。
5. 可使用 **"清空输入"** 重置所有输入为 0，或 **"复制结果"** 将解复制到剪贴板。

---

## 📦 依赖

- **C++ 编译器**：支持 C++11（如 MinGW-w64 或 GCC）。
- **Python**：Python 3.8+，内置 Tkinter（标准库），无需额外第三方库（除 PyInstaller 用于打包外）。

---

## 📄 许可证

本项目采用 **MIT 许可证**。

---

## 🤝 贡献

欢迎提交 Issue 或 Pull Request。请确保代码风格一致，并更新相关文档。

---

**Happy solving!** 🎯