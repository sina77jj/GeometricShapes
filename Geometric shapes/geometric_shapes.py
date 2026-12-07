class GeometricShapes():
    
    def calculateArea(self):
        raise NotImplementedError("This method muust be implemented!")
        
    def calculatePerimeter():
        raise NotImplementedError("This method muust be implemented!")    
    
    def display(self):
        raise NotImplementedError("This method muust be implemented!")
    
class Circle(GeometricShapes):
        def __init__(self,radius):
            self.radius = radius
            
        def calculateArea(self):
            return 3.14 * self.radius * self.radius
        
        def calculatePerimeter(self):
            return 2 * 3.14 *self.radius
        
        def display(self):
            print("\nCircle:\n")
            
            r = self.radius
            for y in range(-r,r+1):
                for x in range(-2*r,2*r+1):
                    
                    distance = (x / 2) ** 2 + y **2
                    if abs(distance - r ** 2) <= r:
                        print("*", end="")
                    else:
                        print(" ", end="")
                        
                print()
            
            
class Rectangle(GeometricShapes):
        def __init__(self,width,heigh):
            self.width = width
            self.heigh = heigh
            
        def calculateArea(self):
            return self.width * self.heigh

        def calculatePerimeter(self):
            return 2*(self.width + self.heigh)
        
        def display(self):
            print("\nRectangle\n")
            for i in range(self.heigh):
                for j in range(self.width):
                    print("*",end="")
                    
                print()
                
                
class Triangle(GeometricShapes):
        def __init__(self,base,heigh):
            self.base = base
            self.heigh = heigh
            self.hypotenuse = (base ** 2+heigh **2)**0.5
            
        def calculateArea(self):
            return (self.base * self.heigh) / 2
        
        def calculatePerimeter(self):
            return self.base + self.heigh + self.hypotenuse
        
        def display(self):
            print("\nRight Triangle\n")
            for i in range(1,self.heigh+1):
                stars = int(i * self.base / self.heigh)
                stars = max(1, stars)
                print("*"*stars)
            
            
def main():
        
        while True:
            print("\n========== GEOMETRIC SHAPES ==========")
            print("1.Circle")
            print("2.Rectangle")
            print("3.Triangle")
            print("4.Exit")
            
            choice = input("Choose a sapes: ")
            
            if choice == "1":
                radius = int(input("Enter radius: "))
                
                if radius <=0:
                    print("radius must be positive!")
                    continue
                shape = Circle(radius)
                
            elif choice == "2":
                width = int(input("Enter Width: "))
                heigh = int(input("Enter Heigh: "))
                
                if width<=0 or heigh <=0:
                    print("Dimensions must be positive!")
                    continue
                shape = Rectangle(width,heigh)
                
            elif choice == "3":
                base = int(input("Enter base: "))
                height = int(input("Enter Heigh: "))
                
                if base<=0 or height<=0:
                    print("Dimensions must be positive!")
                    continue
                shape = Triangle(base,height)
                
            elif choice =="4":
                print("program finished!")
                break
            else:
                print("invalid choice!")
                continue
            
            print("\nArea",round(shape.calculateArea(), 2))
            print("\nPerimeter",round(shape.calculatePerimeter(), 2))
            
            shape.display()
            
if __name__ == "__main__":
     main()
                
            
        
            
            