from functions.write_file import write_file


def test_write_file(base_dir, file_path, content):
    results = write_file(base_dir, file_path, content)
    #print (f'content is {len(content)} characters and ends with:\n{content[-60:]}')
    print(results)

#test_get_file_content("calculator", "lorem.txt")
test_write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
test_write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
test_write_file("calculator", "/tmp/temp.txt", "this should not be allowed")