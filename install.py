import os
import shutil

def copy_arpmk_to_ferx():
    # 源文件路径 - 当前目录下的arpmk
    source_path = os.path.join(os.getcwd(), "arpmk")
    
    # 目标目录和文件路径
    target_dir = "/Library/ferx"
    target_path = os.path.join(target_dir, "arpmk")
    
    try:
        # 检查源文件是否存在
        if not os.path.exists(source_path):
            print(f"错误: 源文件 '{source_path}' 不存在")
            return
        
        # 检查目标目录是否存在，不存在则创建
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)
            print(f"已创建目标目录: {target_dir}")
        
        # 拷贝文件
        shutil.copy2(source_path, target_path)
        print(f"文件已成功拷贝到: {target_path}")
        
    except PermissionError:
        print(f"错误: 没有权限操作 {target_dir}，可能需要管理员权限")
    except Exception as e:
        print(f"拷贝过程中发生错误: {str(e)}")

if __name__ == "__main__":
    copy_arpmk_to_ferx()
