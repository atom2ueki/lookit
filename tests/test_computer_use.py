"""Tests for ComputerUseTool."""

import pytest

from lookit import ComputerUseInput, ComputerUseTool


class TestComputerUseTool:
    """Test suite for ComputerUseTool."""

    def test_tool_initialization(self):
        """Test tool initializes with correct defaults."""
        tool = ComputerUseTool()
        assert tool.name == "computer_use"
        assert tool.display_width == 1000
        assert tool.display_height == 1000
        assert "1000x1000" in tool.description

    def test_tool_custom_dimensions(self):
        """Test tool with custom display dimensions."""
        tool = ComputerUseTool(display_width=1920, display_height=1080)
        assert tool.display_width == 1920
        assert tool.display_height == 1080
        assert "1920x1080" in tool.description

    def test_left_click_action(self):
        """Test left_click action returns correct instruction."""
        tool = ComputerUseTool()
        result = tool._run(action="left_click", coordinate=[500, 300])

        assert result["action"] == "left_click"
        assert result["coordinate"] == [500, 300]
        assert result["display_width"] == 1000
        assert result["display_height"] == 1000

    def test_click_without_coordinate_returns_error(self):
        """Test click action without coordinate returns error."""
        tool = ComputerUseTool()
        result = tool._run(action="left_click")

        assert "error" in result
        assert "coordinate" in result["error"]

    def test_type_action(self):
        """Test type action returns correct instruction."""
        tool = ComputerUseTool()
        result = tool._run(action="type", text="Hello World")

        assert result["action"] == "type"
        assert result["text"] == "Hello World"

    def test_type_without_text_returns_error(self):
        """Test type action without text returns error."""
        tool = ComputerUseTool()
        result = tool._run(action="type")

        assert "error" in result
        assert "text" in result["error"]

    def test_key_action(self):
        """Test key action returns correct instruction."""
        tool = ComputerUseTool()
        result = tool._run(action="key", keys=["Control", "c"])

        assert result["action"] == "key"
        assert result["keys"] == ["Control", "c"]

    def test_scroll_action(self):
        """Test scroll action returns correct instruction."""
        tool = ComputerUseTool()
        result = tool._run(action="scroll", pixels=-100)

        assert result["action"] == "scroll"
        assert result["pixels"] == -100
        assert result["direction"] == "down"

    def test_scroll_up(self):
        """Test scroll up direction."""
        tool = ComputerUseTool()
        result = tool._run(action="scroll", pixels=50)

        assert result["direction"] == "up"

    def test_wait_action(self):
        """Test wait action returns correct instruction."""
        tool = ComputerUseTool()
        result = tool._run(action="wait", time=2.5)

        assert result["action"] == "wait"
        assert result["time"] == 2.5

    def test_convert_coordinates(self):
        """Test coordinate conversion from normalized to actual."""
        tool = ComputerUseTool(display_width=1000, display_height=1000)

        # Test conversion
        actual = tool.convert_coordinates([500, 250], 1920, 1080)

        assert actual == [960, 270]

    def test_convert_coordinates_edge_cases(self):
        """Test coordinate conversion edge cases."""
        tool = ComputerUseTool(display_width=1000, display_height=1000)

        # Origin
        assert tool.convert_coordinates([0, 0], 1920, 1080) == [0, 0]

        # Max coordinates
        assert tool.convert_coordinates([1000, 1000], 1920, 1080) == [1920, 1080]


class TestComputerUseInput:
    """Test suite for ComputerUseInput schema."""

    def test_valid_click_input(self):
        """Test valid click input."""
        input_data = ComputerUseInput(action="left_click", coordinate=[100, 200])
        assert input_data.action == "left_click"
        assert input_data.coordinate == [100, 200]

    def test_valid_type_input(self):
        """Test valid type input."""
        input_data = ComputerUseInput(action="type", text="Hello")
        assert input_data.action == "type"
        assert input_data.text == "Hello"

    def test_valid_key_input(self):
        """Test valid key input."""
        input_data = ComputerUseInput(action="key", keys=["Return"])
        assert input_data.action == "key"
        assert input_data.keys == ["Return"]

    def test_invalid_action(self):
        """Test invalid action raises validation error."""
        with pytest.raises(ValueError):
            ComputerUseInput(action="invalid_action")
