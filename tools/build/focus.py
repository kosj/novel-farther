# 세로 화면(휴대폰)에서는 16:9 그림의 40% 남짓만 보입니다. 장면마다 누가 가로 몇 %에 서 있는지 적어 두면
# 엔진이 말하는 사람 쪽으로 화면을 옮깁니다. 맨 앞에 적은 사람이 장면이 열릴 때 보이는 곳입니다.
# j 정우 s 서윤 k 지수 m 어머니 f 아버지 h 혜린 y 정민 b 민호 e 은정 x 민경·남자 c 대표 t 담임·팀장 g 지호 엄마·경비 p 교수 o 물건·그 밖
FOCUS = '''
airport j20 s76|airport_hug j42 s55|airport_talk s33 j74|alley_run j35|alley_run_empty o35|alley_sign j33|alley_sign_two j30 k50|allnighter j36 b73|allnighter_alone j62|allnighter_collapse j30 b68|allnighter_minho j36 b73
art_award s57 t22 j78|artroom s50|aunt_kimbap h60 j37 s16|aunt_kimbap_door h73 j27 m42|aunt_kimbap_sign h52 s25|aunt_kimbap_talk j28 h64|aunt_shop j24 h68 s86|backs100 s60 j30|backs100_backs o45
backs100_folder s60 j25|backs100_laugh s78 j42|bday_bed s27 j64|bday_search j60|beach s63 j34|beach_erase s57 j82|beach_interview j36 s66|beach_pinky j27 s73|beach_sad s65 j34|bestseller k30 o75
bike s61 f16 j37|bike_hold s54 f25 j78|bike_nightride j33 s84|bike_palm s46 f33 j77|bike_porch f28 j55|bike_yardbike s62 f24 j82|birthday s55 j28|birthday_balloons s33 j77|blind_date e80 j36
book k28 j62|book_angry k30 j66|book_angry_smile k46|book_bookmarks k40|book_choose j66 k22|book_ledger j56 k20|book_name k26 j63|book_night k28 j70 o55|book_night_postcard k36 j85|book_night_solo k25
book_night_card k48|book_night_ledger o42|book_night_wait o62|book_night_gasp k52|book_ribbon_solo k45|chuseok_paper o42 f36 j66
book_notice j30 k82|book_reunion k30 j66|book_ribbon k30 j63|book_rain k30 j63|book_window j30 k76 x64|brochure j42|bus_home j37 s54|busstop k55 j39|busstop_bookmark o45|busstop_bus k66 j25|cafe j37|cafe_breakup e52
call j30 s74|call_cry j30 s78|call_cry_kimbap j37|call_pinky s67|campus j46 s85 p24|campus_file s56 j87 p27|campus_walk j35 s63|car_back j72 h30 s38|chilsun_sea s57 h35 j12|chilsun_sea_beer j26 y66
chilsun_sea_family f50 s65 m33 h85 y14 j14|chuseok k52 m24 j86|chuseok_drawings f36 j66|chuseok_lying j28 m57 k78|chuseok_whisper k50 h33 j85|commute_call j45|cooking s79 j20|cooking_apron j25 g66 s45
cooking_stare s77 j20|coupon j55|desk s32 j70|desk_postit s38 j72|desk_shock s30 j70|dishes s60 j43|dishes_before j33 s71|door j41|door_brown o45|door_crack j45|door_knock j45|door_note o45
dorm j50 s23 k82|dorm_detective k80 s23 j53|dorm_kitchen j47|dorm_kitchen_together j38 s68|dorm_night_post s42|dorm_night_post_nopin s46|dorm_night_post_phone s46|dorm_night_post_photo o50|dorm_two s28 j66|dorm_two_kimbap2 s30 j70|dorm_wall s42 j76|entrance j42 s33
ex_cafe j30 x83|ex_cafe_umbrellas j30 x80|ex_call j47|ex_window j33 s60 x73|ex_window_arm s48 j32|exhibition s28 j43 o80|flu s30 j65|flu_dawn j58 s33|framed s63 j22|freezer s30 j72|friend_visit j32 s65
gate_lanyard j58 s40|grad_party j80 s43 m12 f24|grad_party_announce f40 m12 j83|grad_party_award j80 s42 m12 f25|graduation s34 j58|hairpin s70 j35|hand_sketch s66 j28|hangang e71 j30|hill k65 j28
hill_ring k65 j30|hiragana_office j70 b35|homecome s30 j67|hosp_room k37 j76|hosp_room_angry k32 j80|hosp_room_hand k38 j85|hospital k53 j35|hospital_hall k70 j31|hospital_bed m65 j30|hospital_mom j50 m20 k82
hospital_worry k53 j32|k1_box o45|k1_late j70 t20|k1_lunch s62 j22|k1_night j63|k1_question s30 j58|k1_question_chair s40 j60|k1_question_hunt s57 j57|k1_question_pin s56 j56|k1_question_sad s32 j58
kamo_night s50 j37|kamo_night_cry s55 j38|kamo_umbrella j35 k53|kamo_umbrella_apart j23 k66|kamo_umbrella_bridge s40|kamogawa j28 k66|kamogawa_gap o49|kamogawa_hands k57 j34|kamogawa_leave s78 k33 j20|kansai s32 j70
kansai_bento s25 j57 k83|kansai_bento_solo s30 j70|kansai_cry j70 s30|kansai_gate j36 k66|kansai_hug j49 s47|kansai_immigration j26 o80|kansai_sign s48|kimjang s24 m45 f68 j88|kimjang_hug f58 s45|kitchen j55
kitchen_hair s54 j40|kitchen_hair_loose s35 j74|kitchen_hair_mirror s54 j35|kitchen_lesson j33 s66|kitchen_lesson_burst s66 j34|kitchen_teen j28 s78|kitchen_teen_cake j24 s77 o42|lan_braid j58|living j35|living_ramen j35|lonely j32 o85|lonely_fridge j43
lonely_wallet j38|lonely_window j35 o75|lunchbox_night j33|meeting_call j42|menu_board j50 b25|mom_call s66 j35|night_phone j38|notice s34 j62|notice_bag o55|notice_cry s34 j64|notice_iron j45 s78
office b70 j40|office_ceo c28 j68|office_credits b42 j46|office_down j35 b68|office_matchmake b33 j74|office_sunday j60|officekid s65 j38|officekid_boss s57 t75 j35|officekid_char1 s58 j38|officekid_paper j40 s67
officekid_staff s60 t28 j66|paper_board s44|parents_leave m33 s26 f64 j84|parents_move s38 j20 m50 f78|peephole s34 o62|photos s55 j38|photos_dol o45|photos_doorway s33 j75|picnic_box s50|plane k53 j27
plane_solo j37|pojang j40 k70|pojang_alone j63|pojang_pinky k66 j32|pojang_snow j38 k65|portfolio s36 j62|portfolio_cover o50|portfolio_log s38 j62|postit j50|proof o44|proof_cover o55|proof_lastpage o38
proof_back1 o55|proof_back2 o62|proof_minho_book b27 j73|proof_minho_talk j70 b27|proof_pages o45|rain_eaves s71 j42|rain_eaves_sketch s71 j43|scarf s28 j55|scarf_lap s27 j69|school_gate j66 g22|school_office s38 j20 t82|server_down j45
shirt_mirror j72|side_dishes h55 y73 j20|side_job j42|side_job_paper s28 j70|side_job_shelf s31 j68|signing j75 s12|signing_applause j55|signing_jisoo s58 k43 j30|signing_grandpa o35 j65|signing_sign s60 k20 j32
songpyeon s57 j38|songpyeon_answer s60 j84 o18|songpyeon_prep j53 m27 f86|songpyeon_speech s50 j26 t86|sports j28 s80|sports_eve s32 j57|sports_finish j34 s40|sports_start j30|store j37 o85|street j38|street_jisoo k62 j28|street_glass j53|street_across k72
street_vinyl j42|taxi_mom m30 j72|taxi_night j44|teen_fight s36 j72|trio_call j32 k53 s77|trio_call_close k55 j28 s77|umbrella_teen s58 j42|uniform s28 j78|vac_plan s44 j65|valley_trip s33 h22 y52 j85
valley_trip_dam s23 j48|valley_trip_dusk s38 h22 j83|valley_trip_pebbles s60 j25|valley_trip_play y33 s32 j70|wed j42 s30 k58 m75|wed_bento_wed k60 s24 j35 m85|wed_call s47 k58 j37|wed_call_chair o50
wed_call_letter k50 j27 m85|wed_face s36 k60|wed_frame s28 j66|wed_sixhands o47|wed_speech c13 j42 k55 m76 f90|yard s60 j43 m27 f67|yard_ask s30 j75|yard_bye s30 m43 f75 j20|yard_bye_pouch s30 h72 y48|yard_dinner j83 f42 m18
yard_hands s28 j68|yard_hw s40 m22 j77 f53|yard_hw_ears s42 m22 j80|yard_hw_sheet s34 j34|yard_hw_form s34 o64|yard_hw_form2 j32 s64 o64|yard_hw_whisper m25 j43 s85|yard_joy s62 m55 j22 f85|yard_nap j80 s27 f67|yard_sad s60 m27 j43 f68|yard_talk j47 m20 f70
yard_talk_bankbook j45 f70 m20
'''
import re
FOC = {}
for e in re.split(r'[|\n]', FOCUS):
    e = e.split()
    if e: FOC[e[0]] = ' '.join(e[1:])
