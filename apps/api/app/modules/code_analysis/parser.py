
import ast

from .schemas import (
    FunctionInfo,
    ClassInfo,
    ImportInfo,
    FileAnalysisResponse,
)


def analyze_python_file(
    source_code: str,
    file_path: str,
) -> FileAnalysisResponse:

    try:
        tree = ast.parse(source_code, filename=file_path)
    except SyntaxError as exc:
        raise ValueError(
            f"Invalid Python syntax in {file_path}: {exc}"
        ) from exc

    functions = []
    classes = []
    imports = []

    for node in ast.walk(tree):

        # Extract functions and async functions
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

            arguments = []

            arguments.extend(
                arg.arg for arg in node.args.posonlyargs
            )
            arguments.extend(
                arg.arg for arg in node.args.args
            )

            if node.args.vararg:
                arguments.append(
                    "*" + node.args.vararg.arg
                )

            arguments.extend(
                arg.arg for arg in node.args.kwonlyargs
            )

            if node.args.kwarg:
                arguments.append(
                    "**" + node.args.kwarg.arg
                )

            functions.append(
                FunctionInfo(
                    name=node.name,
                    line_start=node.lineno,
                    line_end=node.end_lineno or node.lineno,
                    arguments=arguments,
                )
            )

        # Extract classes
        elif isinstance(node, ast.ClassDef):

            classes.append(
                ClassInfo(
                    name=node.name,
                    line_start=node.lineno,
                    line_end=node.end_lineno or node.lineno,
                )
            )

        # Extract normal imports
        elif isinstance(node, ast.Import):

            for alias in node.names:
                imports.append(
                    ImportInfo(
                        module=alias.name,
                        line_number=node.lineno,
                    )
                )

        # Extract from imports
        elif isinstance(node, ast.ImportFrom):

            module_name = "." * node.level + (node.module or "")

            imports.append(
                ImportInfo(
                    module=module_name,
                    line_number=node.lineno,
                )
            )

    # Sort results by source line
    functions.sort(key=lambda item: item.line_start)
    classes.sort(key=lambda item: item.line_start)
    imports.sort(key=lambda item: item.line_number)

    return FileAnalysisResponse(
        file_path=file_path,
        functions=functions,
        classes=classes,
        imports=imports,
        total_functions=len(functions),
        total_classes=len(classes),
    )
