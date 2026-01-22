"""
Agent 2: Context Analysis & Response Agent
Purpose: Analyze search context and generate intelligent responses
"""

import re
import json
from datetime import datetime
from typing import List, Dict, Any
import logging

class ResponseGenerationAgent:
    """
    Agent 2: Analyzes context and generates intelligent responses
    """
    
    def __init__(self):
        self.logger = self._setup_logging()
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[logging.StreamHandler()]
        )
        return logging.getLogger(__name__)
    
    def analyze_context(self, search_results: List[Dict], intent_analysis: Dict) -> Dict:
        """
        Analyze search results to extract relevant information
        """
        self.logger.info(f"Analyzing context from {len(search_results)} search results")
        
        # Extract information based on intent
        extracted_info = {
            'movie_info': [],
            'location_info': [],
            'time_info': [],
            'general_info': [],
            'key_entities': [],
            'relevant_urls': []
        }
        
        for result in search_results:
            # Use the actual web content that was scraped, not just title/snippet
            content = result.get('content', '') or f"{result['title']} {result['snippet']}"
            
            # Extract movie information
            if 'movie_search' in intent_analysis['detected_intents']:
                movie_data = self._extract_movie_info(content, result)
                if movie_data:
                    extracted_info['movie_info'].append(movie_data)
            
            # Extract location information
            if 'location_based' in intent_analysis['detected_intents']:
                location_data = self._extract_location_info(content, result)
                if location_data:
                    extracted_info['location_info'].append(location_data)
            
            # Extract time information
            if 'time_based' in intent_analysis['detected_intents']:
                time_data = self._extract_time_info(content, result)
                if time_data:
                    extracted_info['time_info'].append(time_data)
            
            # Extract general information
            general_data = self._extract_general_info(content, result)
            if general_data:
                extracted_info['general_info'].append(general_data)
            
            # Extract key entities
            entities = self._extract_entities(content)
            extracted_info['key_entities'].extend(entities)
            
            # Collect relevant URLs
            if self._is_relevant_url(result['url'], intent_analysis):
                extracted_info['relevant_urls'].append({
                    'url': result['url'],
                    'title': result['title'],
                    'relevance_score': self._calculate_relevance_score(content, intent_analysis)
                })
        
        # Remove duplicates and sort by relevance
        extracted_info['key_entities'] = list(set(extracted_info['key_entities']))
        extracted_info['relevant_urls'].sort(key=lambda x: x['relevance_score'], reverse=True)
        
        self.logger.info(f"Extracted {len(extracted_info['movie_info'])} movie info, {len(extracted_info['location_info'])} location info")
        return extracted_info
    
    def _extract_movie_info(self, content: str, result: Dict) -> Dict:
        """Extract movie-related information from web content"""
        movie_info = {
            'title': '',
            'language': '',
            'theater': '',
            'showtime': '',
            'url': result['url'],
            'source_title': result['title'],
            'content_preview': content[:200] + '...' if len(content) > 200 else content
        }
        
        # Enhanced movie title extraction patterns
        movie_patterns = [
            # Common Telugu movie patterns
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:movie|film|telugu)',
            r'(?:movie|film):\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+playing',
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+showtime',
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+telugu',
            r'telugu\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            # Specific movie names (common Telugu movies)
            r'(Pushpa|Salaar|RRR|Baahubali|KGF|Vikram|Ponniyin Selvan|Jawan|Pathaan)',
            # Movie titles with numbers
            r'([A-Z][a-z]+\s+\d+)',
            # Generic movie patterns
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:cinema|theater)',
            # Extract from URLs or titles
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:showtimes|tickets)'
        ]
        
        # Try to extract movie title
        for pattern in movie_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match and len(match.group(1).strip()) > 2:
                movie_info['title'] = match.group(1).strip()
                break
        
        # If no title found, try to extract from the source title
        if not movie_info['title']:
            title_patterns = [
                r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:movie|film|telugu)',
                r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:dallas|showtimes)',
                r'(?:dallas|telugu)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
            ]
            
            for pattern in title_patterns:
                match = re.search(pattern, result['title'], re.IGNORECASE)
                if match and len(match.group(1).strip()) > 2:
                    movie_info['title'] = match.group(1).strip()
                    break
        
        # Extract language
        languages = ['telugu', 'hindi', 'tamil', 'malayalam', 'kannada', 'english']
        for lang in languages:
            if lang in content.lower():
                movie_info['language'] = lang
                break
        
        # Enhanced theater information extraction
        theater_patterns = [
            # Common theater chains
            r'(AMC|Cinemark|Regal|Alamo|IMAX|Marcus|Harkins|Muvico)',
            # Theater with location
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:theater|cinema|cinemark|imax)',
            r'(?:theater|cinema):\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            # Dallas specific theaters
            r'dallas\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+dallas',
            # Theater names with numbers
            r'([A-Z][a-z]+\s+\d+)',
            # Generic theater patterns
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:movies|films)'
        ]
        
        for pattern in theater_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match and len(match.group(1).strip()) > 2:
                movie_info['theater'] = match.group(1).strip()
                break
        
        # Enhanced showtime extraction
        time_patterns = [
            # Standard time formats
            r'(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))',
            r'(\d{1,2}:\d{2})',
            # Showtime specific patterns
            r'(?:showtime|time):\s*(\d{1,2}:\d{2})',
            r'(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))\s*(?:PM|AM|am|pm)',
            # Multiple showtimes
            r'(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm)(?:\s*,\s*\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))*)',
            # Time ranges
            r'(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm)\s*-\s*\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))',
            # Today's showtimes
            r'(?:today|now)\s*(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))'
        ]
        
        for pattern in time_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                movie_info['showtime'] = match.group(1)
                break
        
        # If we have content but no specific movie info, still return general info
        if content and len(content) > 50:
            return movie_info
        
        return None
    
    def _extract_location_info(self, content: str, result: Dict) -> Dict:
        """Extract location-related information"""
        location_info = {
            'location': '',
            'address': '',
            'phone': '',
            'url': result['url'],
            'source_title': result['title']
        }
        
        # Extract location names
        locations = ['dallas', 'houston', 'austin', 'san antonio', 'fort worth']
        for loc in locations:
            if loc in content.lower():
                location_info['location'] = loc.title()
                break
        
        # Extract addresses
        address_patterns = [
            r'(\d+\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:St|Street|Ave|Avenue|Rd|Road))',
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:St|Street|Ave|Avenue|Rd|Road))'
        ]
        
        for pattern in address_patterns:
            match = re.search(pattern, content)
            if match:
                location_info['address'] = match.group(1)
                break
        
        # Extract phone numbers
        phone_pattern = r'(\d{3}[-.]?\d{3}[-.]?\d{4})'
        match = re.search(phone_pattern, content)
        if match:
            location_info['phone'] = match.group(1)
        
        # Only return if we found meaningful information
        if location_info['location'] or location_info['address']:
            return location_info
        
        return None
    
    def _extract_time_info(self, content: str, result: Dict) -> Dict:
        """Extract time-related information"""
        time_info = {
            'current_time': '',
            'date': '',
            'timezone': '',
            'url': result['url'],
            'source_title': result['title']
        }
        
        # Extract current time
        time_patterns = [
            r'(\d{1,2}:\d{2}:\d{2}\s*(?:AM|PM|am|pm))',
            r'(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))',
            r'(?:current time|time now):\s*(\d{1,2}:\d{2})'
        ]
        
        for pattern in time_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                time_info['current_time'] = match.group(1)
                break
        
        # Extract dates
        date_patterns = [
            r'(\d{1,2}/\d{1,2}/\d{4})',
            r'(\d{1,2}-\d{1,2}-\d{4})',
            r'(?:today|current date):\s*(\d{1,2}/\d{1,2}/\d{4})'
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, content)
            if match:
                time_info['date'] = match.group(1)
                break
        
        # Extract timezone
        timezone_patterns = [
            r'(UTC[+-]\d{1,2})',
            r'(EST|CST|MST|PST)',
            r'(GMT[+-]\d{1,2})'
        ]
        
        for pattern in timezone_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                time_info['timezone'] = match.group(1)
                break
        
        # Only return if we found meaningful information
        if time_info['current_time'] or time_info['date'] or time_info['timezone']:
            return time_info
        
        return None
    
    def _extract_general_info(self, content: str, result: Dict) -> Dict:
        """Extract general information"""
        general_info = {
            'key_facts': [],
            'url': result['url'],
            'source_title': result['title']
        }
        
        # Extract key facts (sentences with important information)
        sentences = content.split('.')
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 20 and any(word in sentence.lower() for word in ['is', 'are', 'was', 'were', 'has', 'have', 'will', 'can', 'should']):
                general_info['key_facts'].append(sentence)
        
        # Limit to 3 key facts
        general_info['key_facts'] = general_info['key_facts'][:3]
        
        # Only return if we found meaningful information
        if general_info['key_facts']:
            return general_info
        
        return None
    
    def _extract_entities(self, content: str) -> List[str]:
        """Extract key entities from content"""
        entities = []
        
        # Extract capitalized words (potential proper nouns)
        capitalized_words = re.findall(r'\b[A-Z][a-z]+\b', content)
        entities.extend(capitalized_words)
        
        # Extract numbers
        numbers = re.findall(r'\b\d+\b', content)
        entities.extend(numbers)
        
        # Extract URLs
        urls = re.findall(r'https?://[^\s]+', content)
        entities.extend(urls)
        
        return entities
    
    def _is_relevant_url(self, url: str, intent_analysis: Dict) -> bool:
        """Check if URL is relevant to the intent"""
        relevant_domains = [
            'imdb.com', 'rottentomatoes.com', 'fandango.com', 'movietickets.com',
            'cinemark.com', 'amctheatres.com', 'regmovies.com', 'time.com',
            'timeanddate.com', 'time.gov', 'nowrunning.com'
        ]
        
        for domain in relevant_domains:
            if domain in url.lower():
                return True
        
        return False
    
    def _calculate_relevance_score(self, content: str, intent_analysis: Dict) -> float:
        """Calculate relevance score for content"""
        score = 0.0
        
        # Check for intent-related keywords
        for intent in intent_analysis['detected_intents']:
            if intent == 'movie_search':
                movie_keywords = ['movie', 'film', 'cinema', 'theater', 'showtime', 'playing']
                score += sum(1 for keyword in movie_keywords if keyword in content.lower())
            
            elif intent == 'location_based':
                location_keywords = ['dallas', 'houston', 'austin', 'location', 'city']
                score += sum(1 for keyword in location_keywords if keyword in content.lower())
            
            elif intent == 'time_based':
                time_keywords = ['current', 'now', 'today', 'latest', 'time']
                score += sum(1 for keyword in time_keywords if keyword in content.lower())
        
        # Normalize score
        return min(score / 10.0, 1.0)
    
    def generate_response(self, user_query: str, intent_analysis: Dict, extracted_info: Dict, search_results: List[Dict]) -> str:
        """
        Generate intelligent response based on all available information
        """
        self.logger.info(f"Generating response for: '{user_query}'")
        
        # Start building response
        response_parts = []
        
        # Add greeting based on intent
        if 'movie_search' in intent_analysis['detected_intents']:
            response_parts.append("🎬 **Movie Information Found!**")
        elif 'location_based' in intent_analysis['detected_intents']:
            response_parts.append("📍 **Location Information Found!**")
        elif 'time_based' in intent_analysis['detected_intents']:
            response_parts.append("🕐 **Time Information Found!**")
        else:
            response_parts.append("🔍 **Information Found!**")
        
        # Add main content based on extracted information
        if extracted_info['movie_info']:
            response_parts.append(self._format_movie_response(extracted_info['movie_info']))
        
        if extracted_info['location_info']:
            response_parts.append(self._format_location_response(extracted_info['location_info']))
        
        if extracted_info['time_info']:
            response_parts.append(self._format_time_response(extracted_info['time_info']))
        
        if extracted_info['general_info']:
            response_parts.append(self._format_general_response(extracted_info['general_info']))
        
        # Add relevant URLs
        if extracted_info['relevant_urls']:
            response_parts.append(self._format_urls_response(extracted_info['relevant_urls']))
        
        # Add search metadata
        response_parts.append(self._format_metadata_response(intent_analysis, search_results))
        
        # Join all parts
        final_response = "\n\n".join(response_parts)
        
        self.logger.info(f"Generated response with {len(response_parts)} sections")
        return final_response
    
    def _format_movie_response(self, movie_info: List[Dict]) -> str:
        """Format movie information response"""
        if not movie_info:
            return ""
        
        response = "🎬 **Telugu Movies in Dallas Today:**\n\n"
        
        # Check if we have actual movie information
        has_movie_details = any(
            movie.get('title') and len(movie.get('title', '').strip()) > 2 or 
            movie.get('showtime') or 
            movie.get('theater')
            for movie in movie_info
        )
        
        if has_movie_details:
            # Show actual movie information
            for i, movie in enumerate(movie_info, 1):
                if movie.get('title') and len(movie.get('title', '').strip()) > 2:
                    response += f"{i}. **{movie['title']}**\n"
                else:
                    response += f"{i}. **Movie**\n"
                
                if movie.get('language'):
                    response += f"   📺 Language: {movie['language'].title()}\n"
                if movie.get('theater'):
                    response += f"   🎭 Theater: {movie['theater']}\n"
                if movie.get('showtime'):
                    response += f"   🕐 Showtime: {movie['showtime']}\n"
                
                response += f"   📋 Source: {movie['source_title']}\n"
                response += f"   🔗 URL: {movie['url']}\n\n"
        else:
            # Provide helpful fallback information
            response += "📋 **Movie Information Sources in Dallas:**\n\n"
            for i, movie in enumerate(movie_info, 1):
                response += f"{i}. **{movie['source_title']}**\n"
                response += f"   🔗 URL: {movie['url']}\n"
                
                # Show content preview if available
                content_preview = movie.get('content_preview', '')
                if content_preview and len(content_preview) > 20:
                    response += f"   📄 Description: {content_preview[:150]}...\n"
                else:
                    response += f"   📄 Description: Movie information and showtimes available at the source\n"
                response += "\n"
            
            response += "💡 **Note:** For current showtimes and specific movie listings, please visit the theater websites directly or check Fandango/AMC websites.\n\n"
        
        return response
    
    def _format_location_response(self, location_info: List[Dict]) -> str:
        """Format location information response"""
        if not location_info:
            return ""
        
        response = "📍 **Location Information:**\n\n"
        
        for i, location in enumerate(location_info, 1):
            response += f"{i}. **{location['location'] or 'Location'}**\n"
            if location['address']:
                response += f"   Address: {location['address']}\n"
            if location['phone']:
                response += f"   Phone: {location['phone']}\n"
            response += f"   Source: {location['source_title']}\n"
            response += f"   URL: {location['url']}\n\n"
        
        return response
    
    def _format_time_response(self, time_info: List[Dict]) -> str:
        """Format time information response"""
        if not time_info:
            return ""
        
        response = "🕐 **Time Information:**\n\n"
        
        for i, time in enumerate(time_info, 1):
            if time['current_time']:
                response += f"{i}. Current Time: {time['current_time']}\n"
            if time['date']:
                response += f"   Date: {time['date']}\n"
            if time['timezone']:
                response += f"   Timezone: {time['timezone']}\n"
            response += f"   Source: {time['source_title']}\n"
            response += f"   URL: {time['url']}\n\n"
        
        return response
    
    def _format_general_response(self, general_info: List[Dict]) -> str:
        """Format general information response"""
        if not general_info:
            return ""
        
        response = "📋 **Key Information:**\n\n"
        
        for i, info in enumerate(general_info, 1):
            response += f"{i}. **{info['source_title']}**\n"
            for fact in info['key_facts']:
                response += f"   • {fact}\n"
            response += f"   URL: {info['url']}\n\n"
        
        return response
    
    def _format_urls_response(self, relevant_urls: List[Dict]) -> str:
        """Format relevant URLs response"""
        if not relevant_urls:
            return ""
        
        response = "🔗 **Relevant Sources:**\n\n"
        
        for i, url_info in enumerate(relevant_urls[:5], 1):  # Limit to 5 URLs
            response += f"{i}. [{url_info['title']}]({url_info['url']})\n"
            response += f"   Relevance: {url_info['relevance_score']:.2f}\n\n"
        
        return response
    
    def _format_metadata_response(self, intent_analysis: Dict, search_results: List[Dict]) -> str:
        """Format metadata response"""
        response = "📊 **Search Information:**\n\n"
        response += f"• **Intent Detected:** {', '.join(intent_analysis['detected_intents'])}\n"
        response += f"• **Confidence:** {intent_analysis.get('confidence', 0.0):.2f}\n"
        response += f"• **Results Found:** {len(search_results)}\n"
        response += f"• **Search Method:** Google Search MCP Server\n"
        response += f"• **Timestamp:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        
        return response
    
    def process_context(self, user_query: str, agent1_result: Dict) -> str:
        """
        Main method to process context and generate response
        """
        self.logger.info(f"Processing context for: '{user_query}'")
        
        # Extract information from Agent 1 result
        intent_analysis = agent1_result['intent_analysis']
        search_results = agent1_result['search_results']['all_results']
        
        # Analyze context
        extracted_info = self.analyze_context(search_results, intent_analysis)
        
        # Generate response
        response = self.generate_response(user_query, intent_analysis, extracted_info, search_results)
        
        self.logger.info(f"Context processing completed. Response length: {len(response)} characters")
        return response
    
    def process_context_with_full_content(self, user_query: str, agent1_result: Dict, full_context: Dict) -> str:
        """
        Process context with full web content for comprehensive analysis
        """
        self.logger.info(f"Processing context with full content for: '{user_query}'")
        
        # Extract information from Agent 1 result
        intent_analysis = agent1_result['intent_analysis']
        
        # Create enhanced search results with full content
        enhanced_search_results = []
        for item in full_context['scraped_content']:
            enhanced_result = {
                'title': item['title'],
                'url': item['url'],
                'content': item['content'],
                'snippet': item['content'][:200] + '...' if len(item['content']) > 200 else item['content']
            }
            enhanced_search_results.append(enhanced_result)
        
        # Analyze context with full content
        extracted_info = self.analyze_context(enhanced_search_results, intent_analysis)
        
        # Generate comprehensive response
        response = self.generate_comprehensive_response(
            user_query, 
            intent_analysis, 
            extracted_info, 
            enhanced_search_results,
            full_context
        )
        
        self.logger.info(f"Full content processing completed. Response length: {len(response)} characters")
        return response
    
    def generate_comprehensive_response(self, user_query: str, intent_analysis: Dict, extracted_info: Dict, search_results: List[Dict], full_context: Dict) -> str:
        """
        Generate comprehensive response using full web content
        """
        self.logger.info(f"Generating comprehensive response for: '{user_query}'")
        
        # Start building response
        response_parts = []
        
        # Add greeting based on intent
        if 'movie_search' in intent_analysis['detected_intents']:
            response_parts.append("🎬 **Comprehensive Movie Information Found!**")
        elif 'location_based' in intent_analysis['detected_intents']:
            response_parts.append("📍 **Comprehensive Location Information Found!**")
        elif 'time_based' in intent_analysis['detected_intents']:
            response_parts.append("🕐 **Comprehensive Time Information Found!**")
        else:
            response_parts.append("🔍 **Comprehensive Information Found!**")
        
        # Add content summary
        response_parts.append(f"📊 **Content Analysis Summary:**")
        response_parts.append(f"- Total Web Pages Analyzed: {full_context['total_results']}")
        response_parts.append(f"- Total Content Processed: {sum(item['content_length'] for item in full_context['scraped_content']):,} characters")
        response_parts.append(f"- Key Information Points: {len(full_context['key_information'])}")
        
        # Add main content based on extracted information
        if extracted_info['movie_info']:
            response_parts.append(self._format_comprehensive_movie_response(extracted_info['movie_info'], full_context))
        
        if extracted_info['location_info']:
            response_parts.append(self._format_location_response(extracted_info['location_info']))
        
        if extracted_info['time_info']:
            response_parts.append(self._format_time_response(extracted_info['time_info']))
        
        if extracted_info['general_info']:
            response_parts.append(self._format_general_response(extracted_info['general_info']))
        
        # Add key information from full context
        if full_context['key_information']:
            response_parts.append(self._format_key_information_response(full_context['key_information']))
        
        # Add relevant URLs
        if extracted_info['relevant_urls']:
            response_parts.append(self._format_urls_response(extracted_info['relevant_urls']))
        
        # Add search metadata
        response_parts.append(self._format_metadata_response(intent_analysis, search_results))
        
        # Join all parts
        final_response = "\n\n".join(response_parts)
        
        self.logger.info(f"Generated comprehensive response with {len(response_parts)} sections")
        return final_response
    
    def _format_comprehensive_movie_response(self, movie_info: List[Dict], full_context: Dict) -> str:
        """Format comprehensive movie information response"""
        if not movie_info:
            return ""
        
        response = "🎬 **Comprehensive Movie Information:**\n\n"
        
        # Check if we have actual movie information
        has_movie_details = any(
            movie.get('title') and len(movie.get('title', '').strip()) > 2 or 
            movie.get('showtime') or 
            movie.get('theater')
            for movie in movie_info
        )
        
        if has_movie_details:
            # Show actual movie information
            for i, movie in enumerate(movie_info, 1):
                if movie.get('title') and len(movie.get('title', '').strip()) > 2:
                    response += f"{i}. **{movie['title']}**\n"
                else:
                    response += f"{i}. **Movie**\n"
                
                if movie.get('language'):
                    response += f"   📺 Language: {movie['language'].title()}\n"
                if movie.get('theater'):
                    response += f"   🎭 Theater: {movie['theater']}\n"
                if movie.get('showtime'):
                    response += f"   🕐 Showtime: {movie['showtime']}\n"
                
                response += f"   📋 Source: {movie['source_title']}\n"
                response += f"   🔗 URL: {movie['url']}\n\n"
        else:
            # Provide comprehensive fallback information
            response += "📋 **Comprehensive Movie Information Sources:**\n\n"
            for i, movie in enumerate(movie_info, 1):
                response += f"{i}. **{movie['source_title']}**\n"
                response += f"   🔗 URL: {movie['url']}\n"
                
                # Show content preview if available
                content_preview = movie.get('content_preview', '')
                if content_preview and len(content_preview) > 20:
                    response += f"   📄 Description: {content_preview[:150]}...\n"
                else:
                    response += f"   📄 Description: Movie information and showtimes available at the source\n"
                response += "\n"
            
            # Add key information from full context
            if full_context['key_information']:
                response += "🔍 **Key Information Found:**\n"
                for info in full_context['key_information'][:10]:  # Limit to 10 key points
                    response += f"• {info}\n"
                response += "\n"
            
            response += "💡 **Note:** For current showtimes and specific movie listings, please visit the theater websites directly or check Fandango/AMC websites.\n\n"
        
        return response
    
    def _format_key_information_response(self, key_information: List[str]) -> str:
        """Format key information response"""
        if not key_information:
            return ""
        
        response = "🔍 **Key Information from Web Sources:**\n\n"
        
        for i, info in enumerate(key_information[:15], 1):  # Limit to 15 key points
            response += f"{i}. {info}\n"
        
        if len(key_information) > 15:
            response += f"\n... and {len(key_information) - 15} more key points found in the web sources.\n"
        
        return response

