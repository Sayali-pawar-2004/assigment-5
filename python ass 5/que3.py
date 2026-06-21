#bytes

immutable_bytes=b"hello"

#bytearray
mut_arr=bytearray(b"hello")
mut_arr[0]=104
mut_arr.extend(b"world")
print(mut_arr)