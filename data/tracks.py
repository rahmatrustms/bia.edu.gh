"""Central catalogue of starter audio tracks.

Each entry: (title, reciter, category, audio_url, image_url, duration_seconds).
The database is synchronized with this catalogue during application startup.
"""
reciter_categories = {
    "Abubakar-Abdulai": ("Islamic Lectures", "Quran Recitation"),
    "Sanauallah-Ishaq-Frimpong": ("Qur'an Recitation & Translation",),
    "Others": ("Duas & Supplications", "Islamic Lectures", "Quran Recitation"),
}

tracks = [
    (
        "(001)_Al-Faatiha",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/001__Al-Faatihah_k5vow7.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(002)_Al-Baqarah",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/002__Al-Baqara_xbuuvk.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(004)_An-Nisaa",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/004__An-Nisaa_1-10_bqvp9x.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(006)_Al-An'aam",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/006__Al-An_aam_n4sl3o.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(007)_Al-A'raaf_94-137",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/007__Al-A_raaf_94-137_izcjmk.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(012)_Yuusuf",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/012__Yuusuf_z3lx0k.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(014)_Ibrahim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/014__Ibrahim_l093am.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(017)_Al-Israa_22-39",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/017__Al-Israa_22-39_ssn0nf.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(018)_Al-Kahf_1-27",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/018__Al-Kahf_1-27_rc9sid.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(018)_Al-Kahf_10-18",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/018__Al-Kahf_10-18_qbequf.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(019)_Maryam",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/019__Maryam_qn7vua.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(024)_An-Nuur",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/024__An-Nuur_nnrwpk.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(027)_An-Naml_54-58",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/027__An-Naml_54-58_pyz4xw.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(036)_Yaaseen_13-30",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/036__Yaaseen_13-30_w5516x.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(061)_As-Saff",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/061__As-Saff_xmek1w.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(062)_Al-Jumu'a",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/062__Al-Jumu_a_neg2xy.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(064)_At-Taghaabun",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/064__At-Taghaabun_h3umbt.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(065)_Aṭ-Ṭalaaq",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/065__A%E1%B9%AD-%E1%B9%ACalaaq_pusqck.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(066)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-multi-services/video/upload/fl_attachment/f_auto/q_auto/066__At-Tahriim_pwqqjn.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(067)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(068)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(069)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(070)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(071)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(072)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(073)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(074)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(075)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(076)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(077)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(078)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(079)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(080)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(081)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(082)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(083)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(084)_At-Tahriim",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/084__Al-Inshiqaaq_fgwstz.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(085)_Al-Buruuj",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/085__Al-Buruuj_otpvve.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(086)_Aṭ-Ṭariq",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/086__At-Taariq_xmqi7t.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(087)_Al-A'laa",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/087__Al-A_laa_cp54d1.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(088)_Al-Ghaashiyah",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/088__Al-Ghaashiyah_racmrd.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(089)_Al-Fajr",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/089__Al-Fajr_yijkob.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(090)_Al-Balad",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/090__Al-Balad_bakn9w.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(091)_Ash-Shams",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/091__Ash-Shams_bgi076.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(092)_Al-Lail",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/092__Al-Lail_pkezml.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(093)_Ad-Duhaa",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/093__Ad-Duhaa_s7wuwe.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(094)_Ash-Sharh",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/094__Ash-Shrah_ojucdo.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(095)_Al-Teen",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/095__At-Teen_fvqlqe.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(096)_Al-'Alaq",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/096__Al-Alaq_kjcfuu.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(097)_Al-Qadr",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/097__Al-Qadar_eha5ud.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(098)_Al-Bayyinah",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/098__Al-Bayyinah_y9xmy2.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(099)_Az-Zalzalah",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/099__Az-Zalzalah_q38g3p.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(100)_Al-Aadiyaat",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/100__Al-Aadiyaat_uqiguu.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(101)_Al-'Qaari'ah",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/101__Al-_Qaari_ah_ll5cmp.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(102)_At-Takaathur",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/102__At-Takaathur_bl8ddq.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(103)_Al-Asr",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/103__Al-Asr_io35ji.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(104)_Al-Humazah",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/104__Al-Humazah_nhlrnf.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(105)_Al-Feel",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/105__Al-Feel_udjadt.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(106)_Al-Quraysh",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/106__Quraysh_k9lcui.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(107)_Al-Maa'un",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/107__Al-Maa_un_kuw59r.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(108)_Al-Kawthar",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/108__Al-Kawthar_dgxw57.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(109)_Al-Kaafiruun",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/109__Al-Kaafiruun_iyi4ua.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(110)_An-Nasr",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/110__An-Nasr_onq4gd.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(111)_Al-Masad",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/111__Al-Masad_o1jeen.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(112)_Al-Ikhlas",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/112__Al-Ikhlas_qqkd3c.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(113)_Al-Falaq",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/113__Al-Falaq_b8aema.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "(114)_An-Nas",
        "Sanauallah-Ishaq-Frimpong",
        "Qur'an Recitation & Translation",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/fl_attachment/f_auto/q_auto/114__An-Nas_f1pbyn.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/f_auto/q_auto/sanaullah_zx8chp.jpg",
        0,
    ),

    (
        "Accursed-Satan",
        "Others",
        "Islamic Lectures",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/Accursed_Satan_z34rry.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/otherReciters_d9ywju.avif",
        0,
    ),

    (
        "Hisnul-Muslim_(Twi)",
        "Others",
        "Duas & Supplications",
        "https://res.cloudinary.com/rahmatrust-m-s/video/upload/Hinul-Muslim__Twi_iikqqf.mp3",
        "https://res.cloudinary.com/rahmatrust-m-s/image/upload/otherReciters_d9ywju.avif",
        0,
    )
]

tracks.append((
    "Quran Recitation by Abubakar-Abdulai",
    "Abubakar-Abdulai",
    "Quran Recitation",
    "https://res.cloudinary.com/rahmatrust-m-s/video/upload/Ustaz_Abubakar_xn7gux.ogg",
    "https://res.cloudinary.com/rahmatrust-m-s/image/upload/abubakar_qzpdnv.jpg",
    0,
))