def main():
    """
    Test the Response Generation Agent
    """
    print("🤖 Agent 2: Context Analysis & Response Agent")
    print("=" * 60)
    
    # Initialize agent
    agent = ResponseGenerationAgent()
    
    # Mock data for testing
    mock_search_results = [
        {
            'title': 'Telugu Movies in Dallas - Now Running',
            'url': 'https://nowrunning.com/dallas/telugu',
            'snippet': 'Telusu Kada Telugu movie playing at Cinemark Dallas. Showtimes: 2:30 PM, 6:00 PM, 9:30 PM'
        },
        {
            'title': 'Cinemark Dallas XD and IMAX',
            'url': 'https://cinemark.com/dallas',
            'snippet': 'Cinemark Dallas with IMAX screen. Enjoy recliners, popcorn, fast food. Current movies playing.'
        }
    ]
    
    mock_intent_analysis = {
        'detected_intents': ['movie_search', 'location_based'],
        'entities': {
            'movie_language': ['telugu'],
            'location': ['dallas']
        }
    }
    
    # Test context analysis
    print("🧪 Testing context analysis...")
    extracted_info = agent.analyze_context(mock_search_results, mock_intent_analysis)
    
    print(f"📊 Extracted {len(extracted_info['movie_info'])} movie info")
    print(f"📊 Extracted {len(extracted_info['location_info'])} location info")
    print(f"📊 Extracted {len(extracted_info['key_entities'])} key entities")
    
    # Test response generation
    print("\n🧪 Testing response generation...")
    response = agent.generate_response(
        "whats the telugu movies currently in dallas",
        mock_intent_analysis,
        extracted_info,
        mock_search_results
    )
    
    print("📝 Generated Response:")
    print("-" * 40)
    print(response)
    
    print("\n🎉 Agent 2 testing completed!")

if __name__ == "__main__":
    main()
