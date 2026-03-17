from abc import ABC, abstractmethod
from typing import Optional
from datetime import datetime


class User(ABC):
    """Abstract base class for all user types in the system."""
    
    def __init__(
        self,
        user_id: str,
        email: str,
        first_name: str,
        last_name: str,
        date_of_birth: datetime,
        is_active: bool = True
    ):
        self._user_id = user_id
        self._email = email
        self._first_name = first_name
        self._last_name = last_name
        self._date_of_birth = date_of_birth
        self._is_active = is_active
        self._created_at = datetime.now()
        self._updated_at = datetime.now()
    
    @property
    def user_id(self) -> str:
        return self._user_id
    
    @property
    def email(self) -> str:
        return self._email
    
    @property
    def first_name(self) -> str:
        return self._first_name
    
    @property
    def last_name(self) -> str:
        return self._last_name
    
    @property
    def full_name(self) -> str:
        return f"{self._first_name} {self._last_name}"
    
    @property
    def date_of_birth(self) -> datetime:
        return self._date_of_birth
    
    @property
    def is_active(self) -> bool:
        return self._is_active
    
    @property
    def created_at(self) -> datetime:
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        return self._updated_at
    
    def update_profile(self, first_name: str, last_name: str, email: str) -> None:
        """Update user profile information."""
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._updated_at = datetime.now()
    
    def deactivate(self) -> None:
        """Deactivate the user account."""
        self._is_active = False
        self._updated_at = datetime.now()
    
    def activate(self) -> None:
        """Activate the user account."""
        self._is_active = True
        self._updated_at = datetime.now()
    
    @abstractmethod
    def get_role(self) -> str:
        """Get the role of the user."""
        pass