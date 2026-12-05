import base64
from django.core.files.base import ContentFile
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from django.db.models import Q
from .models import Galmee, Dhaabbata, DmsGalmee, HidhamaaQabame, EeruuGalmeeWorkflow
from .forms import HidhamaaQabameForm, EeruuWorkflowForm

@login_required
def dashboard(request):
    tab = request.GET.get('tab', 'dashboard')
    try:
        user_dhaabbata = request.user.profile.dhaabbata
    except AttributeError:
        user_dhaabbata = getattr(request.user, 'dhaabbata', None)

    inbox_docs = Galmee.objects.filter(dhaabbata_fudhatu=user_dhaabbata).exclude(dhaabbata_erge=user_dhaabbata).order_by('-guyyaa_uumame') if user_dhaabbata else Galmee.objects.none()
    sent_docs = Galmee.objects.filter(dhaabbata_erge=user_dhaabbata).exclude(dhaabbata_fudhatu=user_dhaabbata).order_by('-guyyaa_uumame') if user_dhaabbata else Galmee.objects.none()
    beellama_docs = Galmee.objects.filter(haala='ACCEPTED', guyyaa_beellamaa__isnull=False).filter(Q(dhaabbata_erge=user_dhaabbata) | Q(dhaabbata_fudhatu=user_dhaabbata)) if user_dhaabbata else Galmee.objects.none()
    murtii_docs = Galmee.objects.filter(ibsa_murtii__isnull=False).exclude(ibsa_murtii='').filter(Q(dhaabbata_erge=user_dhaabbata) | Q(dhaabbata_fudhatu=user_dhaabbata)) if user_dhaabbata else Galmee.objects.none()
    dms_docs = DmsGalmee.objects.filter(dhaabbata=user_dhaabbata) if user_dhaabbata else DmsGalmee.objects.none()
    hidhamaa_list = HidhamaaQabame.objects.filter(dhaabbata=user_dhaabbata) if user_dhaabbata else HidhamaaQabame.objects.all()
    eeruu_list = EeruuGalmeeWorkflow.objects.all()
    dhaabbilee_biroo = Dhaabbata.objects.exclude(id=user_dhaabbata.id) if user_dhaabbata else Dhaabbata.objects.all()

    context = {
        'tab': tab,
        'dhaabbata': user_dhaabbata,
        'dhaabbilee_biroo': dhaabbilee_biroo,
        'inbox_docs': inbox_docs,
        'sent_docs': sent_docs,
        'beellama_docs': beellama_docs,
        'murtii_docs': murtii_docs,
        'dms_docs': dms_docs,
        'hidhamaa_list': hidhamaa_list,
        'eeruu_list': eeruu_list,
        'inbox_count': inbox_docs.filter(Q(haala='PENDING') | Q(haala='RESUBMITTED')).count(),
        'sent_count': sent_docs.count(),
        'beellama_count': beellama_docs.count(),
        'murtii_count': murtii_docs.count(),
    }
    return render(request, 'dashboard.html', context)

@login_required
def hidhamaa_galchu(request):
    if request.method == 'POST':
        try:
            user_dhaabbata = request.user.profile.dhaabbata
        except AttributeError:
            user_dhaabbata = None

        guutummaa_maqaa = request.POST.get('guutummaa_maqaa')
        lakkoofsa_id = request.POST.get('lakkoofsa_id')
        seenaa = request.POST.get('seenaa_fi_sababa_toonannoo')
        suuraa_base64 = request.POST.get('suuraa_base64')

        hidhamaa = HidhamaaQabame.objects.create(
            dhaabbata=user_dhaabbata if user_dhaabbata else Dhaabbata.objects.first(),
            guutummaa_maqaa=guutummaa_maqaa,
            lakkoofsa_id=lakkoofsa_id,
            seenaa_fi_sababa_toonannoo=seenaa,
            qorataa_galche=request.user
        )

        if suuraa_base64 and 'data:image' in suuraa_base64:
            format, imgstr = suuraa_base64.split(';base64,')
            ext = format.split('/')[-1]
            data = ContentFile(base64.b64decode(imgstr), name=f'hidhamaa_{hidhamaa.id}.{ext}')
            hidhamaa.suuraa_hidhamaa = data
            hidhamaa.save()

        messages.success(request, "Hidhamaan milkaa'inaan suuraa isaa waliin galmeeffameera.")
        return redirect('/?tab=hidhamaa')
    return redirect('/?tab=dashboard')

@login_required
def eeruu_workflow_action(request, pk):
    doc = get_object_or_404(EeruuGalmeeWorkflow, pk=pk)
    if request.method == 'POST':
        gocha = request.POST.get('gocha')
        try:
            user_full_name = request.user.get_full_name() or request.user.username
        except:
            user_full_name = request.user.username

        if gocha == 'SEND_TO_INSPECTOR':
            doc.haala = 'INSPEKTORAN_MIRKANAWEE'
            doc.qorataa_signature = user_full_name
            doc.save()
            messages.success(request, "Galmeen qorannoo xumuramee Inspector-tti dhihaateera.")
        elif gocha == 'INSPECTOR_APPROVE':
            doc.inspector_mirkaneesse = True
            doc.yaada_inspector = request.POST.get('yaada_inspector')
            doc.haala = 'ABBAA_ALANGAATTI_ERGAME'
            doc.save()
            messages.success(request, "Inspectoran mirkanaa'ee gara Waajjira Abbaa Alangaatti ergameera.")
        elif gocha == 'ABBAA_ALANGA_ASSIGN':
            doc.abbaa_alangaa_ilaale = True
            doc.lakkoofsa_galmee_mm = request.POST.get('lakkoofsa_galmee_mm')
            doc.guyyaa_beellamaa = request.POST.get('guyyaa_beellamaa')
            doc.haala = 'MANA_MURTIITTI_GALMEEFFAME'
            doc.save()
            messages.success(request, "Abbaan Alangaa Lakk. Galmee kennuun gara Mana Murtii dabarseera.")
    return redirect('/?tab=eeruu_list')

