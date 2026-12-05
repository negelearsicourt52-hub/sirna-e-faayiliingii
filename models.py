import os
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

def validate_pdf_extension(value):
    ext = os.path.splitext(value.name)[1]
    if ext.lower() != '.pdf':
        raise ValidationError('Faayilii PDF qofatu hayyamama.')

class Dhaabbata(models.Model):
    maqaa = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.maqaa

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    dhaabbata = models.ForeignKey(Dhaabbata, on_delete=models.SET_NULL, null=True, blank=True)
    gahee_hojii = models.CharField(max_length=100, default='Qorataa')
    mallattoo_suuraa = models.ImageField(upload_to='signatures/', blank=True, null=True, verbose_name="Mallattoo Fayyadamaa")

    def __str__(self):
        return f"{self.user.username} - {self.dhaabbata}"

class HidhamaaQabame(models.Model):
    dhaabbata = models.ForeignKey(Dhaabbata, on_delete=models.SET_NULL, null=True, blank=True)
    guutummaa_maqaa = models.CharField(max_length=255)
    lakkoofsa_id = models.CharField(max_length=100, blank=True, null=True)
    seenaa_fi_sababa_toonannoo = models.TextField()
    suuraa_hidhamaa = models.ImageField(upload_to='hidhamaa_suuraa/', blank=True, null=True)
    qorataa_galche = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    guyyaa_galmaawe = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.guutummaa_maqaa} ({self.lakkoofsa_id})"

class EeruuGalmeeWorkflow(models.Model):
    HAALA_CHOICES = [
        ('EERUU_FUUDHAME', '1. Eeruu Fudhatame'),
        ('QORANNOODHAAF', '2. Qorannoorra Jira'),
        ('INSPEKTORAN_MIRKANAWEE', '3. Inspectoran Mirkanaawe'),
        ('ABBAA_ALANGAATTI_ERGAME', '4. Waajjira Abbaa Alangaatti Ergame'),
        ('MANA_MURTIITTI_GALMEEFFAME', '5. Lakk. Galmee Kennameefii Mana Murtiitti Darbe'),
        ('DEEBI_EERUU', 'Deebi\'eera (Rejected)'),
    ]
    
    kutaa = models.CharField(max_length=50, choices=[('YAKKA', 'Yakka'), ('HARIIROO', 'Hariiroo Hawaasaa')])
    
    # Odeeffannoo Eeruu/Iyyata Kennaa
    maqaa_eeruu_kennaa = models.CharField(max_length=255, verbose_name="Maqaa Eeruu/Iyyata Kennaa", blank=True, null=True)
    saala = models.CharField(max_length=20, blank=True, null=True)
    umurii = models.CharField(max_length=20, blank=True, null=True)
    sad_barnootaa = models.CharField(max_length=100, blank=True, null=True)
    sabummaa = models.CharField(max_length=100, blank=True, null=True)
    lamummaa = models.CharField(max_length=100, blank=True, null=True)
    amantaa = models.CharField(max_length=100, blank=True, null=True)
    hojii = models.CharField(max_length=100, blank=True, null=True)
    
    # Teessoo
    naannoo = models.CharField(max_length=100, blank=True, null=True)
    godina = models.CharField(max_length=100, blank=True, null=True)
    aanaa = models.CharField(max_length=100, blank=True, null=True)
    magaalaa = models.CharField(max_length=100, blank=True, null=True)
    ganda = models.CharField(max_length=100, blank=True, null=True)
    lakk_manaa = models.CharField(max_length=50, blank=True, null=True)
    lakk_bilbilaa = models.CharField(max_length=50, blank=True, null=True)

    # Gosa Yakkaa fi Yeroo
    gosa_yakkaa = models.CharField(max_length=255, blank=True, null=True)
    guyyaa_raawwate = models.DateField(blank=True, null=True)
    saaa_raawwate = models.CharField(max_length=50, blank=True, null=True)

    # Iddoo Yakkii Itti Rawwate
    iddoo_godina = models.CharField(max_length=100, blank=True, null=True)
    iddoo_aanaa = models.CharField(max_length=100, blank=True, null=True)
    iddoo_ganda = models.CharField(max_length=100, blank=True, null=True)
    iddoo_addaa = models.CharField(max_length=255, blank=True, null=True)

    # Haala Raawwii
    haala_raawwii_yakkichaa = models.TextField(verbose_name="Haala Raawwii Yakkichaa fi Miidhaa Qaqqabe", blank=True, null=True)

    # Ragaalee fi Shakamtoota
    ragaa_namootaa = models.TextField(blank=True, null=True)
    ragaa_teeknikaa = models.TextField(blank=True, null=True)
    shakamtoota = models.TextField(blank=True, null=True)

    # Workflow fields
    mataduree_eeruu = models.CharField(max_length=255, blank=True, null=True)
    ibsa_eeruu = models.TextField(blank=True, null=True)
    faayila_eeruu = models.FileField(upload_to='eeruu_pdfs/', validators=[validate_pdf_extension], blank=True, null=True)
    
    dhaabbata_erge = models.ForeignKey(Dhaabbata, on_delete=models.CASCADE, related_name='eeruu_erge')
    qorataa_assigned = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='eeruu_qorataa')
    
    inspector_mirkaneesse = models.BooleanField(default=False)
    yaada_inspector = models.TextField(blank=True, null=True)
    
    abbaa_alangaa_ilaale = models.BooleanField(default=False)
    yaada_abbaa_alangaa = models.TextField(blank=True, null=True)
    lakkoofsa_galmee_mm = models.CharField(max_length=100, blank=True, null=True)
    guyyaa_beellamaa = models.DateField(blank=True, null=True)
    
    qorataa_signature = models.CharField(max_length=255, blank=True, null=True)
    chaappaa_dhaabbataa = models.BooleanField(default=True)
    
    haala = models.CharField(max_length=50, choices=HAALA_CHOICES, default='EERUU_FUUDHAME')
    guyyaa_uumame = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Eeruu: {self.maqaa_eeruu_kennaa} - {self.gosa_yakkaa}"

