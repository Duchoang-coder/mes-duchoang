"""GUI Components for Pygame"""
import pygame
from typing import Optional, Callable
from .constants import *


class Button:
    """Clickable button component"""
    
    def __init__(self, x: int, y: int, width: int, height: int, 
                 text: str, color: tuple = BLUE, text_color: tuple = WHITE):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hovered = False
        self.clicked = False
    
    def draw(self, surface: pygame.Surface, font: pygame.font.Font):
        """Draw button on surface"""
        color = tuple(min(c + 30, 255) for c in self.color) if self.hovered else self.color
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, WHITE, self.rect, 2)
        
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)
    
    def handle_event(self, event: pygame.event.EventType) -> bool:
        """Handle mouse events, return True if clicked"""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered:
                self.clicked = True
                return True
        return False


class InputBox:
    """Text input component"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 placeholder: str = "", password: bool = False):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = ""
        self.placeholder = placeholder
        self.password = password
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0
    
    def draw(self, surface: pygame.Surface, font: pygame.font.Font):
        """Draw input box on surface"""
        color = LIGHT_BLUE if self.active else LIGHT_GRAY
        pygame.draw.rect(surface, BLACK, self.rect)
        pygame.draw.rect(surface, color, self.rect, 3)
        
        # Draw text
        if self.text:
            display_text = "*" * len(self.text) if self.password else self.text
        else:
            display_text = self.placeholder
        
        text_color = WHITE if self.text else MEDIUM_GRAY
        text_surface = font.render(display_text, True, text_color)
        text_rect = text_surface.get_rect(topleft=(self.rect.x + 10, self.rect.y + 8))
        surface.blit(text_surface, text_rect)
        
        # Draw cursor
        if self.active and self.cursor_visible:
            cursor_x = self.rect.x + 10 + text_surface.get_width()
            pygame.draw.line(surface, WHITE, (cursor_x, self.rect.y + 8),
                           (cursor_x, self.rect.y + self.rect.height - 8), 2)
    
    def handle_event(self, event: pygame.event.EventType) -> bool:
        """Handle keyboard and mouse events"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
        
        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                return True  # Signal that input is ready
            elif len(self.text) < 50:
                self.text += event.unicode
        
        # Update cursor visibility
        self.cursor_timer += 1
        if self.cursor_timer > 30:
            self.cursor_visible = not self.cursor_visible
            self.cursor_timer = 0
        
        return False
    
    def clear(self):
        """Clear the input box"""
        self.text = ""
    
    def get_text(self) -> str:
        """Get current text"""
        return self.text


class MessageBox:
    """Display widget for chat messages"""
    
    def __init__(self, x: int, y: int, width: int, height: int):
        self.rect = pygame.Rect(x, y, width, height)
        self.messages = []
        self.scroll_offset = 0
        self.line_height = 30
    
    def add_message(self, sender: str, message: str, timestamp: str = ""):
        """Add a message to the display"""
        self.messages.append({
            'sender': sender,
            'message': message,
            'timestamp': timestamp
        })
        # Auto-scroll to bottom
        self.scroll_to_bottom()
    
    def add_system_message(self, message: str):
        """Add a system message"""
        self.add_message("SYSTEM", message)
    
    def draw(self, surface: pygame.Surface, font: pygame.font.Font, small_font: pygame.font.Font):
        """Draw message box on surface"""
        pygame.draw.rect(surface, BLACK, self.rect)
        pygame.draw.rect(surface, LIGHT_GRAY, self.rect, 2)
        
        # Create clipping area
        surface.set_clip(self.rect)
        
        y_pos = self.rect.y + PADDING + self.scroll_offset
        
        for msg in self.messages:
            sender = msg['sender']
            text = msg['message']
            timestamp = msg['timestamp']
            
            # Color for different senders
            if sender == "SYSTEM":
                color = YELLOW
            elif sender == "YOU":
                color = GREEN
            else:
                color = LIGHT_BLUE
            
            # Draw sender and timestamp
            header = f"{sender}"
            if timestamp:
                header += f" [{timestamp}]"
            
            header_surface = small_font.render(header, True, color)
            surface.blit(header_surface, (self.rect.x + PADDING, y_pos))
            y_pos += 25
            
            # Draw message text (word wrap)
            words = text.split()
            line = ""
            for word in words:
                if len(line) + len(word) > 60:
                    text_surface = font.render(line, True, WHITE)
                    surface.blit(text_surface, (self.rect.x + PADDING + 20, y_pos))
                    y_pos += 25
                    line = word
                else:
                    line += word + " "
            
            if line:
                text_surface = font.render(line, True, WHITE)
                surface.blit(text_surface, (self.rect.x + PADDING + 20, y_pos))
                y_pos += 25
            
            y_pos += 5
        
        surface.set_clip(None)
    
    def scroll_to_bottom(self):
        """Scroll to bottom of messages"""
        total_height = len(self.messages) * self.line_height
        max_scroll = min(0, self.rect.height - total_height)
        self.scroll_offset = max_scroll
    
    def handle_event(self, event: pygame.event.EventType):
        """Handle scroll events"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4:  # Scroll up
                self.scroll_offset = min(0, self.scroll_offset + 30)
            elif event.button == 5:  # Scroll down
                self.scroll_offset = max(-len(self.messages) * self.line_height + self.rect.height,
                                        self.scroll_offset - 30)
    
    def clear(self):
        """Clear all messages"""
        self.messages = []
        self.scroll_offset = 0


class UserList:
    """Display widget for connected users"""
    
    def __init__(self, x: int, y: int, width: int, height: int):
        self.rect = pygame.Rect(x, y, width, height)
        self.users = []
    
    def set_users(self, users: list):
        """Update user list"""
        self.users = users
    
    def draw(self, surface: pygame.Surface, font: pygame.font.Font):
        """Draw user list on surface"""
        pygame.draw.rect(surface, BLACK, self.rect)
        pygame.draw.rect(surface, LIGHT_GRAY, self.rect, 2)
        
        # Title
        title_surface = font.render("Connected Users", True, LIGHT_BLUE)
        surface.blit(title_surface, (self.rect.x + PADDING, self.rect.y + 10))
        
        # Draw users
        y_pos = self.rect.y + 50
        for user in self.users:
            user_surface = font.render(f"• {user}", True, GREEN)
            surface.blit(user_surface, (self.rect.x + PADDING, y_pos))
            y_pos += 30
        
        # Show user count
        count_text = f"Total: {len(self.users)}"
        count_surface = font.render(count_text, True, YELLOW)
        surface.blit(count_surface, (self.rect.x + PADDING,
                                    self.rect.y + self.rect.height - 30))
