import math
pi = math.pi

def circle_area(r):
  return pi*r*r

def circle_perimeter(r):
  return 2*pi*r

def rectangle_area(l,b):
  return l*b

def rectangle_perimeter(l,b):
  return 2*(l+b)


while True:
  print('\nPOLYGONS\ncircle\nrectangle\nexit')
  polygon = input('\nChoose the Polygon type or exit: ').lower()
  
  if polygon == 'circle':
    r = float(input("\nEnter the radius of circle: "))
    while True:
      print('\nCIRCLE PROPERTIES\narea\nperimeter\nback')
      property_choice = input('\nChoose the circle property or go back: ').lower()
      if property_choice=='area':
        c_area = circle_area(r)
        print(f'\nArea of circle with radius {r} = {c_area} sq. units')
      elif property_choice=='perimeter':
        c_perimeter = circle_perimeter(r)
        print(f'\nPerimeter of circle with radius {r} = {c_perimeter} units')
      elif property_choice=='back':
        break
      else:
        print('please select the correct polygon property')
         

  elif polygon == 'rectangle':
    l = float(input("\nEnter the length of rectangle: "))
    b = float(input("\nEnter the breadth of rectangle: "))
    while True:
      print('\nRECTANGLE PROPERTIES\narea\nperimeter\nback')
      property_choice = input('\nChoose the rectangle property or go back: ').lower()
      if property_choice == 'area':
        R_area = rectangle_area(l,b)
        print(f'\nArea of rectangle with length {l} and breadth {b} = {R_area} sq. units')
      elif property_choice== 'perimeter':
        R_perimeter = rectangle_perimeter(l,b)
        print(f'\nPerimeter of rectangle with length {l} and breadth {b} = {R_perimeter} units')
      elif property_choice=='back':
        break
      else:
        print('please select the correct polygon property')
        
  elif polygon == 'exit':
    break
  else:
    print('please select correct type of polygon or exit')