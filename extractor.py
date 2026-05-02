import zipfile
from pathlib import Path
from io import BytesIO
import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
import sys


def resorce_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = Path(__file__).parent
    return Path(base_path) / relative_path

def extract_yaml_from_zip():
    root = tk.Tk()
    root.withdraw()

    zip_path = filedialog.askopenfilename(
        title='Power Appsのzipファイルを選択',
        filetypes=[('ZIP files', '*.zip')]
    )
    if not zip_path:
        return

    zip_path = Path(zip_path)
    outdir = Path(zip_path.stem + '_src')
    outdir.mkdir(exist_ok=True)

    try:
        with zipfile.ZipFile(zip_path, 'r') as outer:
            msapps = [n for n in outer.namelist() if n.endswith('.msapp')]
            if not msapps:
                messagebox.showerror('エラー', 'Zip内に .msapp が見つかりません')
                return

            msapps_bytes = outer.read(msapps[0])

        with zipfile.ZipFile(BytesIO(msapps_bytes), 'r') as inner:
            for name in inner.namelist():
                if name.endswith('.yaml'):
                    content = inner.read(name).decode('utf-8')
                    out_file = outdir / (Path(name).name.replace('.yaml', '.md'))
                    out_file.write_text(content, encoding='utf-8')

        prompt_src = resorce_path('prompt.md')
        if prompt_src.exists():
            shutil.copy(prompt_src, outdir / 'prompt.md')

        messagebox.showinfo('完了', f'抽出が完了しました : \n{outdir}')

    except Exception as e:
        messagebox.showerror('エラー', str(e))

if __name__ == '__main__':
    extract_yaml_from_zip()
