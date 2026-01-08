from functions.get_file_content import get_file_content


def test_get_file_content(base_dir, file_path):
    content = get_file_content(base_dir, file_path)
    #print (f'content is {len(content)} characters and ends with:\n{content[-60:]}')
    print(content)

#test_get_file_content("calculator", "lorem.txt")
test_get_file_content("calculator", "main.py")
test_get_file_content("calculator", "pkg/calculator.py")
test_get_file_content("calculator", "/bin/cat")
test_get_file_content("calculator", "pkg/does_not_exist.py")
