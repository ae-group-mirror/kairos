import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kairos.settings')
django.setup()


def clean_database():
    with connection.cursor() as cursor:
        print("Starte umfassende Datenbank-Bereinigung für CMS 5...")

        # 1. Kappe alle internen Verweise zwischen Draft und Public
        cursor.execute("UPDATE cms_title SET publisher_public_id = NULL")
        for col in ['publisher_public_id', 'public_id']:
            try:
                cursor.execute(f"UPDATE cms_page SET {col} = NULL")
            except Exception:
                continue
        print("- Interne Verweise (Draft <-> Public) gelöscht.")

        # 2. Bereinige die Verknüpfungstabelle für Platzhalter
        # Wir löschen alle Einträge, die zu einer 'Public'-Seite gehören
        cursor.execute("""
            DELETE FROM cms_page_placeholders 
            WHERE page_id IN (SELECT id FROM cms_page WHERE publisher_is_draft = 0)
        """)
        print(f"- {cursor.rowcount} verwaiste Platzhalter-Verknüpfungen (cms_page_placeholders) entfernt.")

        # 3. Lösche die öffentlichen Titel
        cursor.execute("DELETE FROM cms_title WHERE publisher_is_draft = 0")
        print(f"- {cursor.rowcount} öffentliche Titel entfernt.")

        # 4. Lösche die öffentlichen Seiten
        cursor.execute("DELETE FROM cms_page WHERE publisher_is_draft = 0")
        print(f"- {cursor.rowcount} öffentliche Seiten entfernt.")

    print("\nBereinigung abgeschlossen. Die Datenbank ist jetzt konsistent.")


if __name__ == "__main__":
    clean_database()
