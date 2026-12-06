"""مولّد تلقائياً — مكتبة pynmea2 لـ APL.

مكتبة pynmea2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pynmea2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYNMEA2_FUNCS = {
    "بينمي_2_أنواع_بروبريتاري_اش_ASH": "pynmea2.types.proprietary.ash.ASH",
    "بينمي_2_أنواع_بروبريتاري_اش_اشرات": "pynmea2.types.proprietary.ash.ASHRATT",
    "بينمي_2_أنواع_بروبريتاري_اش_اشرات_طابق": "pynmea2.types.proprietary.ash.ASHRATT.match",
    "بينمي_2_أنواع_بروبريتاري_اش_اشربوس": "pynmea2.types.proprietary.ash.ASHRPOS",
    "بينمي_2_أنواع_بروبريتاري_اش_اشرفيل": "pynmea2.types.proprietary.ash.ASHRVEL",
    "بينمي_2_أنواع_بروبريتاري_اش_اشرلتن": "pynmea2.types.proprietary.ash.ASHRLTN",
    "بينمي_2_أنواع_بروبريتاري_اش_اشرهبر": "pynmea2.types.proprietary.ash.ASHRHPR",
    "بينمي_2_أنواع_بروبريتاري_تنل_TNL": "pynmea2.types.proprietary.tnl.TNL",
    "بينمي_2_أنواع_بروبريتاري_تنل_تنلافر": "pynmea2.types.proprietary.tnl.TNLAVR",
    "بينمي_2_أنواع_بروبريتاري_تنل_تنلبجت": "pynmea2.types.proprietary.tnl.TNLPJT",
    "بينمي_2_أنواع_بروبريتاري_تنل_تنلبق": "pynmea2.types.proprietary.tnl.TNLBPQ",
    "بينمي_2_أنواع_بروبريتاري_تنل_تنلجك": "pynmea2.types.proprietary.tnl.TNLGGK",
    "بينمي_2_أنواع_بروبريتاري_تنل_تنلفهد": "pynmea2.types.proprietary.tnl.TNLVHD",
    "بينمي_2_أنواع_بروبريتاري_جرم_GRM": "pynmea2.types.proprietary.grm.GRM",
    "بينمي_2_أنواع_بروبريتاري_جرم_GRME": "pynmea2.types.proprietary.grm.GRME",
    "بينمي_2_أنواع_بروبريتاري_جرم_GRMM": "pynmea2.types.proprietary.grm.GRMM",
    "بينمي_2_أنواع_بروبريتاري_جرم_GRMW": "pynmea2.types.proprietary.grm.GRMW",
    "بينمي_2_أنواع_بروبريتاري_جرم_GRMZ": "pynmea2.types.proprietary.grm.GRMZ",
    "بينمي_2_أنواع_بروبريتاري_ردي_RDI": "pynmea2.types.proprietary.rdi.RDI",
    "بينمي_2_أنواع_بروبريتاري_ردي_RDID": "pynmea2.types.proprietary.rdi.RDID",
    "بينمي_2_أنواع_بروبريتاري_سرف_SRF": "pynmea2.types.proprietary.srf.SRF",
    "بينمي_2_أنواع_بروبريتاري_سرف_سرف10": "pynmea2.types.proprietary.srf.SRF100",
    "بينمي_2_أنواع_بروبريتاري_سرف_سرف103": "pynmea2.types.proprietary.srf.SRF103",
    "بينمي_2_أنواع_بروبريتاري_سكسن_SXN": "pynmea2.types.proprietary.sxn.SXN",
    "بينمي_2_أنواع_بروبريتاري_سكسن_SXN20": "pynmea2.types.proprietary.sxn.SXN20",
    "بينمي_2_أنواع_بروبريتاري_سكسن_SXN21": "pynmea2.types.proprietary.sxn.SXN21",
    "بينمي_2_أنواع_بروبريتاري_سكسن_SXN22": "pynmea2.types.proprietary.sxn.SXN22",
    "بينمي_2_أنواع_بروبريتاري_سكسن_SXN23": "pynmea2.types.proprietary.sxn.SXN23",
    "بينمي_2_أنواع_بروبريتاري_سكسن_SXN24": "pynmea2.types.proprietary.sxn.SXN24",
    "بينمي_2_أنواع_بروبريتاري_فتكس_VTX": "pynmea2.types.proprietary.vtx.VTX",
    "بينمي_2_أنواع_بروبريتاري_فتكس_فتكس0": "pynmea2.types.proprietary.vtx.VTX0000",
    "بينمي_2_أنواع_بروبريتاري_فتكس_فتكس012": "pynmea2.types.proprietary.vtx.VTX0012",
    "بينمي_2_أنواع_بروبريتاري_فتكس_فتكس02": "pynmea2.types.proprietary.vtx.VTX0002",
    "بينمي_2_أنواع_بروبريتاري_فتكس_فتكس020": "pynmea2.types.proprietary.vtx.VTX0020",
    "بينمي_2_أنواع_بروبريتاري_كود_KWD": "pynmea2.types.proprietary.kwd.KWD",
    "بينمي_2_أنواع_بروبريتاري_كود_كودوبل": "pynmea2.types.proprietary.kwd.KWDWPL",
    "بينمي_2_أنواع_بروبريتاري_مجن_MGN": "pynmea2.types.proprietary.mgn.MGN",
    "بينمي_2_أنواع_بروبريتاري_مجن_مجنوبل": "pynmea2.types.proprietary.mgn.MGNWPL",
    "بينمي_2_أنواع_بروبريتاري_نور_NOR": "pynmea2.types.proprietary.nor.NOR",
    "بينمي_2_أنواع_بروبريتاري_نور_NORC1": "pynmea2.types.proprietary.nor.NORC1",
    "بينمي_2_أنواع_بروبريتاري_نور_NORC4": "pynmea2.types.proprietary.nor.NORC4",
    "بينمي_2_أنواع_بروبريتاري_نور_NORH4": "pynmea2.types.proprietary.nor.NORH4",
    "بينمي_2_أنواع_بروبريتاري_نور_NORI1": "pynmea2.types.proprietary.nor.NORI1",
    "بينمي_2_أنواع_بروبريتاري_نور_NORS1": "pynmea2.types.proprietary.nor.NORS1",
    "بينمي_2_أنواع_بروبريتاري_نور_NORS4": "pynmea2.types.proprietary.nor.NORS4",
    "بينمي_2_أنواع_بروبريتاري_نور_NOR_يدينتيفير": "pynmea2.types.proprietary.nor.NOR.identifier",
    "بينمي_2_أنواع_بروبريتاري_نور_نوربت0": "pynmea2.types.proprietary.nor.NORBT0",
    "بينمي_2_أنواع_بروبريتاري_نور_نوربت4": "pynmea2.types.proprietary.nor.NORBT4",
    "بينمي_2_أنواع_بروبريتاري_نور_نوربت7": "pynmea2.types.proprietary.nor.NORBT7",
    "بينمي_2_أنواع_بروبريتاري_نور_نوربت9": "pynmea2.types.proprietary.nor.NORBT9",
    "بينمي_2_أنواع_بروبريتاري_نور_نوروت4": "pynmea2.types.proprietary.nor.NORWT4",
    "بينمي_2_أنواع_بروبريتاري_نور_نوروت7": "pynmea2.types.proprietary.nor.NORWT7",
    "بينمي_2_أنواع_بروبريتاري_نور_نوروت9": "pynmea2.types.proprietary.nor.NORWT9",
    "بينمي_2_أنواع_بروبريتاري_وبكس_UBX": "pynmea2.types.proprietary.ubx.UBX",
    "بينمي_2_أنواع_بروبريتاري_وبكس_UBX00": "pynmea2.types.proprietary.ubx.UBX00",
    "بينمي_2_أنواع_بروبريتاري_وبكس_UBX03": "pynmea2.types.proprietary.ubx.UBX03",
    "بينمي_2_أنواع_بروبريتاري_وبكس_UBX04": "pynmea2.types.proprietary.ubx.UBX04",
    "بينمي_2_أنواع_تالكير_AAM": "pynmea2.types.talker.AAM",
    "بينمي_2_أنواع_تالكير_ALK": "pynmea2.types.talker.ALK",
    "بينمي_2_أنواع_تالكير_ALM": "pynmea2.types.talker.ALM",
    "بينمي_2_أنواع_تالكير_APA": "pynmea2.types.talker.APA",
    "بينمي_2_أنواع_تالكير_APB": "pynmea2.types.talker.APB",
    "بينمي_2_أنواع_تالكير_BEC": "pynmea2.types.talker.BEC",
    "بينمي_2_أنواع_تالكير_BOD": "pynmea2.types.talker.BOD",
    "بينمي_2_أنواع_تالكير_BWC": "pynmea2.types.talker.BWC",
    "بينمي_2_أنواع_تالكير_BWR": "pynmea2.types.talker.BWR",
    "بينمي_2_أنواع_تالكير_BWW": "pynmea2.types.talker.BWW",
    "بينمي_2_أنواع_تالكير_DBS": "pynmea2.types.talker.DBS",
    "بينمي_2_أنواع_تالكير_DBT": "pynmea2.types.talker.DBT",
    "بينمي_2_أنواع_تالكير_DPT": "pynmea2.types.talker.DPT",
    "بينمي_2_أنواع_تالكير_DTM": "pynmea2.types.talker.DTM",
    "بينمي_2_أنواع_تالكير_GBS": "pynmea2.types.talker.GBS",
    "بينمي_2_أنواع_تالكير_GGA": "pynmea2.types.talker.GGA",
    "بينمي_2_أنواع_تالكير_GLL": "pynmea2.types.talker.GLL",
    "بينمي_2_أنواع_تالكير_GNS": "pynmea2.types.talker.GNS",
    "بينمي_2_أنواع_تالكير_GRS": "pynmea2.types.talker.GRS",
    "بينمي_2_أنواع_تالكير_GSA": "pynmea2.types.talker.GSA",
    "بينمي_2_أنواع_تالكير_GST": "pynmea2.types.talker.GST",
    "بينمي_2_أنواع_تالكير_GSV": "pynmea2.types.talker.GSV",
    "بينمي_2_أنواع_تالكير_HDG": "pynmea2.types.talker.HDG",
    "بينمي_2_أنواع_تالكير_HDM": "pynmea2.types.talker.HDM",
    "بينمي_2_أنواع_تالكير_HDT": "pynmea2.types.talker.HDT",
    "بينمي_2_أنواع_تالكير_HSC": "pynmea2.types.talker.HSC",
    "بينمي_2_أنواع_تالكير_MDA": "pynmea2.types.talker.MDA",
    "بينمي_2_أنواع_تالكير_MTW": "pynmea2.types.talker.MTW",
    "بينمي_2_أنواع_تالكير_MWD": "pynmea2.types.talker.MWD",
    "بينمي_2_أنواع_تالكير_MWV": "pynmea2.types.talker.MWV",
    "بينمي_2_أنواع_تالكير_OSD": "pynmea2.types.talker.OSD",
    "بينمي_2_أنواع_تالكير_R00": "pynmea2.types.talker.R00",
    "بينمي_2_أنواع_تالكير_RMA": "pynmea2.types.talker.RMA",
    "بينمي_2_أنواع_تالكير_RMB": "pynmea2.types.talker.RMB",
    "بينمي_2_أنواع_تالكير_RMC": "pynmea2.types.talker.RMC",
    "بينمي_2_أنواع_تالكير_ROT": "pynmea2.types.talker.ROT",
    "بينمي_2_أنواع_تالكير_RPM": "pynmea2.types.talker.RPM",
    "بينمي_2_أنواع_تالكير_RSA": "pynmea2.types.talker.RSA",
    "بينمي_2_أنواع_تالكير_RTE": "pynmea2.types.talker.RTE",
    "بينمي_2_أنواع_تالكير_STN": "pynmea2.types.talker.STN",
    "بينمي_2_أنواع_تالكير_TLL": "pynmea2.types.talker.TLL",
    "بينمي_2_أنواع_تالكير_TRF": "pynmea2.types.talker.TRF",
    "بينمي_2_أنواع_تالكير_TTM": "pynmea2.types.talker.TTM",
    "بينمي_2_أنواع_تالكير_TXT": "pynmea2.types.talker.TXT",
    "بينمي_2_أنواع_تالكير_VBW": "pynmea2.types.talker.VBW",
    "بينمي_2_أنواع_تالكير_VDR": "pynmea2.types.talker.VDR",
    "بينمي_2_أنواع_تالكير_VHW": "pynmea2.types.talker.VHW",
    "بينمي_2_أنواع_تالكير_VLW": "pynmea2.types.talker.VLW",
    "بينمي_2_أنواع_تالكير_VPW": "pynmea2.types.talker.VPW",
    "بينمي_2_أنواع_تالكير_VTG": "pynmea2.types.talker.VTG",
    "بينمي_2_أنواع_تالكير_VWR": "pynmea2.types.talker.VWR",
    "بينمي_2_أنواع_تالكير_VWT": "pynmea2.types.talker.VWT",
    "بينمي_2_أنواع_تالكير_WCV": "pynmea2.types.talker.WCV",
    "بينمي_2_أنواع_تالكير_WNC": "pynmea2.types.talker.WNC",
    "بينمي_2_أنواع_تالكير_WPL": "pynmea2.types.talker.WPL",
    "بينمي_2_أنواع_تالكير_XDR": "pynmea2.types.talker.XDR",
    "بينمي_2_أنواع_تالكير_XDR_جلب_ترانسدوسير": "pynmea2.types.talker.XDR.get_transducer",
    "بينمي_2_أنواع_تالكير_XTE": "pynmea2.types.talker.XTE",
    "بينمي_2_أنواع_تالكير_ZDA": "pynmea2.types.talker.ZDA",
    "بينمي_2_أنواع_تالكير_ترانسدوسير": "pynmea2.types.talker.Transducer",
    "بينمي_2_تدفق_NMEA_تدفق_ريدير": "pynmea2.stream.NMEAStreamReader",
    "بينمي_2_تدفق_NMEA_تدفق_ريدير_التالي": "pynmea2.stream.NMEAStreamReader.next",
    "بينمي_2_سيتالك_وتيلس_سي_تالك": "pynmea2.seatalk_utils.SeaTalk",
    "بينمي_2_نمي_NMEA_سينتينك": "pynmea2.nmea.NMEASentence",
    "بينمي_2_نمي_NMEA_سينتينك_أساس": "pynmea2.nmea.NMEASentenceBase",
    "بينمي_2_نمي_NMEA_سينتينك_بارس": "pynmea2.nmea.NMEASentence.parse",
    "بينمي_2_نمي_NMEA_سينتينك_تشيكسوم": "pynmea2.nmea.NMEASentence.checksum",
    "بينمي_2_نمي_NMEA_سينتينك_ريندير": "pynmea2.nmea.NMEASentence.render",
    "بينمي_2_نمي_NMEA_سينتينك_نوع": "pynmea2.nmea.NMEASentenceType",
    "بينمي_2_نمي_NMEA_سينتينك_يدينتيفير": "pynmea2.nmea.NMEASentence.identifier",
    "بينمي_2_نمي_بارس_خطأ": "pynmea2.nmea.ParseError",
    "بينمي_2_نمي_بروبريتاري_سينتينك": "pynmea2.nmea.ProprietarySentence",
    "بينمي_2_نمي_بروبريتاري_سينتينك_يدينتيفير": "pynmea2.nmea.ProprietarySentence.identifier",
    "بينمي_2_نمي_تالكير_سينتينك": "pynmea2.nmea.TalkerSentence",
    "بينمي_2_نمي_تالكير_سينتينك_يدينتيفير": "pynmea2.nmea.TalkerSentence.identifier",
    "بينمي_2_نمي_تشيكسوم_خطأ": "pynmea2.nmea.ChecksumError",
    "بينمي_2_نمي_سينتينك_نوع_خطأ": "pynmea2.nmea.SentenceTypeError",
    "بينمي_2_نمي_كويري_سينتينك": "pynmea2.nmea.QuerySentence",
    "بينمي_2_نمي_كويري_سينتينك_يدينتيفير": "pynmea2.nmea.QuerySentence.identifier",
    "بينمي_2_نمي_ملف_NMEA_ملف": "pynmea2.nmea_file.NMEAFile",
    "بينمي_2_نمي_ملف_NMEA_ملف_أغلق": "pynmea2.nmea_file.NMEAFile.close",
    "بينمي_2_نمي_ملف_NMEA_ملف_افتح": "pynmea2.nmea_file.NMEAFile.open",
    "بينمي_2_نمي_ملف_NMEA_ملف_اقرأ": "pynmea2.nmea_file.NMEAFile.read",
    "بينمي_2_نمي_ملف_NMEA_ملف_التالي": "pynmea2.nmea_file.NMEAFile.next",
    "بينمي_2_نمي_ملف_NMEA_ملف_بارس": "pynmea2.nmea_file.NMEAFile.parse",
    "بينمي_2_نمي_ملف_NMEA_ملف_ريدلين": "pynmea2.nmea_file.NMEAFile.readline",
    "بينمي_2_نمي_وتيلس_TZ_معلومات": "pynmea2.nmea_utils.TZInfo",
    "بينمي_2_نمي_وتيلس_TZ_معلومات_تزنام": "pynmea2.nmea_utils.TZInfo.tzname",
    "بينمي_2_نمي_وتيلس_TZ_معلومات_دست": "pynmea2.nmea_utils.TZInfo.dst",
    "بينمي_2_نمي_وتيلس_TZ_معلومات_وتكوفسيت": "pynmea2.nmea_utils.TZInfo.utcoffset",
    "بينمي_2_نمي_وتيلس_تاريخ_ووقت_فيكس": "pynmea2.nmea_utils.DatetimeFix",
    "بينمي_2_نمي_وتيلس_تيميستامب": "pynmea2.nmea_utils.timestamp",
    "بينمي_2_نمي_وتيلس_داتيستامب": "pynmea2.nmea_utils.datestamp",
    "بينمي_2_نمي_وتيلس_دم_إلى_سد": "pynmea2.nmea_utils.dm_to_sd",
    "بينمي_2_نمي_وتيلس_فاليد": "pynmea2.nmea_utils.valid",
    "بينمي_2_نمي_وتيلس_فاليد_GGA_فيكس": "pynmea2.nmea_utils.ValidGGAFix",
    "بينمي_2_نمي_وتيلس_فاليد_GSA_فيكس": "pynmea2.nmea_utils.ValidGSAFix",
    "بينمي_2_نمي_وتيلس_فاليد_RMC_ستاتوس_فيكس": "pynmea2.nmea_utils.ValidRMCStatusFix",
    "بينمي_2_نمي_وتيلس_فاليد_VBW_فيكس": "pynmea2.nmea_utils.ValidVBWFix",
    "بينمي_2_نمي_وتيلس_فاليد_ستاتوس_فيكس": "pynmea2.nmea_utils.ValidStatusFix",
    "بينمي_2_نمي_وتيلس_لات_لون_فيكس": "pynmea2.nmea_utils.LatLonFix",
}

PYNMEA2_CONSTS = {
}

IMPORT_MODULES = ['pynmea2', 'pynmea2.nmea', 'pynmea2.nmea_file', 'pynmea2.nmea_utils', 'pynmea2.seatalk_utils', 'pynmea2.stream', 'pynmea2.types.proprietary.ash', 'pynmea2.types.proprietary.grm', 'pynmea2.types.proprietary.kwd', 'pynmea2.types.proprietary.mgn', 'pynmea2.types.proprietary.nor', 'pynmea2.types.proprietary.rdi', 'pynmea2.types.proprietary.srf', 'pynmea2.types.proprietary.sxn', 'pynmea2.types.proprietary.tnl', 'pynmea2.types.proprietary.ubx', 'pynmea2.types.proprietary.vtx', 'pynmea2.types.talker']
IMPORT_CHECK = r"(?<![\w.])(?:pynmea2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYNMEA2_HELP = [
    "# pynmea2 - مكتبة pynmea2 للغة APL",
]

_PYNMEA2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pynmea2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYNMEA2_CONSTS:
        return PYNMEA2_CONSTS[word]
    if word in PYNMEA2_FUNCS:
        return PYNMEA2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYNMEA2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYNMEA2_TOKEN.sub(_pynmea2_replace, text)
