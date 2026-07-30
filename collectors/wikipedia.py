"""
TamilFact Wikipedia Collectors

- WikipediaCollector:
    Uses MediaWiki API

- WikipediaDumpCollector:
    Uses tawiki XML dump

Dump:
https://dumps.wikimedia.org/tawiki/latest/tawiki-latest-pages-articles.xml.bz2
"""

import re
import time
import bz2
import xml.etree.ElementTree as ET
import requests

from collectors.base import BaseCollector
from collectors.utils import clean_text, generate_id


WIKI_API = "https://ta.wikipedia.org/w/api.php"
WIKI_BASE_URL = "https://ta.wikipedia.org/wiki/"


# ==========================================================
# API COLLECTOR
# ==========================================================

class WikipediaCollector(BaseCollector):

    def __init__(
        self,
        output_dir="raw",
        delay=2.0,
        batch_size=20
    ):
        super().__init__("wikipedia", output_dir)

        self.delay = delay
        self.batch_size = batch_size

        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent":
            "TamilFactBot/1.0 research"
        })


    def collect(self, limit=None):

        titles = self._stream_all_titles(limit)

        self.logger.info(
            f"Fetched titles: {len(titles)}"
        )

        for i in range(0, len(titles), self.batch_size):

            batch = titles[i:i+self.batch_size]

            self._fetch_batch(batch)

            time.sleep(self.delay)

        self.log_stats()



    def _stream_all_titles(self, limit=None):

        titles=[]

        params={
            "action":"query",
            "list":"allpages",
            "apnamespace":0,
            "aplimit":500,
            "format":"json"
        }


        while True:

            try:

                r=self.session.get(
                    WIKI_API,
                    params=params,
                    timeout=30
                )

                data=r.json()


            except Exception as e:

                self.logger.error(e)
                break



            for p in data["query"]["allpages"]:

                titles.append(
                    p["title"]
                )

                if limit and len(titles)>=limit:
                    return titles



            if "continue" not in data:
                break


            params["apcontinue"] = (
                data["continue"]["apcontinue"]
            )


        return titles



    def _fetch_batch(self,titles):

        params={
            "action":"query",
            "titles":"|".join(titles),
            "prop":"extracts|info",
            "explaintext":True,
            "inprop":"url",
            "format":"json"
        }


        try:

            r=self.session.get(
                WIKI_API,
                params=params,
                timeout=30
            )

            data=r.json()


        except Exception as e:

            self.logger.error(e)
            return



        for page in data["query"]["pages"].values():

            doc=self._page_to_doc(page)

            if doc:

                self.save_document(doc)



    def _page_to_doc(self,page):

        text=page.get(
            "extract",
            ""
        )

        if len(text)<100:
            return None


        title=page["title"]


        return {

            "id":
            f"wiki_{page.get('pageid',generate_id(title))}",

            "source":
            "wikipedia",

            "category":
            "encyclopedia",

            "url":
            page.get(
                "fullurl",
                WIKI_BASE_URL+title
            ),

            "title":
            title,

            "language":
            "ta",

            "text":
            clean_text(text),

            "metadata":
            {
                "api":True
            }
        }



# ==========================================================
# XML DUMP COLLECTOR
# ==========================================================


class WikipediaDumpCollector(BaseCollector):


    def __init__(
        self,
        dump_path=
        "tawiki-latest-pages-articles.xml.bz2",

        output_dir="raw"
    ):

        super().__init__(
            "wikipedia",
            output_dir
        )

        self.dump_path=dump_path



    def _detect_namespace(self):

        with bz2.open(
            self.dump_path,
            "rb"
        ) as f:


            for event,elem in ET.iterparse(
                f,
                events=("start",)
            ):

                if elem.tag.endswith(
                    "mediawiki"
                ):

                    if "}" in elem.tag:

                        return (
                            elem.tag.split("}")[0]
                            + "}"
                        )

                    return ""

        return ""



    def collect(self,limit=None):


        self.logger.info(
            f"Parsing dump: {self.dump_path}"
        )


        ns=self._detect_namespace()


        self.logger.info(
            f"Detected namespace: {ns}"
        )


        count=0
        pages=0



        with bz2.open(
            self.dump_path,
            "rb"
        ) as f:


            for event,elem in ET.iterparse(
                f,
                events=("end",)
            ):


                if elem.tag != f"{ns}page":
                    continue


                pages+=1


                title=elem.findtext(
                    f"{ns}title",
                    ""
                )


                ns_val=elem.findtext(
                    f"{ns}ns",
                    "0"
                )


                if ns_val!="0":

                    elem.clear()
                    continue



                text_elem=elem.find(
                    f".//{ns}text"
                )


                text=""


                if text_elem is not None:
                    text=text_elem.text or ""



                if len(text)<100:

                    elem.clear()
                    continue



                text=self.clean_markup(text)



                if len(text)<100:

                    elem.clear()
                    continue



                try:


                    self.save_document({
    "id":
    f"wiki_dump_{generate_id(title)}",

    "source":
    "wikipedia",

    "category":
    "encyclopedia",

    "url":
    f"https://ta.wikipedia.org/wiki/{title.replace(' ','_')}",

    "title":
    title,

    "date":
    "",

    "language":
    "ta",

    "text":
    clean_text(text),

    "metadata":
    {
        "from_dump": True,
        "dump": "tawiki-latest-pages-articles"
    }

})


                    count+=1



                    if count%1000==0:

                        self.logger.info(
                            f"Saved {count} articles | scanned {pages}"
                        )


                except Exception as e:

                    self.logger.error(
                        f"Save failed {title}: {e}"
                    )



                elem.clear()



                if limit and count>=limit:
                    break



        self.logger.info(
            f"Finished. scanned={pages} collected={count}"
        )


        self.log_stats()



    def clean_markup(self,text):

        patterns=[

            (r"\[\[([^|\]]*\|)?([^\]]+)\]\]",
             r"\2"),

            (r"\{\{.*?\}\}",
             ""),


            (r"'{2,}",
             ""),


            (r"<[^>]+>",
             ""),


            (r"https?://\S+",
             "")

        ]


        for p,r in patterns:

            text=re.sub(
                p,
                r,
                text,
                flags=re.S
            )


        return text.strip()