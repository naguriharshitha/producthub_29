from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models

class JobMaster(models.Model):
    job_number = models.CharField(max_length=50, unique=True)
    customer_name = models.CharField(max_length=100)

    def __str__(self):
        return self.job_number

class User(AbstractUser):
    CATEGORY_CHOICES = [
        ('ADMIN', 'Admin'),
        ('SALES', 'Sales Representative'),
        ('PROCUREMENT', 'Procurement'),
        ('MANAGEMENT', 'Management'),
        ('FINANCE', 'Finance'),
    ]

    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    permission_by = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username
class SalesCall(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Call {self.id} - {self.user.username}"


class SalesResponse(models.Model):
    call = models.ForeignKey(SalesCall, on_delete=models.CASCADE, related_name="responses")
    question = models.CharField(max_length=255)
    answer = models.TextField()

    def __str__(self):
        return self.question

class Quote(models.Model):
    customer_name = models.CharField(max_length=100, unique=True)
    file = models.FileField(upload_to="quotes/")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.customer_name

class Inventory(models.Model):
    indoor_model = models.CharField(max_length=100, unique=True)
    outdoor_model = models.CharField(max_length=100)

    stock = models.IntegerField(default=0)
    booked = models.IntegerField(default=0)

    moq = models.IntegerField(default=0)

    def available(self):
        return self.stock - self.booked

    def __str__(self):
        return f"{self.indoor_model} / {self.outdoor_model}"

class Order(models.Model):
    inventory = models.OneToOneField(Inventory, on_delete=models.CASCADE)
    ordered_quantity = models.IntegerField(default=0)
    delivery_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Order - {self.inventory.indoor_model}"

# ✅ FIRST define JobQuantity
class JobQuantity(models.Model):
    job = models.ForeignKey(JobMaster, on_delete=models.CASCADE)
    pi_number = models.CharField(max_length=50)
    po_number = models.CharField(max_length=100, default="0")

    PI_STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]
    pi_status = models.CharField(max_length=20, choices=PI_STATUS_CHOICES)

    MSY_AMZ13VF_DA1 = models.PositiveIntegerField(default=0)
    MSY_AMZ18VF_DA1 = models.PositiveIntegerField(default=0)
    MSY_AMZ22VF_DA1 = models.PositiveIntegerField(default=0)
    MSY_AMZ24VF_DA1 = models.PositiveIntegerField(default=0)
    MSY_GZ13 = models.PositiveIntegerField(default=0)
    MSY_GZ18 = models.PositiveIntegerField(default=0)
    MSY_GZ22 = models.PositiveIntegerField(default=0)
    MSY_JZ13VF_DA1 = models.PositiveIntegerField(default=0)
    MSY_JZ18VF_DA1 = models.PositiveIntegerField(default=0)
    MSY_JZ22VF_DA1 = models.PositiveIntegerField(default=0)

    PAYMENT_STATUS = [
        ('Pending', 'Pending'),
        ('Paid', 'Paid'),
    ]
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS)

    DELIVERY_STATUS = [
        ('In Godown', 'In Godown'),
        ('On the Way', 'On the Way'),
        ('Delivered', 'Delivered'),
    ]
    delivery_status = models.CharField(max_length=20, choices=DELIVERY_STATUS, default='In Godown')

    def __str__(self):
        return self.job.job_number


# ✅ THEN define InternalPO
class InternalPO(models.Model):
    job = models.ForeignKey(JobQuantity, on_delete=models.CASCADE)
    po_number = models.CharField(max_length=100)
    po_file = models.FileField(upload_to='internal_po/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

# Common Model Choices (reuse everywhere)
MODEL_CHOICES = [
    ('MSY-AMZ13VF-DA1', 'MSY-AMZ13VF-DA1'),
    ('MSY-AMZ18VF-DA1', 'MSY-AMZ18VF-DA1'),
    ('MSY-AMZ22VF-DA1', 'MSY-AMZ22VF-DA1'),
    ('MSY-AMZ24VF-DA1', 'MSY-AMZ24VF-DA1'),
    ('MSY-GZ13', 'MSY-GZ13'),
    ('MSY-GZ18', 'MSY-GZ18'),
    ('MSY-GZ22', 'MSY-GZ22'),
    ('MSY-JZ13VF-DA1', 'MSY-JZ13VF-DA1'),
    ('MSY-JZ18VF-DA1', 'MSY-JZ18VF-DA1'),
    ('MSY-JZ22VF-DA1', 'MSY-JZ22VF-DA1'),
]


# ✅ Godown Stock Table
class GodownStock(models.Model):
    model_name = models.CharField(max_length=50, choices=MODEL_CHOICES, unique=True)
    stock_quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.model_name} - {self.stock_quantity}"


# ✅ Prebooked Stock Table
class PrebookedStock(models.Model):
    model_name = models.CharField(max_length=50, choices=MODEL_CHOICES, unique=True)
    quantity_prebooked = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.model_name} - {self.quantity_prebooked}"

class Job(models.Model):
    job_number = models.CharField(max_length=100)
    payment_status = models.CharField(max_length=50)

class Finance(models.Model):
    job = models.ForeignKey(JobMaster, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    pi_number = models.CharField(max_length=50, blank=True)
    payment_status = models.CharField(max_length=20, blank=True)
    receipt_number = models.CharField(max_length=50, blank=True)

    # ✅ ADD THIS FIELD
    is_stock_updated = models.BooleanField(default=False)

class CallA(models.Model):
    name = models.CharField(max_length=100, unique=True)
    area = models.CharField(max_length=200)

    rooms = models.IntegerField(null=True, blank=True)
    room_size = models.FloatField(null=True, blank=True)
    approx_area = models.FloatField(null=True, blank=True)

    series = models.CharField(max_length=10)

    ton_1 = models.IntegerField(default=0)
    ton_1_5 = models.IntegerField(default=0)
    ton_1_9 = models.IntegerField(default=0)

    power = models.FloatField()
    discount = models.FloatField()

    subtotal = models.FloatField()
    discount_amount = models.FloatField()
    gst = models.FloatField()
    grand_total = models.FloatField()

    # ✅ 👉 ADD IT HERE (anywhere inside class is fine)
    call_status = models.CharField(
        max_length=10,
        choices=[("Lost","Lost"),("Gained","Gained")],
        default="Lost"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class CallB(models.Model):
    customer_name = models.CharField(max_length=200, unique=True)
    billing_address = models.TextField()
    shipping_address = models.TextField()
    job = models.ForeignKey(JobMaster, on_delete=models.CASCADE)
    valid_for = models.IntegerField()

    ocf_file = models.FileField(upload_to="ocf/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Notification(models.Model):
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message

