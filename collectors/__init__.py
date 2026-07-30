from collectors.base import BaseCollector
from collectors.wikipedia import WikipediaCollector
from collectors.wikisource import WikisourceCollector
from collectors.wiktionary import WiktionaryCollector
from collectors.rss import RSSCollector
from collectors.html import (
    HTMLCollector, DinalmarCollector, DinathanthiCollector,
    DinmaniCollector, OneIndiaTamilCollector, PuthiyaThalaimuraiCollector,
)
from collectors.pdf import PDFCollector
from collectors.government import (
    PIBCollector, DataGovCollector, TNGovCollector, ElectionCommissionCollector,
)
from collectors.education import (
    TamilVirtualAcademyCollector, TNTextbookCollector, NCERTTamilCollector,
)
from collectors.health_science import (
    WHOTamilCollector, MoHFWCollector, UNICEFTamilCollector,
    ISROCollector, VigyanPrasarCollector, DSTCollector,
)
from collectors.datasets import DatasetCollector
