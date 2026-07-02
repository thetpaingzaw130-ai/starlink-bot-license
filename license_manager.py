import json
import os
from datetime import datetime, timedelta

class LicenseManager:
    def __init__(self, keys_file='keys.json', users_file='users.json'):
        self.keys_file = keys_file
        self.users_file = users_file
        self.keys = self._load_json(self.keys_file)
        self.users = self._load_json(self.users_file)

    def _load_json(self, file_path):
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                try:
                    return json.load(f)
                except:
                    return {}
        return {}

    def _save_json(self, data, file_path):
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)

    def add_key(self, phone, days):
        expiry = datetime.now() + timedelta(days=days)
        self.keys[phone] = expiry.timestamp()
        self._save_json(self.keys, self.keys_file)
        return expiry

    def remove_key(self, phone):
        if phone in self.keys:
            del self.keys[phone]
            self._save_json(self.keys, self.keys_file)
            return True
        return False

    def link_user(self, chat_id, phone):
        self.users[str(chat_id)] = phone
        self._save_json(self.users, self.users_file)

    def check_access(self, chat_id):
        phone = self.users.get(str(chat_id))
        if not phone:
            return False, "not_registered"
        
        expiry_ts = self.keys.get(phone)
        if not expiry_ts:
            return False, "no_key"
        
        if datetime.now().timestamp() > expiry_ts:
            return False, "expired"
        
        return True, datetime.fromtimestamp(expiry_ts)

    def get_remaining_time(self, chat_id):
        phone = self.users.get(str(chat_id))
        if not phone or phone not in self.keys:
            return None
        
        expiry = datetime.fromtimestamp(self.keys[phone])
        remaining = expiry - datetime.now()
        if remaining.total_seconds() <= 0:
            return "Expired"
        
        days = remaining.days
        hours, remainder = divmod(remaining.seconds, 3600)
        minutes, _ = divmod(remainder, 60)
        
        parts = []
        if days > 0: parts.append(f"{days}d")
        if hours > 0: parts.append(f"{hours}h")
        if minutes > 0: parts.append(f"{minutes}m")
        return " ".join(parts) if parts else "Less than a minute"