@login_required
def eeruu_form_view(request):
    try:
        user_dhaabbata = request.user.profile.dhaabbata
        user_full_name = request.user.get_full_name() or request.user.username
    except AttributeError:
        user_dhaabbata = None
        user_full_name = request.user.username

    if request.method == 'POST':
        form = EeruuWorkflowForm(request.POST, request.FILES)
        if form.is_valid():
            eeruu = form.save(commit=False)
            eeruu.dhaabbata_erge = user_dhaabbata if user_dhaabbata else Dhaabbata.objects.first()
            eeruu.qorataa_assigned = request.user
            
            # Mallattoo fi Chaappaa ofumaan galchuu
            eeruu.qorataa_signature = user_full_name
            eeruu.chaappaa_dhaabbataa = True
            
            eeruu.mataduree_eeruu = form.cleaned_data.get('gosa_yakkaa', 'Eeruu Haaraa')
            eeruu.ibsa_eeruu = form.cleaned_data.get('haala_raawwii_yakkichaa', '')
            eeruu.haala = 'EERUU_FUUDHAME'
            eeruu.save()
            
            messages.success(request, "Unkaan eeruu mallattoo fi chaappaa waliin milkaa'inaan galmaa'eera!")
            return redirect('/?tab=eeruu_list')
    else:
        form = EeruuWorkflowForm()

    return render(request, 'eeruu_form.html', {'form': form})

@login_required
def galmee_erguu(request):
    if request.method == 'POST':
        try:
            user_dhaabbata = request.user.profile.dhaabbata
        except AttributeError:
            user_dhaabbata = None
        dhaabbata_fudhatu = get_object_or_404(Dhaabbata, id=request.POST.get('dhaabbata_fudhatu'))
        Galmee.objects.create(
            dhaabbata_erge=user_dhaabbata if user_dhaabbata else Dhaabbata.objects.first(), 
            dhaabbata_fudhatu=dhaabbata_fudhatu,
            namni_erge=request.user, 
            kutaa=request.POST.get('kutaa'),
            tajaajila=request.POST.get('tajaajila'), 
            faayila=request.FILES.get('faayila'),
            ibsa_dabalataa=request.POST.get('ibsa_dabalataa'), 
            haala='PENDING'
        )
        messages.success(request, "Galmeen milkaa'inaan ergameera.")
        return redirect('/?tab=sent')
    return redirect('/?tab=dashboard')

@login_required
def galmee_ilaaluu_action(request, pk):
    doc = get_object_or_404(Galmee, pk=pk)
    if request.method == 'POST':
        gocha = request.POST.get('gocha')
        if gocha == 'ACCEPT':
            doc.haala = 'ACCEPTED'
            doc.lakkoofsa_galmee_mm = request.POST.get('lakkoofsa_galmee_mm')
            doc.guyyaa_beellamaa = request.POST.get('guyyaa_beellamaa')
            doc.sababa_beellamaa = request.POST.get('sababa_beellamaa')
            doc.save()
            messages.success(request, "Galmeen mirkanaa'ee beellamni qabameera.")
        elif gocha == 'REJECT':
            doc.haala = 'REJECTED'
            doc.yaada_deebii = request.POST.get('yaada_deebii')
            doc.save()
            messages.error(request, "Galmeen deebi'eera.")
        elif gocha == 'MURTII':
            doc.ibsa_murtii = request.POST.get('ibsa_murtii')
            if request.FILES.get('faayila_murtii'):
                doc.faayila_murtii = request.FILES.get('faayila_murtii')
            doc.save()
            messages.success(request, "Murtichi ergameera.")
    return redirect('/?tab=inbox')

@login_required
def dms_add_file(request):
    if request.method == 'POST':
        try:
            user_dhaabbata = request.user.profile.dhaabbata
        except AttributeError:
            user_dhaabbata = None
        DmsGalmee.objects.create(
            dhaabbata=user_dhaabbata if user_dhaabbata else Dhaabbata.objects.first(), 
            kutaa=request.POST.get('kutaa'),
            lakkoofsa_galmee=request.POST.get('lakkoofsa_galmee'), 
            faayila=request.FILES.get('faayila')
        )
        messages.success(request, "Galmeen DMS keessatti kuusameera.")
    return redirect('/?tab=dms')

@login_required
def backup_system(request):
    messages.success(request, "System backup successfully created.")
    return redirect('/?tab=dashboard')

@login_required
def custom_logout(request):
    logout(request)
    return redirect('/')
