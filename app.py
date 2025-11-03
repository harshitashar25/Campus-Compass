"""
Campus Compass - Streamlit Web Interface
AI-powered chatbot for college information
"""

import streamlit as st
import os
from pathlib import Path
from dotenv import load_dotenv
from backend.vector_store import VectorStore
from backend.rag_pipeline import RAGPipeline
from backend.alerts import AlertSystem

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Campus Compass",
    page_icon="🗺️",
    layout="wide"
)

# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "rag_pipeline" not in st.session_state:
    st.session_state.rag_pipeline = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "initialized" not in st.session_state:
    st.session_state.initialized = False
if "alert_preferences" not in st.session_state:
    st.session_state.alert_preferences = {'registration': False, 'payment': False, 'exam': False, 'holiday': False}
if "subscribed_events" not in st.session_state:
    st.session_state.subscribed_events = []


def initialize_system():
    """Initialize the RAG system"""
    if st.session_state.initialized:
        return
    
    try:
        with st.spinner("Initializing Campus Compass..."):
            # Initialize vector store
            st.session_state.vector_store = VectorStore()
            
            # Check if vector store has documents
            info = st.session_state.vector_store.get_collection_info()
            if info['total_documents'] == 0:
                st.warning("⚠️ No documents found in vector database. Please add documents first.")
                st.session_state.initialized = False
                return
            
            # Initialize RAG pipeline
            st.session_state.rag_pipeline = RAGPipeline(st.session_state.vector_store)
            
            st.session_state.initialized = True
            st.success("✅ Campus Compass is ready!")
    
    except Exception as e:
        st.error(f"Failed to initialize: {e}")


