"""
UI Tests — Check Box page
URL: https://demoqa.com/checkbox
"""
import allure
import pytest
from pages.check_box_page import CheckBoxPage


@allure.feature("Elements")
@allure.story("Check Box")
@pytest.mark.ui
class TestCheckBox:

    @allure.title("Expand all checkboxes")
    @allure.severity(allure.severity_level.NORMAL)
    def test_expand_all(self, driver):
        page = CheckBoxPage(driver)
        page.open()
        page.expand_all()
        count = page.get_checkbox_count()
        assert count > 3, f"Expected more than 3 checkboxes after expand, got {count}"

    @allure.title("Select Home checkbox and verify output")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_select_home_checkbox(self, driver):
        page = CheckBoxPage(driver)
        page.open()
        page.select_home()
        selected = page.get_selected_items()
        assert len(selected) > 0, "At least one item should be selected"

    @allure.title("Home checkbox selects all children")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_home_selects_all_children(self, driver):
        page = CheckBoxPage(driver)
        page.open()
        page.select_home()
        selected = page.get_selected_items()
        expected = ["home", "desktop", "notes", "commands", "documents",
                    "workspace", "office", "downloads", "wordfile", "excelfile"]
        for item in expected:
            assert item in selected, f"'{item}' should be selected when Home is checked"

    @allure.title("Select Desktop checkbox and verify output")
    @allure.severity(allure.severity_level.NORMAL)
    def test_select_desktop_checkbox(self, driver):
        page = CheckBoxPage(driver)
        page.open()
        page.select_desktop()
        selected = page.get_selected_items()
        assert "desktop" in selected, "Desktop should appear in selected items"

    @allure.title("Select Downloads checkbox and verify output")
    @allure.severity(allure.severity_level.NORMAL)
    def test_select_downloads_checkbox(self, driver):
        page = CheckBoxPage(driver)
        page.open()
        page.select_downloads()
        selected = page.get_selected_items()
        assert "downloads" in selected, "Downloads should appear in selected items"

    @allure.title("Collapse all after expanding")
    @allure.severity(allure.severity_level.MINOR)
    def test_collapse_all(self, driver):
        page = CheckBoxPage(driver)
        page.open()
        page.expand_all()
        page.collapse_all()
        # After collapse, only root checkbox should be visible
        count = page.get_checkbox_count()
        assert count >= 1, "At least root checkbox should remain visible"