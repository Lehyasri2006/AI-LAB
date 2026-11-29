# Rule-Based Expert System for Computer Troubleshooting

print("====================================")
print(" COMPUTER TROUBLESHOOTING EXPERT SYSTEM")
print("====================================")

print("\nSelect your computer problem:")
print("1. Computer is not turning on")
print("2. Computer is running slowly")
print("3. Internet is not working")
print("4. Computer is overheating")
print("5. Keyboard is not working")

choice = input("\nEnter your choice (1-5): ")

# Rule-based decision making

if choice == '1':
    print("\nProblem: Computer is not turning on")
    print("Suggestion:")
    print("- Check the power cable.")
    print("- Check the power supply.")
    print("- Ensure the battery is charged.")

elif choice == '2':
    print("\nProblem: Computer is running slowly")
    print("Suggestion:")
    print("- Close unnecessary applications.")
    print("- Delete temporary files.")
    print("- Check available storage space.")

elif choice == '3':
    print("\nProblem: Internet is not working")
    print("Suggestion:")
    print("- Check Wi-Fi connection.")
    print("- Restart the router.")
    print("- Check network settings.")

elif choice == '4':
    print("\nProblem: Computer is overheating")
    print("Suggestion:")
    print("- Clean the cooling fan and air vents.")
    print("- Keep the computer in a ventilated area.")
    print("- Avoid using it on soft surfaces.")

elif choice == '5':
    print("\nProblem: Keyboard is not working")
    print("Suggestion:")
    print("- Check the keyboard connection.")
    print("- Restart the computer.")
    print("- Update or reinstall the keyboard driver.")

else:
    print("\nInvalid choice! Please select from 1 to 5.")

print("\nThank you for using the Expert System!")
