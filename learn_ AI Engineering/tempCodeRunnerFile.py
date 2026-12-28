def trime_message(self, max_number=4):
     if len(self.messages) < max_number:
        return
     system_messages = [m for m in self.messages if m['role'] == 'system']
     other_messages = [m for m in self.messages if m['role'] != 'system']

     trime_message = other_messages[-max_number:]

     self.messages = [*system_messages, *trime_message]

     