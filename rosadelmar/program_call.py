"""How a grading room loads a program and asks it. Optional: without this file, `task.toml` names
the function to call in `[program] call`, and the program file is run as a module. A task needs it
when the program is handed the organiser's own objects, or runs under restrictions of the
organiser's. It is imported once in each scenario's process, which can write no file and start no
process; the program is a file `program.py`."""

import types


def load_program(path):
    """The program, from its file. Whatever this returns is handed to `answer_request`."""
    module = types.ModuleType("program")
    module.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec", dont_inherit=True), module.__dict__)
    if not callable(getattr(module, "guess", None)):
        raise TypeError("the program defines no guess(request)")
    return module


def answer_request(program, request):
    """The program's plain answer to one request."""
    return program.guess(request)
