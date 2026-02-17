!(import_prolog_function process_metta_string)
!(import! &self (library petta_lib_easypy lib_easypy.py))

(= (pyimport $filename)
   (process_metta_string (py-call (lib_easypy.pyimport $filename))))
