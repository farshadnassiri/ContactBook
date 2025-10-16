# Contact Book Application

A simple Python-based Contact Book application that allows you to manage your contacts with basic CRUD operations.

## Features

- **Add Contact**: Add new contacts with name, phone number, email, and address
- **View Contacts**: Display all contacts in an organized format
- **Edit Contact**: Update existing contact information (phone, email, or address)
- **Delete Contact**: Remove contacts from the book
- **Interactive Menu**: User-friendly command-line interface

## Project Structure

```
Contact Book/
├── src/
│   ├── main.py          # Main application file
│   └── readme.md        # Basic readme (empty)
├── test.ipynb           # Jupyter notebook for testing
└── README.md            # This file
```

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Installation

1. Clone or download this project
2. Navigate to the project directory
3. No additional installation steps required

## Usage

### Running the Application

```bash
cd "Contact Book/src"
python main.py
```

### Menu Options

When you run the application, you'll see the following menu:

```
--- Contact Book Application ---
1. Add contact
2. Edit contact
3. View contacts
4. Delete contact
5. Quit
```

### How to Use Each Feature

#### 1. Add Contact
- Enter contact name, phone number, email, and address
- The system will check if the contact already exists
- Success message confirms the contact was added

#### 2. Edit Contact
- Enter the name of the contact you want to edit
- For each field (phone, email, address), enter new information or press Enter to keep unchanged
- Only modified fields will be updated

#### 3. View Contacts
- Displays all contacts in alphabetical order by name
- Shows complete information for each contact

#### 4. Delete Contact
- Enter the name of the contact to delete
- Confirmation message appears upon successful deletion

#### 5. Quit
- Exits the application with a goodbye message

## Code Structure

### ContactBook Class

The application is built around a `ContactBook` class with the following methods:

- `__init__()`: Initializes an empty contacts dictionary
- `add_contact(name, phonenumber, email, address)`: Adds a new contact
- `view_contacts()`: Displays all contacts
- `delete_contact(name)`: Removes a contact
- `edit_contact(name, phone, email, address)`: Updates contact information

### Data Storage

Contacts are stored in a Python dictionary with the following structure:
```python
{
    "Contact Name": {
        "phone": "phone_number",
        "email": "email_address", 
        "address": "physical_address"
    }
}
```

## Testing

The project includes a `test.ipynb` Jupyter notebook for testing the ContactBook functionality.

## Error Handling

The application includes basic error handling:
- Prevents duplicate contact entries
- Handles invalid menu choices
- Provides user-friendly error messages
- Gracefully handles exceptions

## Future Enhancements

Potential improvements for this project:
- Data persistence (save/load from file)
- Search functionality
- Contact categories/groups
- Import/export features
- GUI interface
- Data validation and formatting

## Author

This project is part of the Project-Based Python learning exercises.

## License

This project is for educational purposes.
