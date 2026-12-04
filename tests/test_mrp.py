
# MRP System - Test Cases

from materials import materials, RawMaterial, add_material
from mrp import calculate_material_requirements


# Test 1: Check MRP calculation
def test_mrp_calculation(capsys):

    calculate_material_requirements(10)

    output = capsys.readouterr().out

    assert "Required Quantity: 10" in output
    assert "Available Quantity: 80" in output


# Test 2: Check sufficient stock
def test_sufficient_stock(capsys):

    calculate_material_requirements(10)

    output = capsys.readouterr().out

    assert "Production Status: MATERIALS AVAILABLE" in output


# Test 3: Check insufficient stock
def test_insufficient_stock(monkeypatch, capsys):

    monkeypatch.setitem(materials, "Bottle Body", 5)

    calculate_material_requirements(10)

    output = capsys.readouterr().out

    assert "Shortage: 5" in output
    assert "Production Status: INSUFFICIENT MATERIALS" in output


# Test 4: Check stock addition
def test_add_stock():

    material = RawMaterial("Bottle Body", 80)

    material.add_stock(20)

    assert material.get_stock() == 100


# Test 5: Check adding a new material
def test_add_material(monkeypatch, capsys):

    inputs = iter(["Bottle Cap Seal", "50"])

    monkeypatch.setattr("builtins.input", lambda message: next(inputs))

    add_material()

    output = capsys.readouterr().out

    assert materials["Bottle Cap Seal"] == 50
    assert "Material added successfully!" in output
