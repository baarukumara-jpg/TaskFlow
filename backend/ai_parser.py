import re
from typing import Dict, Optional, Tuple, List

def parse_task_description(description: str) -> Dict[str, Optional[str]]:
    """
    Parses a natural language task description into structured fields.
    Returns: {"title": str, "priority": str, "due_date_hint": Optional[str]}
    """
    # Step a: Create lowercased version for matching, keep original for title
    lower_desc = description.lower()
    original_desc = description
    
    # Step b: Priority detection
    priority = "medium"  # default
    priority_keywords_high = ["urgent", "asap"]
    priority_keywords_low = ["whenever", "low priority"]
    
    # Check for high priority first (wins over low)
    has_high = any(keyword in lower_desc for keyword in priority_keywords_high)
    has_low = any(keyword in lower_desc for keyword in priority_keywords_low)
    
    if has_high:
        priority = "high"
    elif has_low:
        priority = "low"
    # else remains "medium"
    
    # Step c: Due date detection
    due_date_keywords = [
        "today", "tomorrow", "next week",
        "next monday", "next tuesday", "next wednesday", "next thursday",
        "next friday", "next saturday", "next sunday",
        "monday", "tuesday", "wednesday", "thursday", 
        "friday", "saturday", "sunday"
    ]
    
    due_date_hint = None
    matched_date_phrase = None
    
    for keyword in due_date_keywords:
        if keyword in lower_desc:
            # For two-word phrases, check as whole phrase
            if keyword.startswith("next ") and " " in keyword:
                # Match the exact two-word phrase
                if keyword in lower_desc:
                    due_date_hint = keyword
                    matched_date_phrase = keyword
                    break
            else:
                # For single-word matches, ensure it's not part of a "next X" match
                # Check if we're in a "next X" context
                if keyword in ["monday", "tuesday", "wednesday", "thursday", 
                              "friday", "saturday", "sunday"]:
                    # Check if preceded by "next"
                    pattern = rf"next\s+{keyword}"
                    if re.search(pattern, lower_desc):
                        # Skip this match as it's part of a "next X" phrase
                        continue
                due_date_hint = keyword
                matched_date_phrase = keyword
                break
    
    # Step d: Title generation
    # Remove all priority keywords
    title = original_desc
    for keyword in priority_keywords_high + priority_keywords_low:
        # Case-insensitive replacement
        pattern = re.compile(re.escape(keyword), re.IGNORECASE)
        title = pattern.sub("", title)
    
    # Remove matched date phrase if found
    if matched_date_phrase:
        pattern = re.compile(re.escape(matched_date_phrase), re.IGNORECASE)
        title = pattern.sub("", title)
    
    # Clean up extra spaces
    title = re.sub(r'\s+', ' ', title).strip()
    
    # If title is empty, use placeholder
    if not title:
        title = "Untitled task"
    
    return {
        "title": title,
        "priority": priority,
        "due_date_hint": due_date_hint
    }