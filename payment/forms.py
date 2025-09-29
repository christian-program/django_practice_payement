# payment/forms.py

from django import forms
from django.core.exceptions import ValidationError
import decimal

class PaymentForm(forms.Form):
    # --- Champs concernant le bénéficiaire (ISPT) ---
    beneficiary_name = forms.CharField(
        label="Nom du bénéficiaire",
        initial="ISPT",
        widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'bg-gray-200'})
    )
    account_title = forms.CharField(
        label="Intitulé du compte",
        initial="ISPT",
        widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'bg-gray-200'})
    )
    
    # --- Choix du compte bancaire ---
    ACCOUNT_CHOICES = [
        ('00017-1232-0311050-01-04', 'Compte en Dollars (USD) - 00017-1232-0311050-01-04'),
        ('00017-1232-0311050-02-05', 'Compte en Francs Congolais (CDF) - 00017-1232-0311050-02-05'),
    ]
    account_number = forms.ChoiceField(
        label="Numéro de compte de versement",
        choices=ACCOUNT_CHOICES,
        widget=forms.RadioSelect
    )

    # --- Montant et devise ---
    amount = forms.DecimalField(
        label="Montant en chiffres",
        min_value=0,
        decimal_places=2
    )

    # --- Informations de l'étudiant ---
    student_lastname = forms.CharField(label="Nom de l'étudiant")
    student_firstname = forms.CharField(label="Postnom de l'étudiant")
    student_middlename = forms.CharField(label="Prénom de l'étudiant")
    
    DEPARTEMENT_CHOICES = [
        ('Informatique', 'Informatique'),
        ('Électronique', 'Électronique'),
        ('Mécanique', 'Mécanique'),
        ('Électricité', 'Électricité'),
    ]
    department = forms.ChoiceField(label="Département", choices=DEPARTEMENT_CHOICES)

    PROMOTION_CHOICES = [
        ('BAC1', 'BAC1'),
        ('BAC2', 'BAC2'),
        ('BAC3', 'BAC3'),
        ('BAC4', 'BAC4'),
        ('L1', 'L1'),
        ('L2', 'L2'),
    ]
    promotion = forms.ChoiceField(label="Promotion", choices=PROMOTION_CHOICES)

    # --- NOUVEAU CHAMP AJOUTÉ ICI ---
    PAYMENT_REASON_CHOICES = [
        ('Première Tranche', 'Première Tranche'),
        ('Deuxième Tranche', 'Deuxième Tranche'),
        ('Solde Final', 'Solde Final'),
        ('Frais de Session', 'Frais de Session'),
        ('Autre', 'Autre'),
    ]
    payment_reason = forms.ChoiceField(label="Motif de paiement", choices=PAYMENT_REASON_CHOICES)


    # --- Méthode de validation globale pour le formulaire ---
    def clean(self):
        cleaned_data = super().clean()
        account_number = cleaned_data.get("account_number")
        amount = cleaned_data.get("amount")

        if amount is None:
            return cleaned_data

        # Validation pour le compte en Dollars (USD)
        if account_number == '00017-1232-0311050-01-04':
            if amount < decimal.Decimal('10.00'):
                self.add_error('amount', "Pour un versement en dollars, le montant minimum est de 10$.")
        
        # Validation pour le compte en Francs Congolais (CDF)
        elif account_number == '00017-1232-0311050-02-05':
            if amount < decimal.Decimal('20000.00'):
                self.add_error('amount', "Pour un versement en francs congolais, le montant minimum est de 20.000 FC.")
        
        return cleaned_data
