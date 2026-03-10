"""Main GUI Window for Messenger Server"""
import pygame
import sys
from typing import Optional
from .constants import *
from .components import Button, InputBox, MessageBox, UserList
from ..server.server import MessengerServer


class MessengerGUI:
    """Main GUI Application"""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("MES Messenger Server")
        self.clock = pygame.time.Clock()
        self.running = True
        self.font_large = pygame.font.Font(None, FONT_LARGE)
        self.font_medium = pygame.font.Font(None, FONT_MEDIUM)
        self.font_small = pygame.font.Font(None, FONT_SMALL)
        self.font_tiny = pygame.font.Font(None, FONT_TINY)
        
        self.server: Optional[MessengerServer] = None
        self.server_thread = None
        self.state = "SETUP"  # SETUP, RUNNING, ERROR
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup UI elements for server setup screen"""
        # Title
        self.title_y = 50
        
        # Password input
        self.password_input = InputBox(
            PADDING, 150, SCREEN_WIDTH - 2 * PADDING, INPUT_HEIGHT,
            placeholder="Enter server password", password=True
        )
        
        # Port input
        self.port_input = InputBox(
            PADDING, 220, SCREEN_WIDTH - 2 * PADDING, INPUT_HEIGHT,
            placeholder="Server port (default: 5555)", password=False
        )
        
        # Start button
        self.start_button = Button(
            SCREEN_WIDTH // 2 - 100, 300, 200, BUTTON_HEIGHT,
            "Start Server", GREEN
        )
        
        # Message box for server output
        self.message_box = MessageBox(PADDING, 380, SCREEN_WIDTH - 2 * PADDING, 250)
        
        # User list
        self.user_list = UserList(SCREEN_WIDTH - 250, 50, 230, 320)
        
        # Chat input (not shown in setup)
        self.chat_input = InputBox(
            PADDING, SCREEN_HEIGHT - 60, SCREEN_WIDTH - 2 * PADDING - 140, INPUT_HEIGHT
        )
        
        # Send button
        self.send_button = Button(
            SCREEN_WIDTH - 130, SCREEN_HEIGHT - 60, 120, INPUT_HEIGHT,
            "Send", GREEN
        )
        
        # Stop button
        self.stop_button = Button(
            PADDING, SCREEN_HEIGHT - 60, 100, INPUT_HEIGHT,
            "Stop Server", RED
        )
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if self.state == "SETUP":
                self._handle_setup_events(event)
            elif self.state == "RUNNING":
                self._handle_running_events(event)
    
    def _handle_setup_events(self, event: pygame.event.EventType):
        """Handle events during setup"""
        self.password_input.handle_event(event)
        self.port_input.handle_event(event)
        
        if self.start_button.handle_event(event):
            self._start_server()
    
    def _handle_running_events(self, event: pygame.event.EventType):
        """Handle events during running"""
        if self.chat_input.handle_event(event):
            self._send_chat_message()
        
        self.message_box.handle_event(event)
        
        if self.send_button.handle_event(event):
            self._send_chat_message()
        
        if self.stop_button.handle_event(event):
            self._stop_server()
    
    def _start_server(self):
        """Start the messenger server"""
        password = self.password_input.get_text()
        port_text = self.port_input.get_text()
        
        if not password:
            self.message_box.add_system_message("Error: Password cannot be empty!")
            return
        
        try:
            port = int(port_text) if port_text else 5555
        except ValueError:
            self.message_box.add_system_message("Error: Invalid port number!")
            return
        
        try:
            self.server = MessengerServer('0.0.0.0', port, password)
            self.message_box.add_system_message(f"Starting server on port {port}...")
            
            # Start server in a thread
            import threading
            self.server_thread = threading.Thread(target=self.server.start, daemon=True)
            self.server_thread.start()
            
            self.state = "RUNNING"
            self.message_box.add_system_message(f"✓ Server started successfully!")
            self.message_box.add_system_message(f"Password: {'*' * len(password)}")
            
        except Exception as e:
            self.message_box.add_system_message(f"Error starting server: {str(e)}")
    
    def _stop_server(self):
        """Stop the messenger server"""
        if self.server:
            self.server.stop()
            self.state = "SETUP"
            self.message_box.clear()
            self.chat_input.clear()
            self.message_box.add_system_message("Server stopped")
    
    def _send_chat_message(self):
        """Send a chat message (server announcement)"""
        message = self.chat_input.get_text()
        if message and self.server:
            self.server._broadcast_message(None, message, "SERVER")
            self.chat_input.clear()
    
    def update(self):
        """Update server and GUI state"""
        if self.state == "RUNNING" and self.server:
            # Update user list
            users = self.server.get_connected_users()
            self.user_list.set_users(users)
    
    def draw(self):
        """Draw the GUI"""
        self.screen.fill(DARK_GRAY)
        
        if self.state == "SETUP":
            self._draw_setup()
        elif self.state == "RUNNING":
            self._draw_running()
    
    def _draw_setup(self):
        """Draw setup screen"""
        # Title
        title_surface = self.font_large.render("MES Messenger Server", True, WHITE)
        self.screen.blit(title_surface, (PADDING, self.title_y))
        
        subtitle_surface = self.font_small.render(
            "Setup your messenger server - Set password and port", True, LIGHT_GRAY)
        self.screen.blit(subtitle_surface, (PADDING, self.title_y + 40))
        
        # Labels
        pass_label = self.font_medium.render("Server Password:", True, WHITE)
        self.screen.blit(pass_label, (PADDING, 120))
        
        port_label = self.font_medium.render("Server Port:", True, WHITE)
        self.screen.blit(port_label, (PADDING, 190))
        
        # Input boxes
        self.password_input.draw(self.screen, self.font_medium)
        self.port_input.draw(self.screen, self.font_medium)
        
        # Start button
        self.start_button.draw(self.screen, self.font_medium)
        
        # Message box
        self.message_box.draw(self.screen, self.font_small, self.font_tiny)
    
    def _draw_running(self):
        """Draw running screen"""
        # Title
        title_surface = self.font_large.render("MES Messenger Server - RUNNING", True, GREEN)
        self.screen.blit(title_surface, (PADDING, 10))
        
        # User list
        self.user_list.draw(self.screen, self.font_medium)
        
        # Message box
        self.message_box.draw(self.screen, self.font_small, self.font_tiny)
        
        # Chat input
        self.chat_input.draw(self.screen, self.font_medium)
        self.send_button.draw(self.screen, self.font_small)
        self.stop_button.draw(self.screen, self.font_small)
        
        # Info
        info_text = "Send announcements to all connected users"
        info_surface = self.font_tiny.render(info_text, True, LIGHT_GRAY)
        self.screen.blit(info_surface, (PADDING, SCREEN_HEIGHT - 90))
    
    def run(self):
        """Main GUI loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            
            pygame.display.flip()
            self.clock.tick(60)
        
        # Cleanup
        if self.server:
            self.server.stop()
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    app = MessengerGUI()
    app.run()
