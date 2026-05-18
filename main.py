import os
import time
from PIL import Image
from multiprocessing import Pool, cpu_count
import glob

def process_image(args):
    input_path, output_path, resize_dimensions = args
    
    try:
        with Image.open(input_path) as img:
            img_rotated = img.rotate(-90, expand=True)
            img_resized = img_rotated.resize(resize_dimensions, Image.LANCZOS)
            img_gray = img_resized.convert('L')
            img_gray.save(output_path, 'JPEG', quality=95)
        return True
    except Exception as e:
        print(f"Ошибка при обработке {input_path}: {e}")
        return False

def sequential_processing(image_files, output_dir, resize_dimensions):
    start_time = time.time()
    
    os.makedirs(output_dir, exist_ok=True)
    
    for input_path in image_files:
        output_path = os.path.join(output_dir, f'out_{os.path.basename(input_path)}')
        process_image((input_path, output_path, resize_dimensions))
    
    elapsed_time = time.time() - start_time
    print(f"Последовательная обработка: {elapsed_time:.4f} секунд")
    return elapsed_time

def parallel_processing(image_files, output_dir, resize_dimensions, num_workers=None):
    if num_workers is None:
        num_workers = cpu_count()
    
    start_time = time.time()
    
    os.makedirs(output_dir, exist_ok=True)
    
    tasks = []
    for input_path in image_files:
        output_path = os.path.join(output_dir, f'out_{os.path.basename(input_path)}')
        tasks.append((input_path, output_path, resize_dimensions))
    
    with Pool(processes=num_workers) as pool:
        results = pool.map(process_image, tasks)
    
    elapsed_time = time.time() - start_time
    print(f"Параллельная обработка: {elapsed_time:.4f} секунд")
    return elapsed_time

def main():
    resize_dimensions = (800, 600)
    output_dir = 'processed'
    
    image_files = glob.glob('image/*.jpg')
    
    if not image_files:
        print("Нет изображений в папке image/")
        return
    
    print(f"Найдено изображений: {len(image_files)}")
    
    sequential_processing(image_files, output_dir, resize_dimensions)
    parallel_processing(image_files, output_dir, resize_dimensions)

if __name__ == "__main__":
    main()