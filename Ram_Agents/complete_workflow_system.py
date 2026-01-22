"""
Complete Workflow System: Search → Scrape → Analyze → Human Approval → Feedback Loop
"""

import streamlit as st
import asyncio
from agent1_working import QueryUnderstandingAgent
from agent2_response_generation import ResponseGenerationAgent
import logging
from datetime import datetime

class CompleteWorkflowSystem:
    """
    Complete workflow system with human approval and feedback loop
    """
    
    def __init__(self):
        self.agent1 = QueryUnderstandingAgent()
        self.agent2 = ResponseGenerationAgent()
        self.logger = self._setup_logging()
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[logging.StreamHandler()]
        )
        return logging.getLogger(__name__)
    
    def process_query_with_approval(self, user_query: str, session_state: dict) -> dict:
        """
        Process query with human approval workflow
        """
        self.logger.info(f"🚀 Processing query with approval: '{user_query}'")
        
        # Step 1: Search and scrape top 5 results
        st.info("🔍 **Step 1**: Searching and scraping top 5 web results...")
        
        agent1_result = self.agent1.process_query(user_query)
        
        if not agent1_result.get('search_results', {}).get('all_results'):
            return {
                'status': 'error',
                'message': 'No search results found. Please try a different query.',
                'agent1_result': agent1_result
            }
        
        # Step 2: Extract full web content from top 5 results
        st.info("🌐 **Step 2**: Extracting full web content from top 5 results...")
        
        search_results = agent1_result['search_results']['all_results'][:5]  # Top 5 results
        full_context = self._extract_full_web_context(search_results)
        
        # Step 3: Generate answer using full context
        st.info("🤖 **Step 3**: Generating answer using full web context...")
        
        agent2_result = self.agent2.process_context_with_full_content(
            user_query, 
            agent1_result, 
            full_context
        )
        
        # Step 4: Prepare result for human approval
        result = {
            'status': 'success',
            'user_query': user_query,
            'search_results': search_results,
            'full_context': full_context,
            'agent2_answer': agent2_result,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'session_state': session_state
        }
        
        return result
    
    def _extract_full_web_context(self, search_results: list) -> dict:
        """
        Extract full web content from search results
        """
        full_context = {
            'total_results': len(search_results),
            'scraped_content': [],
            'summary': '',
            'key_information': []
        }
        
        for i, result in enumerate(search_results, 1):
            st.write(f"📄 Scraping content from result {i}: {result['title'][:50]}...")
            
            # Get the full web content
            content = result.get('content', '')
            if not content:
                content = f"Title: {result['title']}\nSnippet: {result.get('snippet', '')}"
            
            scraped_item = {
                'result_number': i,
                'title': result['title'],
                'url': result['url'],
                'content': content,
                'content_length': len(content),
                'key_points': self._extract_key_points(content)
            }
            
            full_context['scraped_content'].append(scraped_item)
            full_context['key_information'].extend(scraped_item['key_points'])
        
        # Create summary
        full_context['summary'] = self._create_context_summary(full_context['scraped_content'])
        
        return full_context
    
    def _extract_key_points(self, content: str) -> list:
        """
        Extract key points from web content
        """
        key_points = []
        
        # Split content into sentences
        sentences = content.split('.')
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 20 and any(keyword in sentence.lower() for keyword in 
                ['movie', 'film', 'showtime', 'theater', 'cinema', 'dallas', 'telugu', 'time', 'pm', 'am']):
                key_points.append(sentence)
        
        return key_points[:5]  # Limit to 5 key points per result
    
    def _create_context_summary(self, scraped_content: list) -> str:
        """
        Create a summary of all scraped content
        """
        total_content_length = sum(item['content_length'] for item in scraped_content)
        
        summary = f"""
**Web Content Summary:**
- Total Results Scraped: {len(scraped_content)}
- Total Content Length: {total_content_length:,} characters
- Average Content per Result: {total_content_length // len(scraped_content) if scraped_content else 0:,} characters

**Sources:**
"""
        
        for item in scraped_content:
            summary += f"- {item['title']} ({item['content_length']} chars)\n"
        
        return summary

