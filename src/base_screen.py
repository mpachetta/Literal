from tkinter import *

class BaseScreen:
    def __init__(self, root):
        self.root = root
        self.widgets = []

    def add_widget(self, widget, **kwargs):
        self.widgets.append(widget)
        if 'grid' in kwargs:
            widget.grid(**kwargs['grid'])
        else:
            widget.pack(**kwargs.get('pack', {}))
        return widget

    def clean(self):
        for widget in self.widgets:
            widget.destroy()
        self.widgets = []

    def go_back(self):
        self.clean()
        # This will be overridden in subclasses to go to the correct previous screen
        pass
