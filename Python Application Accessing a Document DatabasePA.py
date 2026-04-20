# Nicholas Higuera
# Assignment: MongoDB CRUD Application
# Date: 2026-04-19
# Purpose: Python program to perform CRUD operations on MongoDB Amazon.ReviewData collection

from pymongo import MongoClient

# --- Connect to MongoDB server ---
client = MongoClient("mongodb://localhost:27017/")  # Use MongoDB Atlas URL if remote
db = client["Amazon"]
collection = db["ReviewData"]

# --- Create a new document ---
def create_document():
    """Create a new review document."""
    print("\n--- Create a New Review Document ---")
    review = {
        "review_id": input("Review ID: "),
        "product_id": input("Product ID: "),
        "reviewer_id": input("Reviewer ID: "),
        "stars": int(input("Stars (1-5): ")),
        "review_body": input("Review Body: "),
        "review_title": input("Review Title: "),
        "language": input("Language: "),
        "product_category": input("Product Category: ")
    }
    result = collection.insert_one(review)
    print(f"Document inserted with _id: {result.inserted_id}")

# --- Retrieve a single document ---
def find_one_document():
    """Retrieve a single document from the collection."""
    doc = collection.find_one()
    print("\n--- Sample Document ---")
    print(doc)

# --- Retrieve documents with filters ---
def find_documents():
    """Retrieve documents with advanced filters."""
    print("\n--- Filter Options ---")
    print("1. Stars >= value")
    print("2. Stars <= value")
    print("3. Word in review title")
    print("4. Word in review body")
    choice = input("Select filter (1-4): ")

    if choice == "1":
        stars = int(input("Enter minimum stars: "))
        docs = collection.find({"stars": {"$gte": stars}})
    elif choice == "2":
        stars = int(input("Enter maximum stars: "))
        docs = collection.find({"stars": {"$lte": stars}})
    elif choice == "3":
        word = input("Enter word to search in title: ")
        docs = collection.find({"review_title": {"$regex": word, "$options": "i"}})
    elif choice == "4":
        word = input("Enter word to search in review body: ")
        docs = collection.find({"review_body": {"$regex": word, "$options": "i"}})
    else:
        print("Invalid choice.")
        return

    print("\n--- Matching Documents ---")
    for doc in docs:
        print(doc)

# --- Update a document ---
def update_document():
    """Update a field in a document."""
    review_id = input("Enter Review ID of document to update: ")
    field = input("Enter field to update (stars, review_body, etc.): ")
    value = input("Enter new value: ")
    if field == "stars":
        value = int(value)

    result = collection.update_one({"review_id": review_id}, {"$set": {field: value}})
    if result.matched_count:
        print("Document updated successfully.")
        doc = collection.find_one({"review_id": review_id})
        print("New document has been updated to:")
        print(doc)
    else:
        print("Document not found.")

# --- Delete a specific document ---
def delete_document():
    """Delete a document by review_id."""
    review_id = input("Enter Review ID of document to delete: ")
    result = collection.delete_one({"review_id": review_id})
    if result.deleted_count:
        print("Document deleted successfully!")
    else:
        print("Document not found.")

# --- Remove all documents from the collection ---
def remove_all_documents():
    """Remove all documents in the collection."""
    collection.delete_many({})
    print("All documents removed from the collection.")

# --- Delete the entire collection ---
def delete_collection():
    """Delete the ReviewData collection."""
    db.drop_collection("ReviewData")
    print("Collection deleted from Amazon database.")

# --- Main menu ---
def main_menu():
    """Display main menu and handle user input."""
    while True:
        print("\n--- MongoDB ReviewData CRUD Menu ---")
        print("1. Create a new review document")
        print("2. Retrieve a single document")
        print("3. Retrieve documents with filters")
        print("4. Update a document")
        print("5. Delete a document")
        print("6. Remove all documents")
        print("7. Delete collection")
        print("0. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            create_document()
        elif choice == "2":
            find_one_document()
        elif choice == "3":
            find_documents()
        elif choice == "4":
            update_document()
        elif choice == "5":
            delete_document()
        elif choice == "6":
            remove_all_documents()
        elif choice == "7":
            delete_collection()
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")

# --- Run the program ---
if __name__ == "__main__":
    main_menu()
