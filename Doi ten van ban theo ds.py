import os
import pandas as pd

def rename_and_move_pdf_files_by_excel(pdf_folder_path, excel_file_path, destination_folder):
    """
    Đổi tên các file PDF nếu tên chứa giá trị từ cột A, đổi tên theo cột B, sau đó di chuyển
    file đã đổi tên sang thư mục mới.

    Args:
        pdf_folder_path (str): Đường dẫn đến thư mục chứa các file PDF.
        excel_file_path (str): Đường dẫn đến file Excel chứa danh sách tên.
        destination_folder (str): Đường dẫn đến thư mục đích để di chuyển file.
    """
    try:
        # Đọc dữ liệu từ file Excel
        df = pd.read_excel(excel_file_path)
        mapping = dict(zip(df['Ten_file_co_chua'].tolist(), df['Doi_thanh_ten_moi'].tolist()))
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file Excel tại đường dẫn '{excel_file_path}'.")
        return
    except KeyError:
        print("Lỗi: Không tìm thấy các cột 'Ten_file_co_chua' hoặc 'Doi_thanh_ten_moi' trong file Excel.")
        print("Vui lòng kiểm tra lại tên các cột.")
        return
    except Exception as e:
        print(f"Đã xảy ra lỗi khi đọc file Excel: {e}")
        return

    # Tạo thư mục đích nếu nó chưa tồn tại
    os.makedirs(destination_folder, exist_ok=True)
    
    # Lấy danh sách các file PDF trong thư mục nguồn
    pdf_files = [f for f in os.listdir(pdf_folder_path) if f.endswith('.pdf')]
    print(f"Đã tìm thấy {len(pdf_files)} file PDF trong thư mục nguồn.")

    # Duyệt qua từng file PDF và xử lý
    for old_filename in pdf_files:
        is_renamed_and_moved = False
        for key_string, new_name in mapping.items():
            if str(key_string) in old_filename:
                old_file_path = os.path.join(pdf_folder_path, old_filename)
                
                # Lấy phần mở rộng của file
                file_extension = os.path.splitext(old_filename)[1]
                
                # Tạo đường dẫn mới cho file trong thư mục đích
                new_file_path = os.path.join(destination_folder, f"{new_name}{file_extension}")

                try:
                    # Đổi tên và di chuyển file
                    os.rename(old_file_path, new_file_path)
                    print(f"Đã đổi tên và di chuyển file: '{old_filename}' -> '{new_name}{file_extension}'")
                    is_renamed_and_moved = True
                    break 
                except FileExistsError:
                    print(f"Lỗi: File '{new_name}{file_extension}' đã tồn tại trong thư mục đích. Bỏ qua.")
                    is_renamed_and_moved = True
                    break
                except Exception as e:
                    print(f"Lỗi khi đổi tên và di chuyển file '{old_filename}': {e}")
                    is_renamed_and_moved = True
                    break
        
        if not is_renamed_and_moved:
            print(f"Không tìm thấy chuỗi nào phù hợp với tên file '{old_filename}'. Giữ nguyên và không di chuyển.")

# --- Cách sử dụng ---
# Thay đổi các đường dẫn này cho phù hợp với máy tính của bạn
pdf_folder = '/Volumes/Sam870EVO/file12345'  # Thư mục nguồn chứa file PDF
excel_file = '/Volumes/Sam870EVO/file12345/danh_sach_ten_moi.xlsx' # File Excel
destination_folder = '/Volumes/Sam870EVO/file12345/DS_VBTL' # Thư mục đích chứa tập tin đã đổi tên theo cột B file danh_sach_ten_moi.xlsx

# Gọi hàm để chạy chương trình
rename_and_move_pdf_files_by_excel(pdf_folder, excel_file, destination_folder)
