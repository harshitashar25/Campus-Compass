"""
Alert System
Handles calendar-based alerts and reminders
"""

import re
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from backend.rag_pipeline import RAGPipeline


class AlertSystem:
    """Manage academic calendar alerts and reminders"""
    
    def __init__(self, rag_pipeline: RAGPipeline):
        """
        Initialize alert system
        
        Args:
            rag_pipeline: RAGPipeline instance for retrieving calendar information
        """
        self.rag_pipeline = rag_pipeline
    
    def extract_dates_from_text(self, text: str) -> List[Dict]:
        """
        Extract dates mentioned in text
        
        Args:
            text: Text to parse for dates
            
        Returns:
            List of dictionaries with date information
        """
        dates = []
        
        # Common date patterns
        patterns = [
            r'(\w+day,?\s+\w+\s+\d{1,2},?\s+\d{4})',  # "Monday, January 15, 2024"
            r'(\d{1,2}/\d{1,2}/\d{4})',  # "01/15/2024"
            r'(\d{1,2}-\d{1,2}-\d{4})',  # "01-15-2024"
            r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}'
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                date_str = match.group(1)
                try:
                    # Try to parse the date
                    date_obj = self._parse_date_flexible(date_str)
                    if date_obj:
                        dates.append({
                            'raw_text': date_str,
                            'date': date_obj,
                            'context': text[max(0, match.start()-50):match.end()+50]
                        })
                except:
                    pass
        
        return dates
    
    def _parse_date_flexible(self, date_str: str) -> Optional[datetime]:
        """Parse date string with multiple formats"""
        formats = [
            '%A, %B %d, %Y',  # Monday, January 15, 2024
            '%B %d, %Y',  # January 15, 2024
            '%m/%d/%Y',  # 01/15/2024
            '%m-%d-%Y',  # 01-15-2024
            '%d/%m/%Y',  # 15/01/2024
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(date_str.strip(), fmt)
            except:
                continue
        
        return None
    
    def get_upcoming_deadlines(
        self, 
        days_ahead: int = 30,
        event_type: str = "all"
    ) -> List[Dict]:
        """
        Get upcoming deadlines from academic calendar
        
        Args:
            days_ahead: Number of days to look ahead
            event_type: Type of events ("registration", "payment", "all")
            
        Returns:
            List of upcoming deadlines with context
        """
        # Build query based on event type
        if event_type == "registration":
            query = "What are the registration deadlines and dates?"
        elif event_type == "payment":
            query = "What are the fee payment deadlines and due dates?"
        else:
            query = "What are the important dates and deadlines this semester?"
        
        # Retrieve relevant context
        results = self.rag_pipeline.retrieve_context(query, n_results=10)
        
        upcoming_events = []
        cutoff_date = datetime.now() + timedelta(days=days_ahead)
        
        for result in results:
            text = result['text']
            dates = self.extract_dates_from_text(text)
            
            for date_info in dates:
                event_date = date_info['date']
                if datetime.now() < event_date <= cutoff_date:
                    event_type_detected = self._detect_event_type(date_info['context'])
                    
                    upcoming_events.append({
                        'date': event_date,
                        'description': self._summarize_context(date_info['context']),
                        'source': result['metadata'].get('source', 'Unknown'),
                        'event_type': event_type_detected,
                        'days_remaining': (event_date - datetime.now()).days
                    })
        
        # Sort by date
        upcoming_events.sort(key=lambda x: x['date'])
        
        return upcoming_events
    
    def _detect_event_type(self, context: str) -> str:
        """Detect type of event from context"""
        context_lower = context.lower()
        
        if any(keyword in context_lower for keyword in ['registration', 'register', 'enroll']):
            return 'registration'
        elif any(keyword in context_lower for keyword in ['payment', 'fee', 'tuition', 'bill']):
            return 'payment'
        elif any(keyword in context_lower for keyword in ['exam', 'test', 'final']):
            return 'exam'
        elif any(keyword in context_lower for keyword in ['holiday', 'break', 'vacation']):
            return 'holiday'
        else:
            return 'other'
    
    def _summarize_context(self, context: str, max_length: int = 100) -> str:
        """Summarize event context"""
        # Clean and truncate
        summary = context.strip()
        if len(summary) > max_length:
            summary = summary[:max_length] + "..."
        return summary
    
    def check_user_subscriptions(
        self, 
        user_events: List[str],
        days_ahead: int = 30
    ) -> List[Dict]:
        """
        Check subscribed events for a user
        
        Args:
            user_events: List of event types user is subscribed to
            days_ahead: Number of days to look ahead
            
        Returns:
            List of upcoming events matching subscriptions
        """
        all_events = self.get_upcoming_deadlines(days_ahead=days_ahead)
        
        # Filter by user subscriptions
        relevant_events = [
            event for event in all_events 
            if event['event_type'] in user_events or 'all' in user_events
        ]
        
        return relevant_events
    
    def generate_alert_message(self, event: Dict) -> str:
        """
        Generate human-readable alert message
        
        Args:
            event: Event dictionary
            
        Returns:
            Formatted alert message
        """
        days = event['days_remaining']
        
        if days == 0:
            urgency = "TODAY"
        elif days == 1:
            urgency = "TOMORROW"
        elif days <= 7:
            urgency = "THIS WEEK"
        else:
            urgency = f"In {days} days"
        
        date_str = event['date'].strftime("%B %d, %Y")
        
        message = f"""ALERT: {urgency} ({date_str})

{event['description']}

Source: {event['source']}"""
        
        return message


if __name__ == "__main__":
    # Example usage
    from backend.vector_store import VectorStore
    from backend.rag_pipeline import RAGPipeline
    
    # Initialize components
    vs = VectorStore()
    rag = RAGPipeline(vs)
    alerts = AlertSystem(rag)
    
    # Get upcoming deadlines
    deadlines = alerts.get_upcoming_deadlines(days_ahead=60)
    
    print(f"Found {len(deadlines)} upcoming deadlines:\n")
    for deadline in deadlines:
        print(alerts.generate_alert_message(deadline))
        print("-" * 50)

