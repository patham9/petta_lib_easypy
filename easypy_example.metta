!(import! &self (library lib_import))
!(git-import! "https://github.com/patham9/petta_lib_easypy.git")
!(import! &self (library petta_lib_easypy lib_easypy))

!(pyimport easypy_example.py)
!(test (func 1 4) 5)
