from django.db import models
import random

class Quote(models.Model):
    text = models.TextField()
    author = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'"{self.text}" - {self.author}'
    
    def select_random_quote(self):
        """
        Select a random quote from the database.
        """
        # Count all quotes
        count = Quote.objects.all().count()
        # If there are no quotes, return an empty response with a 404 status code
        if count == 0:
            return None
        
        random_index = random.randint(0, count - 1)
        # Get that random quote
        random_quote = Quote.objects.all()[random_index]
        # Send the data as JSON
        return random_quote
    
    class Meta:
        ordering = ['-created_at']  # Newest quotes first
