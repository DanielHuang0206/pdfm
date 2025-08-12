import os
import glob
from PyPDF2 import PdfReader, PdfWriter

def merge_pdfs_in_folder(folder_path, output_filename="merged.pdf"):
    """
    將指定資料夾中的所有 PDF 檔案（依檔名排序）合併成一個 PDF。
    """
    pdf_files = glob.glob(os.path.join(folder_path, "*.pdf"))
    pdf_files.sort()

    if not pdf_files:
        print("在指定資料夾中找不到任何 PDF 檔案。")
        return

    pdf_writer = PdfWriter()
    for pdf_file in pdf_files:
        pdf_reader = PdfReader(pdf_file)
        for page in pdf_reader.pages:
            pdf_writer.add_page(page)

    output_path = os.path.join(folder_path, output_filename)
    with open(output_path, "wb") as out_file:
        pdf_writer.write(out_file)

    print(f"合併完成！共合併了 {len(pdf_files)} 個 PDF 檔案。")
    print(f"輸出檔案位置：{output_path}")

if __name__ == "__main__":
    print("=== PDF 合併工具 ===")
    folder_path = input("請輸入 PDF 資料夾路徑：").strip()

    while not os.path.isdir(folder_path):
        print("路徑無效，請重新輸入。")
        folder_path = input("請輸入 PDF 資料夾路徑：").strip()

    output_pdf_name = input("請輸入輸出 PDF 檔名（預設 merged.pdf）：").strip()
    if not output_pdf_name:
        output_pdf_name = "merged.pdf"
    elif not output_pdf_name.lower().endswith(".pdf"):
        output_pdf_name += ".pdf"

    merge_pdfs_in_folder(folder_path, output_pdf_name)

    input("\n按下 Enter 鍵結束程式...")
