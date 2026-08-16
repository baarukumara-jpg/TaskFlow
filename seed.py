import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.database import SessionLocal, engine
from backend.models import Base, User, Project, Task
from backend.schemas import TaskCreate

def seed_database():
    """Seed the database with sample data for testing."""
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(User).count() > 0:
            print("Database already seeded. Skipping...")
            return
        
        print("Seeding database...")
        
        # Create users
        user1 = User(email="alice@example.com", name="Alice Johnson")
        user2 = User(email="bob@example.com", name="Bob Smith")
        db.add_all([user1, user2])
        db.commit()
        
        # Create projects
        project1 = Project(
            name="Website Redesign",
            description="Complete redesign of company website",
            owner_id=user1.id
        )
        project2 = Project(
            name="Mobile App Development",
            description="iOS and Android app development",
            owner_id=user2.id
        )
        project3 = Project(
            name="Data Migration",
            description="Migrate legacy data to new system",
            owner_id=user1.id
        )
        db.add_all([project1, project2, project3])
        db.commit()
        
        # Create tasks for project1
        tasks_data = [
            {"title": "Design homepage mockup", "priority": "high", "status": "pending", "due_date": "next friday"},
            {"title": "Create style guide", "priority": "medium", "status": "in_progress", "due_date": "tomorrow"},
            {"title": "Develop contact form", "priority": "medium", "status": "pending", "due_date": "next week"},
            {"title": "Setup analytics tracking", "priority": "low", "status": "completed", "due_date": "today"},
        ]
        
        for data in tasks_data:
            task = Task(
                title=data["title"],
                priority=data["priority"],
                status=data["status"],
                due_date=data["due_date"],
                project_id=project1.id
            )
            db.add(task)
        
        # Create tasks for project2
        tasks_data2 = [
            {"title": "Implement user authentication", "priority": "high", "status": "in_progress", "due_date": "tomorrow"},
            {"title": "Create API endpoints", "priority": "high", "status": "pending", "due_date": "next monday"},
            {"title": "Design app screens", "priority": "medium", "status": "pending", "due_date": "next week"},
            {"title": "Setup push notifications", "priority": "low", "status": "pending", "due_date": "whenever"},
        ]
        
        for data in tasks_data2:
            task = Task(
                title=data["title"],
                priority=data["priority"],
                status=data["status"],
                due_date=data["due_date"],
                project_id=project2.id
            )
            db.add(task)
        
        # Create tasks for project3
        tasks_data3 = [
            {"title": "Export data from old system", "priority": "high", "status": "pending", "due_date": "urgent"},
            {"title": "Clean and transform data", "priority": "medium", "status": "pending", "due_date": "next friday"},
            {"title": "Import to new database", "priority": "medium", "status": "pending", "due_date": "next week"},
        ]
        
        for data in tasks_data3:
            task = Task(
                title=data["title"],
                priority=data["priority"],
                status=data["status"],
                due_date=data["due_date"],
                project_id=project3.id
            )
            db.add(task)
        
        db.commit()
        print("Database seeded successfully!")
        print(f"Users: {db.query(User).count()}")
        print(f"Projects: {db.query(Project).count()}")
        print(f"Tasks: {db.query(Task).count()}")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()