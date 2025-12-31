"""
Content Creator Module
Handles random selection of astrology topics
"""

import random


def contentCreator():
    """
    Select a random astrology topic from predefined list
    
    Returns:
        str: Random astrology topic
    """
    contents = [
        "Retrograde Mercury",
        "Full Moon energy",
        "Scorpio mystery",
        "Hidden talents of Pisces",
        "Saturn return",
        "Leo confidence",
        "Aquarius innovation"
    ]
    selection = random.choice(contents)
    return selection
