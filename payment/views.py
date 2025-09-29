# payment/views.py

from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from .forms import PaymentForm

def payment_view(request):
    if request.method == 'POST':
        # Si le formulaire est soumis, on crée une instance avec les données POST
        form = PaymentForm(request.POST)
        
        # On vérifie si le formulaire est valide (en utilisant les règles de forms.py)
        if form.is_valid():
            # Le formulaire est valide, on récupère les données "nettoyées"
            data = form.cleaned_data
            
            # Préparation de l'email
            student_full_name = f"{data['student_lastname']} {data['student_firstname']} {data['student_middlename']}"
            department = data['department']
            promotion = data['promotion']
            payment_reason = data['payment_reason'] # <-- ON RÉCUPÈRE LA NOUVELLE DONNÉE ICI
            
            # Formatage de la date et de l'heure actuelles
            now = timezone.now().astimezone(timezone.get_current_timezone())
            payment_date = now.strftime('%d/%m/%Y')
            payment_time = now.strftime('%H:%M:%S')

            # Construction du sujet et du corps de l'email
            subject = f"Confirmation de Paiement de Frais Académiques - {student_full_name}"
            message = f"""
            Bonjour,

            Un paiement de frais académiques a été effectué avec succès.

            Voici les détails de la transaction :

            - Nom complet de l'étudiant : {student_full_name}
            - Département : {department}
            - Promotion : {promotion}
            - Motif de paiement : {payment_reason} 
            - Date de versement : {payment_date}
            - Heure de versement : {payment_time}

            Cordialement,
            Système de Paiement ISPT
            """
            
            try:
                # Envoi de l'email
                send_mail(
                    subject,
                    message,
                    settings.EMAIL_HOST_USER, # L'expéditeur (configuré dans settings.py)
                    ['pamachristian.97@gmail.com'], # Le destinataire
                    fail_silently=False,
                )
                # Redirection vers la page de succès si l'email est envoyé
                return redirect('success')

            except Exception as e:
                # En cas d'erreur (ex: mauvais mot de passe email), on ajoute une erreur au formulaire
                # et on affiche à nouveau la page de paiement.
                form.add_error(None, f"Une erreur est survenue lors de l'envoi de l'email de confirmation : {e}")

    else:
        # Si la méthode n'est pas POST, c'est une première visite, on crée un formulaire vide
        form = PaymentForm()
        
    # On passe le formulaire au template pour l'afficher
    return render(request, 'payment/payment.html', {'form': form})


def success_view(request):
    # Vue simple qui affiche la page de succès
    return render(request, 'payment/success.html')

