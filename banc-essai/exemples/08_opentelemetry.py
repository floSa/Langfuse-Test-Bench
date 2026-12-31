"""Envoi par OpenTelemetry seul, sans la bibliothèque Langfuse : la voie pour tout autre outil ou langage."""
import json
import os

from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from outils import calculer_livraison, lire_commande

exportateur = OTLPSpanExporter(
    endpoint=os.environ["LANGFUSE_BASE_URL"] + "/api/public/otel/v1/traces",
    headers={"Authorization": "Bearer " + os.environ["LANGFUSE_SECRET_KEY"],
             "langfuse-project-id": os.environ["LANGFUSE_PUBLIC_KEY"],
             "x-langfuse-ingestion-version": "4"})
fournisseur = TracerProvider()
fournisseur.add_span_processor(BatchSpanProcessor(exportateur))
traceur = fournisseur.get_tracer("outil-sans-langfuse")

with traceur.start_as_current_span("devis-opentelemetry") as racine:
    racine.set_attribute("langfuse.observation.input", json.dumps({"numero": "C-101", "ville": "Nantes"}))
    with traceur.start_as_current_span("lire_commande") as etape:
        etape.set_attribute("langfuse.observation.type", "tool")
        commande = lire_commande("C-101")
        etape.set_attribute("langfuse.observation.output", json.dumps(commande, ensure_ascii=False))
    prix = calculer_livraison("Nantes", commande["poids_kg"])
    racine.set_attribute("langfuse.observation.output", json.dumps({"livraison": prix}))

fournisseur.shutdown()        # envoie ce qui reste
print("livraison :", prix)
