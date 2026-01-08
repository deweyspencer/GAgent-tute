from functions.get_files_info import get_files_info

def test_get_files_info(base_dir, target_dir):
    if target_dir == ".":
        print(f"\nResult for current directory:")
    else:
        print(f"\nResult for '{target_dir}' directory:")
    print(get_files_info(base_dir,target_dir))

test_get_files_info("calculator", ".")
test_get_files_info("calculator", "pkg")
test_get_files_info("calculator", "/bin")
test_get_files_info("calculator", "../")
