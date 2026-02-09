#description- required, due-date- optional, tags- optional
class Task:
    def __init__(self, description, due_date=None, tags=None):
        self.description = description
        self.due_date = due_date
        self.tags = tags or []  # Default to empty list if None

#Converts Task object to dictionary for JSON serialization as JSON can't directly save Python objects, only basic types
    def to_dict(self):
        return {
            "description": self.description,
            "due_date": self.due_date,
            "tags": self.tags
        }

    @classmethod    
    #Creates Task object from dictionary (when loading from JSON)#
    # @classmethod: Special method that works on the class itself, not an instance
    #data.get(): Safely gets values from dictionary, returns None if key doesn't exist
    def from_dict(cls, data):
        return cls(
            description=data.get("description"),
            due_date=data.get("due_date"),
            tags=data.get("tags", [])
        )

#Purpose: Defines how task appears when printed
#Logic: Conditionally adds due date and tags if they exist
#Example output: "Buy groceries (Due: 2025-06-15) [Tags: shopping, urgent]"
    def __str__(self):
        tag_str = f" [Tags: {', '.join(self.tags)}]" if self.tags else ""
        due_str = f" (Due: {self.due_date})" if self.due_date else ""
        return f"{self.description}{due_str}{tag_str}"

#Purpose: Custom error types for specific situations
#TaskNumberError: Raised when user enters invalid task number
#EmptyTaskFileError: Raised when task file exists but is empty
class TaskNumberError(Exception):
    pass


class EmptyTaskFileError(Exception):
    pass
