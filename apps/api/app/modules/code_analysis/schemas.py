from pydantic import BaseModel


class FunctionInfo(BaseModel):
    name: str
    line_start: int
    line_end: int
    arguments: list[str]


class ClassInfo(BaseModel):
    name: str
    line_start: int
    line_end: int


class ImportInfo(BaseModel):
    module: str
    line_number: int


class FileAnalysisResponse(BaseModel):
    file_path: str
    functions: list[FunctionInfo]
    classes: list[ClassInfo]
    imports: list[ImportInfo]
    total_functions: int
    total_classes: int