def main():
    """
    Streamlit app for complete workflow system
    """
    st.set_page_config(
        page_title="Complete Workflow System",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 Complete Workflow System")
    st.subtitle("Search → Scrape → Analyze → Human Approval → Feedback Loop")
    
    # Initialize session state
    if 'workflow_system' not in st.session_state:
        st.session_state.workflow_system = CompleteWorkflowSystem()
    
    if 'query_history' not in st.session_state:
        st.session_state.query_history = []
    
    if 'current_result' not in st.session_state:
        st.session_state.current_result = None
    
    # Sidebar for system status
    with st.sidebar:
        st.header("🔧 System Status")
        st.success("✅ Agent 1: Query Understanding & Search")
        st.success("✅ Agent 2: Response Generation")
        st.success("✅ Web Scraping: Playwright")
        st.success("✅ Human Approval: Interactive")
        
        st.header("📊 Session Info")
        st.info(f"Queries Processed: {len(st.session_state.query_history)}")
        
        if st.session_state.current_result:
            st.info(f"Last Query: {st.session_state.current_result['user_query'][:30]}...")
    
    # Main interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 Enter Your Query")
        
        # Query input
        user_query = st.text_input(
            "What would you like to know?",
            placeholder="e.g., What are the Telugu movies playing in Dallas today?",
            key="user_query_input"
        )
        
        # Process button
        if st.button("🔍 Search & Analyze", type="primary"):
            if user_query:
                with st.spinner("Processing your query..."):
                    result = st.session_state.workflow_system.process_query_with_approval(
                        user_query, 
                        st.session_state
                    )
                    
                    if result['status'] == 'success':
                        st.session_state.current_result = result
                        st.session_state.query_history.append({
                            'query': user_query,
                            'timestamp': result['timestamp'],
                            'status': 'pending_approval'
                        })
                        st.rerun()
                    else:
                        st.error(f"❌ {result['message']}")
            else:
                st.warning("Please enter a query to search.")
    
    with col2:
        st.header("🎯 Quick Actions")
        
        if st.button("🔄 Reset Session"):
            st.session_state.query_history = []
            st.session_state.current_result = None
            st.rerun()
        
        if st.button("📋 View History"):
            if st.session_state.query_history:
                for i, item in enumerate(st.session_state.query_history, 1):
                    st.write(f"{i}. {item['query'][:40]}... ({item['status']})")
            else:
                st.info("No queries processed yet.")
    
    # Display current result for human approval
    if st.session_state.current_result:
        st.header("🤖 Generated Answer - Human Approval Required")
        
        result = st.session_state.current_result
        
        # Display search results
        with st.expander("🔍 Search Results & Web Content", expanded=False):
            st.subheader("📊 Context Summary")
            st.text(result['full_context']['summary'])
            
            st.subheader("🌐 Scraped Web Content")
            for item in result['full_context']['scraped_content']:
                with st.expander(f"Result {item['result_number']}: {item['title'][:60]}..."):
                    st.write(f"**URL:** {item['url']}")
                    st.write(f"**Content Length:** {item['content_length']} characters")
                    st.write(f"**Key Points:**")
                    for point in item['key_points']:
                        st.write(f"- {point}")
                    st.write(f"**Full Content:**")
                    st.text(item['content'][:500] + "..." if len(item['content']) > 500 else item['content'])
        
        # Display Agent 2 answer
        st.subheader("🤖 Agent 2 Generated Answer")
        st.markdown(result['agent2_answer'])
        
        # Human approval section
        st.header("👤 Human Approval Required")
        
        col_approve, col_reject = st.columns(2)
        
        with col_approve:
            if st.button("✅ Approve Answer", type="primary"):
                # Update query history
                for item in st.session_state.query_history:
                    if item['query'] == result['user_query']:
                        item['status'] = 'approved'
                        break
                
                st.success("✅ Answer approved! Query completed successfully.")
                st.session_state.current_result = None
                st.rerun()
        
        with col_reject:
            if st.button("❌ Reject Answer", type="secondary"):
                # Update query history
                for item in st.session_state.query_history:
                    if item['query'] == result['user_query']:
                        item['status'] = 'rejected'
                        break
                
                st.session_state.current_result = None
                st.rerun()
        
        # Feedback and rewrite section
        st.header("🔄 Feedback & Query Rewrite")
        
        st.info("💡 **If you rejected the answer, please rewrite your query below for better results:**")
        
        feedback_query = st.text_input(
            "Rewritten Query:",
            placeholder="e.g., Show me Telugu movie showtimes at AMC theaters in Dallas",
            key="feedback_query_input"
        )
        
        if st.button("🔍 Process Rewritten Query"):
            if feedback_query:
                with st.spinner("Processing rewritten query..."):
                    new_result = st.session_state.workflow_system.process_query_with_approval(
                        feedback_query, 
                        st.session_state
                    )
                    
                    if new_result['status'] == 'success':
                        st.session_state.current_result = new_result
                        st.session_state.query_history.append({
                            'query': feedback_query,
                            'timestamp': new_result['timestamp'],
                            'status': 'pending_approval'
                        })
                        st.rerun()
                    else:
                        st.error(f"❌ {new_result['message']}")
            else:
                st.warning("Please enter a rewritten query.")
    
    # Footer
    st.markdown("---")
    st.markdown("🤖 **Complete Workflow System** - Search → Scrape → Analyze → Human Approval → Feedback Loop")

if __name__ == "__main__":
    main()