def main():
    """Main application"""
    
    # Sidebar
    with st.sidebar:
        st.title("Campus Compass")
        st.markdown("### The AI Oracle for Your College")
        st.divider()
        
        # Initialize button
        if st.button("🔄 Initialize System", use_container_width=True):
            st.session_state.initialized = False
            initialize_system()
            st.rerun()
        
        # System info
        if st.session_state.initialized:
            info = st.session_state.vector_store.get_collection_info()
            st.info(f"📚 {info['total_documents']} documents indexed")
        
        st.divider()
        
        # Document management
        st.subheader("Document Management")
        st.markdown("""
        To add documents:
        1. Place PDF, DOCX, or TXT files in the `documents/` folder
        2. Run in terminal:
        ```bash
        python backend/vector_store.py rebuild
        ```
        3. Click "Initialize System"
        """)
        
        # Personalized Alerts section
        st.divider()
        st.subheader("🔔 Personalized Alerts")
        
        st.write("**Select events to track:**")
        col1, col2 = st.columns(2)
        
        with col1:
            registration = st.checkbox("📝 Registration", 
                                      value=st.session_state.alert_preferences.get('registration', False),
                                      key='check_registration')
            payments = st.checkbox("💳 Payments", 
                                  value=st.session_state.alert_preferences.get('payment', False),
                                  key='check_payment')
        
        with col2:
            exams = st.checkbox("📋 Exams", 
                               value=st.session_state.alert_preferences.get('exam', False),
                               key='check_exam')
            holidays = st.checkbox("🎉 Holidays", 
                                  value=st.session_state.alert_preferences.get('holiday', False),
                                  key='check_holiday')
        
        # Update preferences when changed
        st.session_state.alert_preferences['registration'] = registration
        st.session_state.alert_preferences['payment'] = payments
        st.session_state.alert_preferences['exam'] = exams
        st.session_state.alert_preferences['holiday'] = holidays
        
        # Get subscribed event types
        subscribed_types = [k for k, v in st.session_state.alert_preferences.items() if v]
        
        if subscribed_types:
            st.info(f"✓ Subscribed to: {', '.join([t.capitalize() for t in subscribed_types])}")
        
        # Check personalized alerts button
        if st.button("📅 Check My Alerts", use_container_width=True, type="primary"):
            if st.session_state.initialized:
                try:
                    alerts = AlertSystem(st.session_state.rag_pipeline)
                    
                    if subscribed_types:
                        # Get personalized alerts based on subscriptions
                        deadlines = alerts.check_user_subscriptions(subscribed_types, days_ahead=60)
                        
                        if deadlines:
                            st.success(f"📬 You have {len(deadlines)} upcoming event(s)!")
                            st.divider()
                            
                            for i, deadline in enumerate(deadlines[:15]):
                                # Color code by urgency
                                days = deadline['days_remaining']
                                if days <= 7:
                                    urgency_color = "🔴"
                                    urgency_text = "URGENT"
                                elif days <= 14:
                                    urgency_color = "🟠"
                                    urgency_text = "Soon"
                                else:
                                    urgency_color = "🟢"
                                    urgency_text = "Upcoming"
                                
                                # Display event in expandable card
                                with st.expander(
                                    f"{urgency_color} **{deadline['event_type'].upper()}** - {deadline['date'].strftime('%B %d, %Y')} ({urgency_text}: {days} days)",
                                    expanded=(days <= 7)  # Auto-expand urgent items
                                ):
                                    st.markdown(f"**Event:** {deadline['description']}")
                                    st.caption(f"📄 Source: {deadline['source']}")
                                    st.caption(f"📅 Date: {deadline['date'].strftime('%A, %B %d, %Y')}")
                        else:
                            st.success("✅ No upcoming alerts for your subscriptions!")
                    else:
                        st.warning("⚠️ Please select at least one event type to track")
                        
                except Exception as e:
                    st.error(f"Error checking alerts: {e}")
            else:
                st.warning("Please initialize the system first")
        
        # Optional: View all events
        with st.expander("📊 View All Events"):
            if st.button("View All Upcoming Events", use_container_width=True):
                if st.session_state.initialized:
                    try:
                        alerts = AlertSystem(st.session_state.rag_pipeline)
                        all_deadlines = alerts.get_upcoming_deadlines(days_ahead=60)
                        
                        if all_deadlines:
                            st.write(f"**Total Events:** {len(all_deadlines)}")
                            for deadline in all_deadlines:
                                st.markdown(f"• **{deadline['event_type'].upper()}**: {deadline['date'].strftime('%B %d, %Y')} - {deadline['description'][:80]}")
                        else:
                            st.info("No upcoming events found")
                    except Exception as e:
                        st.error(f"Error: {e}")
                else:
                    st.warning("Please initialize the system first")
    
    # Main content
    st.title("🗺️ Campus Compass")
    st.markdown("Ask anything about your college policies, deadlines, and information")
    
    # Initialize system on first load
    if not st.session_state.initialized:
        initialize_system()
    
    # Chat interface
    if st.session_state.initialized:
        # Display chat history
        for i, message in enumerate(st.session_state.chat_history):
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                
                # Display sources if available
                if "sources" in message and message["sources"]:
                    with st.expander("📄 Sources"):
                        for source in message["sources"]:
                            st.write(f"• {source}")
        
        # Chat input
        query = st.chat_input("Ask a question about your college...")
        
        if query:
            # Add user message to history
            st.session_state.chat_history.append({
                "role": "user",
                "content": query
            })
            
            # Display user message
            with st.chat_message("user"):
                st.markdown(query)
            
            # Generate and display response
            with st.chat_message("assistant"):
                with st.spinner("Searching documents..."):
                    try:
                        # Check if user wants a summary
                        if "summarize" in query.lower() or "tldr" in query.lower() or "summary" in query.lower():
                            style = "bullet" if "bullet" in query.lower() else "paragraph"
                            result = st.session_state.rag_pipeline.summarize_policy(query, style=style)
                            response = result['summary']
                            sources = result.get('sources', [])
                        else:
                            result = st.session_state.rag_pipeline.query(query)
                            response = result['answer']
                            sources = result.get('sources', [])
                        
                        st.markdown(response)
                        
                        # Display sources
                        if sources:
                            with st.expander("📄 Sources"):
                                for source in sources:
                                    st.write(f"• {source}")
                        
                        # Add assistant response to history
                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": response,
                            "sources": sources
                        })
                    
                    except Exception as e:
                        error_msg = f"Sorry, I encountered an error: {e}"
                        st.error(error_msg)
                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": error_msg
                        })
    else:
        # Show instructions if not initialized
        st.warning("⚠️ Campus Compass is not initialized. Please add documents and initialize the system.")
        
        st.markdown("""
        ### Getting Started
        
        1. **Add Documents**: Create a `documents/` folder and add your college documents (PDF, DOCX, TXT)
        
        2. **Build Vector Index**: Run this command in your terminal:
        ```bash
        python backend/vector_store.py rebuild
        ```
        
        3. **Initialize**: Click "🔄 Initialize System" in the sidebar
        
        4. **Start Asking**: Begin asking questions about your college!
        
        ### Example Questions
        
        - "What's the fine for a late library book?"
        - "When is the last day to drop a course?"
        - "Summarize the plagiarism policy"
        - "What are the registration deadlines?"
        """)
    
    # Footer
    st.divider()
    col1, col2, col3 = st.columns(3)
    with col2:
        st.caption("Campus Compass v1.0 - Your College Information Assistant")


if __name__ == "__main__":
    main()

