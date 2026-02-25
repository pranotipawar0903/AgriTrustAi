from django.db import models

class Product(models.Model):

    # Product Info
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    quantity = models.IntegerField(default=0)
    unit = models.CharField(max_length=20, default="kg")
    harvest_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=50, default="Pending")
    batch = models.CharField(max_length=100, unique=True, default="TEMP")

    # ✅ NEW FIELD – Farmer Uploaded Image
    farmer_image = models.ImageField(
        upload_to="farmer_uploads/",
        null=True,
        blank=True
    )

    # Farm Info
    farm_name = models.CharField(max_length=100, default="Unknown Farm")
    farm_location = models.CharField(max_length=100, default="Unknown Location")
    farm_owner = models.CharField(max_length=100, default="Unknown Owner")
    farm_id = models.CharField(max_length=50, default="FARM000")

    # Retailer Info
    is_verified = models.BooleanField(default=False)
    safety_score = models.IntegerField(null=True, blank=True)
    lab_report = models.FileField(upload_to="lab_reports/", null=True, blank=True)

    def __str__(self):
        return self.name


class Rating(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=200)
    rating = models.IntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} - {self.rating}"