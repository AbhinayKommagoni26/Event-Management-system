from django.contrib.auth.base_user import BaseUserManager


class MyUserManager(BaseUserManager):
    def create_user(self, email, username='', phn_no=0, password=None, **extra_field):
        if not email:
            raise ValueError('Email is required')
        user = self.model(
            email=self.normalize_email(email),
            username=username,
            phn_no=phn_no,
            **extra_field
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, username='', phn_no=0, password=None, **extra_field):
        extra_field.setdefault('is_superuser', True)
        extra_field.setdefault('is_staff', True)
        extra_field.setdefault('is_admin', True)
        extra_field.setdefault('role', 'admin')
        user = self.create_user(email=email, username=username, phn_no=phn_no, password=password, **extra_field)
        return user
    
    def create_customer(self, email, username='', phn_no=0, password=None, **extra_field):
        extra_field.setdefault('is_customer', True)
        extra_field.setdefault('role', 'customer')
        user = self.create_user(email=email, username=username, phn_no=phn_no, password=password, **extra_field)
        return user
    
    def create_admin(self, email, username='', phn_no=0, password=None, **extra_field):
        extra_field.setdefault('is_staff', True)
        extra_field.setdefault('is_admin', True)
        extra_field.setdefault('role', 'admin')
        user = self.create_user(email=email, username=username, phn_no=phn_no, password=password, **extra_field)
        return user