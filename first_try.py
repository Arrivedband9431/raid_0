"""
raid project try 1
author; yali sommer
date: 30.11.2026
"""
import math
import time
import os


def split():
    with open("disk_data_1", "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

    num_chunks = int(input("enter number: \n"))
    if num_chunks > 5:
        return "too many chunks"
    else:
        chunk_size = math.ceil(len(content) / num_chunks)
        chunks = [content[i:i + chunk_size] for i in range(0, len(content), chunk_size)]
        for i, chunk in enumerate(chunks):
            open_splited_files(i, chunks[i])
        key_file_maker(len(chunks))


def open_splited_files(num, text_to_write):
    with open(f"split_data{num}.txt", "w", encoding="utf-8") as file:
        file.write(text_to_write)
        file.close()
        return None


def key_file_maker(num):
    with open("key.txt", "w", encoding="utf-8") as file:
        file.write(str(num))
        file.close()


def assemble_data():
    with open("key.txt", "r", encoding="utf-8") as file:
        aof = int(file.read())
        file.close()

        text_as_string = ""
        for i in range(aof):
            with open(f"split_data{i}.txt", "r", encoding="utf-8") as text:
                text_as_string += text.read()

        with open("output.txt", "w", encoding="utf-8") as output:
            output.write(text_as_string)



def clean_data():
    if os.path.exists(f"key.txt"):
        os.remove(f"key.txt")
    if os.path.exists(f"output.txt"):
        os.remove(f"output.txt")
    for i in range(10):
        if os.path.exists(f"split_data{i}.txt"):
            os.remove(f"split_data{i}.txt")


if __name__ == "__main__":
    clean_data()
    split()
    assemble_data()
