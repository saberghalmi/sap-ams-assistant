"""Base de connaissances de démonstration (cas de support SD/MM/WM/LE/FI-CO).

Contenu rédigé à titre pédagogique : à valider avec un consultant SAP avant tout usage réel.
"""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Article:
    id: str
    module: str
    title: str
    symptoms: str          # texte utilisé pour la recherche
    tcodes: tuple = ()
    steps: tuple = ()
    level: str = "N1"      # niveau de support conseillé


ARTICLES = [
    Article("KB-SD-001", "SD", "Pas de prix déterminé dans la commande client",
            "prix manquant condition de prix introuvable pricing commande client "
            "prix à zéro enregistrement de condition absent",
            ("VA02", "VK13", "VK11"),
            ("Ouvrir la commande (VA02) et afficher l'analyse de détermination du prix.",
             "Vérifier l'existence d'un enregistrement de condition valide (VK13).",
             "Créer ou prolonger l'enregistrement de condition (VK11) si nécessaire.",
             "Mettre à jour les prix dans la commande."), "N1"),
    Article("KB-SD-002", "SD", "Commande client bloquée (blocage crédit ou livraison)",
            "commande bloquée blocage crédit livraison bloquée block credit limit "
            "document bloqué impossible de livrer",
            ("VKM1", "VA02", "VKM3"),
            ("Identifier le motif du blocage dans l'en-tête de la commande (VA02).",
             "Pour un blocage crédit, passer par la libération des documents bloqués (VKM1).",
             "Contrôler la limite de crédit du client auprès de la finance (FI-CO).",
             "Relancer la livraison après libération."), "N2"),
    Article("KB-SD-003", "SD", "Impossible de créer la livraison sortante",
            "livraison sortante impossible créer livraison VL01N pas de stock "
            "date de livraison document non livrable",
            ("VL01N", "VA03", "MMBE"),
            ("Vérifier le statut de la commande (VA03) : blocage, date de livraison, quantité confirmée.",
             "Contrôler le stock disponible (MMBE).",
             "Relancer la création de la livraison (VL01N)."), "N1"),
    Article("KB-SD-004", "SD", "Facture client non créée ou en erreur de facturation",
            "facture non créée facturation erreur billing VF01 liste de facturation "
            "documents non facturés compte comptable non déterminé",
            ("VF01", "VF04", "VF02"),
            ("Vérifier que la livraison est comptabilisée (sortie de marchandises).",
             "Consulter le journal des erreurs de facturation (VF04).",
             "Si le compte est non déterminé, escalader vers la finance (FI-CO)."), "N2"),
    Article("KB-SD-005", "SD", "Sortie (document imprimé) non déterminée",
            "sortie impression document confirmation commande output non déterminé "
            "pas de bon de livraison imprimé détermination des sorties",
            ("NACE", "VA02"),
            ("Contrôler le schéma de sortie du type de document (NACE).",
             "Vérifier les données de base du partenaire (canal, langue).",
             "Retraiter la sortie depuis le document."), "N2"),
    Article("KB-MM-001", "MM", "Impossible de créer ou de modifier la commande d'achat",
            "commande d'achat créer ME21N bon de commande fournisseur erreur "
            "article non étendu au site données de base manquantes",
            ("ME21N", "MM03", "MM02"),
            ("Vérifier que l'article est étendu au site et à l'organisation d'achat (MM03).",
             "Contrôler la présence d'un fournisseur et d'un info-record.",
             "Corriger les données de base (MM02) avec l'équipe données."), "N1"),
    Article("KB-MM-002", "MM", "Entrée de marchandises impossible ou en erreur",
            "entrée de marchandises MIGO erreur réception commande d'achat "
            "quantité dépassée période comptable fermée",
            ("MIGO", "ME23N", "OB52"),
            ("Contrôler le statut et les quantités de la commande (ME23N).",
             "Vérifier que la période comptable est ouverte avec la finance.",
             "Relancer la réception (MIGO)."), "N1"),
    Article("KB-MM-003", "MM", "Écart entre réception et facture fournisseur (GR/IR)",
            "écart GR/IR vérification de facture MIRO facture fournisseur bloquée "
            "différence de prix tolérance blocage facture",
            ("MIRO", "MR11", "MRBR"),
            ("Comparer la quantité et le prix de la réception et de la facture (MIRO).",
             "Libérer la facture bloquée si l'écart est accepté (MRBR).",
             "Pour un solde GR/IR persistant, transmettre à la finance (MR11)."), "N2"),
    Article("KB-MM-004", "MM", "Stock affiché incorrect ou négatif",
            "stock incorrect stock négatif écart d'inventaire MMBE MD04 quantité "
            "disponible mauvais stock mouvement de stock",
            ("MMBE", "MD04", "MB51"),
            ("Consulter le stock par site et magasin (MMBE).",
             "Analyser l'historique des mouvements (MB51).",
             "Si l'écart persiste, ouvrir une demande d'inventaire avec l'entrepôt."), "N2"),
    Article("KB-WM-001", "WM", "Transfert d'entrepôt non confirmé",
            "ordre de transfert non confirmé entrepôt WM emplacement de stockage "
            "tâche entrepôt picking bloqué",
            ("LT24", "LT12"),
            ("Retrouver l'ordre de transfert (LT24).",
             "Confirmer l'ordre de transfert (LT12) après vérification du physique.",
             "Escalader en N2 si l'ordre reste en erreur."), "N2"),
    Article("KB-LE-001", "LE", "Transport ou expédition en erreur",
            "transport expédition livraison picking sortie de marchandises "
            "LE transport planification point d'expédition",
            ("VL02N", "VT01N"),
            ("Contrôler le point d'expédition et la route dans la livraison (VL02N).",
             "Vérifier la planification du transport (VT01N).",
             "Comptabiliser la sortie de marchandises une fois le picking terminé."), "N2"),
    Article("KB-FI-001", "FI-CO", "Compte comptable non déterminé à la comptabilisation",
            "compte non déterminé détermination des comptes FI CO imputation "
            "centre de coûts comptabilisation erreur",
            ("OBYC", "FB03", "KS03"),
            ("Relever le message et la clé de transaction concernée.",
             "Contrôler la détermination des comptes (OBYC) avec la finance.",
             "Vérifier le centre de coûts et son statut (KS03)."), "N2"),
]
