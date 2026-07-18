from abc import ABC, abstractmethod
from typing import final, override
import math

class Figure(ABC):
    """
    Abstract Base Class (ABC) serving as the foundation for all geometric figures.
    Enforces the implementation of area calculation and rendering behavior.
    """
    def __init__(self):
        # Enforces encapsulation by keeping the computed area property private
        self.__area = self.calculate_area()

    def get_area(self):
        """Returns the calculated area of the geometric figure."""
        return self.__area

    def __str__(self):
        """Standard structural string representation showing the calculated area."""
        return f"area={self.__area:.2f}."

    @abstractmethod
    def calculate_area(self):
        """Abstract method blueprint to compute the area. Must be overridden by subclasses."""
        pass

    @abstractmethod
    def show(self):
        """Abstract method blueprint to render the shape visually in the console."""
        pass


@final
class Circle(Figure):
    """
    Finalized Circle class. The '@final' decorator indicates to developers
    and static type checkers that this class cannot be sub-classed further.
    """
    def __init__(self, radius):
        self.__radius = radius
        # Triggers the parent constructor which subsequently calls calculate_area()
        super().__init__()

    def get_radius(self):
        """Returns the private radius of the circle."""
        return self.__radius

    @override
    def __str__(self):
        """Appends circle-specific properties to the base class string layout."""
        return f"Circle | radius={self.__radius}, {super().__str__()}"

    @override
    def calculate_area(self):
        """Computes the circle area using standard mathematical pi formula."""
        return math.pi * self.__radius ** 2

    @override
    def show(self):
        """Renders a mathematical circle approximation in the console using coordinate scanning."""
        for y in range(-self.__radius, self.__radius + 1):
            for x in range(-self.__radius, self.__radius + 1):
                # Uses the algebraic circle equation constraint: x^2 + y^2 <= r^2
                if x ** 2 + y ** 2 <= self.__radius ** 2:
                    print(" * ", end="")
                else:
                    print("   ", end="")
            print()


class Rectangle(Figure):
    """Represents a standard quadrant rectangle structure inheriting from Figure."""
    def __init__(self, height, width):
        self.__height = height
        self.__width = width
        super().__init__()

    def get_height(self):
        """Returns the private height attribute."""
        return self.__height

    def get_width(self):
        """Returns the private width attribute."""
        return self.__width

    @override
    def __str__(self):
        """Appends dimensions data onto the base structural string representation."""
        return f"Rectangle | height={self.__height}, width={self.__width}, {super().__str__()}"

    @override
    def calculate_area(self):
        """Calculates rectangle surface area boundary matrix via multiplication."""
        return self.__height * self.__width

    @override
    def show(self):
        """Renders the rectangle using simple nested loops for height and width grids."""
        for _ in range(self.__height):
            for _ in range(self.__width):
                print(" * ", end="")
            print()


@final
class Square(Rectangle):
    """
    Square entity demonstrating structural inheritance from the Rectangle class.
    Marked as final to prevent downstream mutation derivations.
    """
    def __init__(self, side):
        self.__side = side
        # Pass the uniform side constraint values down to map to the Rectangle attributes
        super().__init__(side, side)

    def get_side(self):
        """Retrieves side property securely mapping from inherited dimensions."""
        return self.get_height()

    @override
    def __str__(self):
        """Incorporate local square measurements along with inherited string representations."""
        return f"Square | side={self.__side}, {super().__str__()}"

    @override
    def show(self):
        """Renders an equilateral square shape to console rows and blocks."""
        for _ in range(self.__side):
            for _ in range(self.__side):
                print(" * ", end="")
            print()


class Triangle(Figure, ABC):
    """
    Intermediate abstract class structure outlining core baseline properties 
    shared across various triangle formats.
    """
    def __init__(self, height, base):
        self.__height = height
        self.__base = base
        super().__init__()

    def get_height(self):
        """Returns the foundational triangle vertical height constraint."""
        return self.__height

    def get_base(self):
        """Returns the foundational triangle horizontal baseline footprint."""
        return self.__base


@final
class RightTriangle(Triangle):
    """Orthogonal right-angled triangle implementation with execution overrides."""
    def __init__(self, height, base):
        self.__height = height
        self.__base = base
        super().__init__(height, base)

    @override
    def __str__(self):
        """Appends contextual specifications data over base figure summaries."""
        return f"RightTriangle | height={self.__height}, base={self.__base}, {super().__str__()}"

    @override
    def calculate_area(self):
        """Calculates right-triangle geometric bounds via half-product multiplication."""
        return 0.5 * (self.__height * self.__base)

    @override
    def show(self):
        """Renders an aligned right triangle by incrementally stepping row characters."""
        for row_index in range(self.__height):
            for _ in range(row_index):
                print(" * ", end="")
            print()


def main():
    # Instantiating various poly-shaped items to seed our operational collection array
    c1 = Circle(15)
    r1 = Rectangle(7, 15)
    s1 = Square(8)
    t1 = RightTriangle(12, 7)
    
    figures_list = [c1, r1, s1, t1]

    print()
    print("=== Displaying Object Metadata Strings (Implicit __str__ Verification) ===")
    for figure in figures_list:
        print(figure)
        
    print("\n=== Demonstrating Object Polymorphism (Implicit Execution of .show() Overrides) ===\n")
    for figure in figures_list:
        # Runtime polymorphism dynamically dispatches the correct 'show()' call per unique instance type
        figure.show()
        print()


if __name__ == "__main__":
    main()