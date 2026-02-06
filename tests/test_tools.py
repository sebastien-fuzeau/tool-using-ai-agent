from src.tools.calculator import CalculatorTool
from src.tools.file_reader import FileReaderTool
from src.tools.file_writer import FileWriterTool


def test_calculator_tool():
    tool = CalculatorTool()
    result = tool.run({"expression": "2 + 3 * 4"})
    assert "Résultat" in result
    assert "14" in result


def test_file_writer_and_reader(tmp_path):
    writer = FileWriterTool()
    reader = FileReaderTool()

    file_path = tmp_path / "test.txt"

    write_result = writer.run(
        {"path": str(file_path), "content": "Bonjour agent"}
    )
    assert "succès" in write_result.lower()

    read_result = reader.run({"path": str(file_path)})
    assert read_result == "Bonjour agent"


def test_file_reader_missing_file():
    reader = FileReaderTool()
    result = reader.run({"path": "fichier_inexistant.txt"})
    assert "introuvable" in result.lower()
