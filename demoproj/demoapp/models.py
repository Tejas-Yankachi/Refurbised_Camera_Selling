from django.db import models


class Camera(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    short_description = models.TextField()
    hero_image = models.URLField(blank=True)
    highlight = models.CharField(max_length=180, blank=True)
    rating = models.FloatField(default=4.5)

    def __str__(self) -> str:
        return self.name


class Review(models.Model):
    camera = models.ForeignKey(Camera, related_name="reviews", on_delete=models.CASCADE)
    user_name = models.CharField(max_length=80)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.user_name} on {self.camera}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=80)
    email = models.EmailField()
    subject = models.CharField(max_length=120)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.subject} from {self.name}"
