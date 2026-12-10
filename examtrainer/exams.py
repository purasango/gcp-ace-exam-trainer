"""Sınav tanımları.

Bölüm (domain) adları ve ağırlıkları Google'ın resmi sınav rehberine göredir; Google bunları zaman zaman
günceller. Sınava girmeden önce https://cloud.google.com/learn/certification/cloud-digital-leader
adresindeki güncel rehberi kontrol edin.
"""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Exam:
    code: str
    name: str
    level: str
    minutes: int
    question_count: int
    domains: dict = field(default_factory=dict)  # {1: ("Ad", ağırlık_yüzde)}
    bank_file: str | None = None
    topics: tuple = ()

    def domain_name(self, idx: int) -> str:
        d = self.domains.get(idx)
        return d[0] if d else f"Alan {idx}"


# Resmi rehber (12 Ağustos 2026):
# https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf
CDL_TOPICS = (
    "Dijital dönüşüm ve bulutun değeri",
    "Bulut modelleri ve Google'ın ağı",
    "Verinin değeri ve yönetişimi",
    "Veritabanları ve depolama",
    "Analitik ve veri hatları",
    "Yapay zekâ ve ML temelleri",
    "Google Cloud yapay zekâ ürünleri",
    "Bulut geçişi ve hesaplama",
    "Uygulama modernizasyonu ve API'ler",
    "Güvenlik temelleri",
    "Google Cloud güvenlik ürünleri ve güven",
    "Maliyet yönetimi ve kaynak hiyerarşisi",
    "Operasyon, güvenilirlik ve SRE",
)

EXAMS: dict[str, Exam] = {
    "CDL": Exam(
        "CDL", "Cloud Digital Leader", "Foundational", 90, 55,
        {
            1: ("Google Cloud ile dijital dönüşüm", 18),
            2: ("Google Cloud ile veri dönüşümü", 18),
            3: ("Google Cloud yapay zekâsıyla inovasyon", 18),
            4: ("Altyapı ve uygulamaları modernleştirme", 18),
            5: ("Google Cloud ile güven ve güvenlik", 18),
            6: ("Google Cloud operasyonlarıyla ölçeklenme", 10),
        },
        "cdl.json",
        CDL_TOPICS,
    ),
}