class Galmee(models.Model):
    KUTAA_CHOICES = [('YAKKA', 'Yakka'), ('HARIIROO', 'Hariiroo Hawaasaa')]
    TAJAAJILA_CHOICES = [
        ('GALMEE_QORANNOO', 'Galmee qorannoo'),
        ('HIMATA_ERGUU', 'Himata erguu'),
        ('YEROO_BEELLAMAA', 'Yeroo beellamaa'),
        ('MURTII', 'Murtii'),
        ('XALAYAA', 'Xalayaa gara garaa'),
    ]
    HAALA_CHOICES = [
        ('PENDING', 'Pending'), 
        ('ACCEPTED', 'Accepted'), 
        ('REJECTED', 'Rejected'), 
        ('RESUBMITTED', 'Resubmitted')
    ]

    dhaabbata_erge = models.ForeignKey(Dhaabbata, on_delete=models.CASCADE, related_name='galmee_erge')
    dhaabbata_fudhatu = models.ForeignKey(Dhaabbata, on_delete=models.CASCADE, related_name='galmee_fudhatu')
    namni_erge = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    kutaa = models.CharField(max_length=50, choices=KUTAA_CHOICES)
    tajaajila = models.CharField(max_length=50, choices=TAJAAJILA_CHOICES, default='GALMEE_QORANNOO')
    faayila = models.FileField(upload_to='galmee_pdfs/', validators=[validate_pdf_extension])
    ibsa_dabalataa = models.TextField(blank=True, null=True)
    
    haala = models.CharField(max_length=20, choices=HAALA_CHOICES, default='PENDING')
    lakkoofsa_galmee_mm = models.CharField(max_length=100, blank=True, null=True)
    guyyaa_beellamaa = models.DateField(blank=True, null=True)
    sababa_beellamaa = models.CharField(max_length=50, blank=True, null=True)
    yaada_deebii = models.TextField(blank=True, null=True)
    
    ibsa_murtii = models.TextField(blank=True, null=True)
    faayila_murtii = models.FileField(upload_to='murtii_pdfs/', validators=[validate_pdf_extension], blank=True, null=True)
    guyyaa_uumame = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Galmee: {self.id} - {self.kutaa}"

class DmsGalmee(models.Model):
    dhaabbata = models.ForeignKey(Dhaabbata, on_delete=models.SET_NULL, null=True, blank=True)
    kutaa = models.CharField(max_length=50, choices=[('YAKKA', 'Yakka'), ('HARIIROO', 'Hariiroo Hawaasaa')])
    lakkoofsa_galmee = models.CharField(max_length=100)
    faayila = models.FileField(upload_to='dms_pdfs/', validators=[validate_pdf_extension])
    guyyaa_galmaawe = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.lakkoofsa_galmee
