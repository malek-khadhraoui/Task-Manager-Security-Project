from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator
from django.utils import timezone
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods
from django.core.cache import cache
import logging

from .forms import RegisterForm, LoginForm, ProfileForm
from .models import CustomUser
from logss.utils import log_security_event

logger = logging.getLogger('security')

# Helper: Check if user is admin
def is_admin(user):
    return user.is_authenticated and user.role == 'admin' and user.statut == 'actif'

# Rate limiting helper
def check_login_attempts(request, email):
    cache_key = f'login_attempts_{email}'
    attempts = cache.get(cache_key, 0)
    if attempts >= 5:
        return False
    return True

def increment_login_attempts(request, email):
    cache_key = f'login_attempts_{email}'
    attempts = cache.get(cache_key, 0)
    cache.set(cache_key, attempts + 1, 300)  # 5 minutes

def reset_login_attempts(request, email):
    cache_key = f'login_attempts_{email}'
    cache.delete(cache_key)

@csrf_protect
def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            log_security_event(
                user.email, 
                'INSCRIPTION_REUSSIE', 
                request.META.get('REMOTE_ADDR'),
                f"Nouvel utilisateur inscrit"
            )
            messages.success(request, 'Inscription réussie! Vous pouvez maintenant vous connecter.')
            return redirect('login')
        else:
            messages.error(request, 'Erreur dans le formulaire. Vérifiez vos informations.')
    else:
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})

@csrf_protect
@never_cache
def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            if not check_login_attempts(request, email):
                messages.error(request, 'Trop de tentatives. Veuillez réessayer plus tard.')
                return render(request, 'accounts/login.html', {'form': form})
            
            user = authenticate(request, username=email, password=password)
            
            if user is not None and user.statut == 'actif':
                reset_login_attempts(request, email)
                login(request, user)
                request.session.cycle_key()  # Renew session ID for security
                log_security_event(
                    user.email, 
                    'CONNEXION_REUSSIE', 
                    request.META.get('REMOTE_ADDR'),
                    f"Connexion réussie depuis IP {request.META.get('REMOTE_ADDR')}"
                )
                messages.success(request, f'Bienvenue {user.email}!')
                return redirect('dashboard')
            else:
                increment_login_attempts(request, email)
                log_security_event(
                    email, 
                    'ECHEC_CONNEXION', 
                    request.META.get('REMOTE_ADDR'),
                    f"Tentative de connexion échouée pour {email}"
                )
                messages.error(request, 'Email ou mot de passe incorrect.')
    else:
        form = LoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def user_logout(request):
    log_security_event(
        request.user.email,
        'DECONNEXION',
        request.META.get('REMOTE_ADDR'),
        f"Utilisateur déconnecté"
    )
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('login')

from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import CustomUser
from logss.utils import log_security_event  # or logs.utils depending on your app

@login_required
def profile(request):
    if request.method == 'POST':
        # Get the current user
        user = request.user
        
        # Get form data from POST
        new_username = request.POST.get('username')
        new_prenom = request.POST.get('prenom')
        new_nom = request.POST.get('nom')
        new_email = request.POST.get('email')
        
        # Check if email already exists for another user
        if CustomUser.objects.filter(email=new_email).exclude(id=user.id).exists():
            messages.error(request, 'Cet email est déjà utilisé par un autre compte.')
            return redirect('profile')
        
        # Update user fields
        user.username = new_username
        user.prenom = new_prenom
        user.nom = new_nom
        user.email = new_email
        
        # Save to database
        user.save()
        
        # Log the action
        log_security_event(
            user.email,
            'MODIFICATION_PROFIL',
            request.META.get('REMOTE_ADDR'),
            f"Profil modifié: username={new_username}, prenom={new_prenom}, nom={new_nom}"
        )
        
        messages.success(request, 'Votre profil a été mis à jour avec succès!')
        return redirect('profile')
    
    return render(request, 'accounts/profile.html', {'form': None})
@login_required
@user_passes_test(is_admin)
def admin_users(request):
    users_list = CustomUser.objects.all().order_by('-date_creation')
    paginator = Paginator(users_list, 10)
    page_number = request.GET.get('page')
    users = paginator.get_page(page_number)
    return render(request, 'accounts/admin_users.html', {'users': users})

@login_required
@user_passes_test(is_admin)
@require_http_methods(["POST"])
def admin_toggle_user(request, user_id):
    user_to_toggle = get_object_or_404(CustomUser, id=user_id)
    
    if user_to_toggle.id == request.user.id:
        messages.error(request, "Vous ne pouvez pas désactiver votre propre compte.")
        return redirect('admin_users')
    
    if user_to_toggle.statut == 'actif':
        user_to_toggle.statut = 'desactive'
        action = 'DESACTIVATION_COMPTE'
        msg = f"Compte {user_to_toggle.email} désactivé"
    else:
        user_to_toggle.statut = 'actif'
        action = 'ACTIVATION_COMPTE'
        msg = f"Compte {user_to_toggle.email} activé"
    
    user_to_toggle.save()
    log_security_event(
        request.user.email,
        action,
        request.META.get('REMOTE_ADDR'),
        msg
    )
    messages.success(request, msg)
    return redirect('admin_users')

@login_required
@user_passes_test(is_admin)
@require_http_methods(["POST"])
def admin_delete_user(request, user_id):
    user_to_delete = get_object_or_404(CustomUser, id=user_id)
    
    if user_to_delete.id == request.user.id:
        messages.error(request, "Vous ne pouvez pas supprimer votre propre compte.")
        return redirect('admin_users')
    
    email = user_to_delete.email
    log_security_event(
        request.user.email,
        'SUPPRESSION_COMPTE',
        request.META.get('REMOTE_ADDR'),
        f"Compte utilisateur {email} supprimé par admin"
    )
    user_to_delete.delete()
    messages.success(request, f"Compte {email} supprimé avec succès.")
    return redirect('admin_users')