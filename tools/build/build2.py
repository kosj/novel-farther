import os, tempfile
# 결과물을 쓰는 곳: 저장소 맨 위(tools/build/의 두 단계 위). 다른 곳에 쓰려면 VN_OUT 환경 변수로 지정합니다.
ROOT = os.path.join(os.environ.get('VN_OUT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')), '')
CHECK_JS = os.path.join(tempfile.gettempdir(), 'vn_check.js')   # node --check 로 문법을 검사할 스크립트
import json, re
C = json.load(open('cur_consts.json'))
BG = C['BG']
FXMAP = dict(kitchen='rain', yard='motes', desk='motes', airport='motes', cafe='none', street='star', office='motes', book='motes', proof='motes', call='star',
  hill='leaf', wed='petal', sports='leaf', officekid='motes', door='none', artroom='motes', living='none', busstop='rain', hospital='none', blackout='rain',
  kamogawa='petal', signing='motes', bike='firefly', beach='motes')
for k, v in FXMAP.items(): BG[k]['fx'] = v
NEW = [
 ('kitchen_hair','아침 식탁, 짝짝이 머리','motes','a kitchen on a school morning, a father clumsily braiding his 8-year-old daughter\'s hair into uneven pigtails, the girl holding a hand mirror'),
 ('birthday','풍선 오십 개의 생일','confetti','a living room decorated for a 9th birthday party with fifty balloons, a father in a party hat reading a treasure hunt clue to excited children'),
 ('yard_hw','여름방학의 마루','motes','an old family house porch on a summer afternoon, a 10-year-old girl drawing six hands for her homework, grandparents with a fan and watermelon, her father nearby'),
 ('graduation','초등학교 졸업식','snow','an elementary school graduation in February, a 12-year-old girl with a diploma, her father awkwardly holding two bouquets'),
 ('photos','장롱 위의 사진첩','motes','a living room during autumn cleaning, a 12-year-old girl looking through an old family photo album, her father frozen with a rag, dust in a sunbeam'),
 ('yard_talk','해 질 녘 마루의 세 사람','firefly','an old family house porch at dusk, elderly parents and their son in his 40s talking quietly over barley tea'),
 ('kitchen_teen','히라가나 냉장고','none','a kitchen at night with hiragana flash cards on the fridge, a father reading interview questions to his 18-year-old daughter'),
 ('kimjang','마지막 김장','snow','kimjang day in a winter yard, a grandmother teaching her 18-year-old granddaughter, who sketches her hands while the grandfather poses'),
 ('kitchen_lesson','김밥 수업','motes','a Sunday kitchen, a father teaching his 20-year-old daughter to roll kimbap, the daughter laughing at a burst roll'),
 ('yard_bye','출국 일주일 전','motes','an old family house porch in late winter, a 20-year-old woman drawing four hands while her grandparents pack and oil a suitcase'),
 ('kansai','간사이 공항','motes','Kansai airport arrivals, a 22-year-old woman holding an old crayon sign running to her father'),
 ('dorm','다다미 여섯 장','motes','a six-tatami dorm room in Kyoto with a wall of hand drawings, three people laughing over burst kimbap'),
 ('cooking','봄의 조리실','none','an elementary school cooking classroom in spring, mothers and children at every table, a 10-year-old girl standing alone with a band-aid on her finger, her father frozen in the doorway'),
 ('notice','구겨진 가정통신문','none','a living room at night, a father kneeling to eye level holding a crumpled school notice, his crying 10-year-old daughter in front of him'),
 ('songpyeon','가을의 송편 수업','motes','an elementary school cooking classroom in autumn, a father in a faded floral apron, the only man among mothers, holding up a lopsided songpyeon while his daughter laughs'),
 ('kamo_night','가모가와의 밤','petal','the Kamo riverbank at night, a father and his 22-year-old daughter sitting close, her head on his shoulder'),
 ('k1_question','밤 열한 시의 질문','rain','A small apartment kitchen at 11 p.m., a single father in his mid 30s with glasses sitting at the dining table in front of a laptop full of red error messages, dirty dishes in the sink and a piled laundry basket, his 7-year-old daughter in pajamas clutching a toy rabbit by the ear standing by the table and looking up at him with a serious question, dim warm light, rain on the dark window.'),
 ('k1_lunch','빈 도시락통','motes','A small apartment entrance in the evening, a 7-year-old girl in a yellow raincoat with a school backpack running in and shaking an empty lunch box high above her head, her father in his 30s with glasses kneeling with open arms and laughing, warm light.'),
 ('hairpin','문방구 앞, 노란 머리핀','motes',"In front of a small Korean neighborhood stationery shop on an evening street, a father in his 30s with glasses crouching to clip a small yellow hairpin crookedly on his 7-year-old daughter's bangs, the girl holding very still with shining eyes, a shop window full of colorful stationery, warm streetlight."),
 ('entrance','입학식 날','petal',"An elementary school entrance ceremony in March in Korea, a 7-year-old girl with an oversized school backpack holding onto her father's black wrist brace instead of his hand while posing for a photo at the school gate, other children posing with their mothers, the father in a suit jacket with glasses smiling awkwardly."),
 ('flu','진눈깨비 내리던 독감의 밤','sleet','A small apartment living room on a winter night, cold rain and sleet streaking down a frosted window, a 9-year-old girl with a bob haircut asleep under a thick blanket on the sofa with a wet towel on her forehead, her father with glasses sitting on the floor beside her, typing on a laptop with one hand and holding her small hand with the other, a thermometer and medicine on the table, lamp light.'),
 ('songpyeon_prep','어머니의 송편 수업','motes','The kitchen of an old Korean family house in early autumn, an elderly mother in a floral blouse teaching her son in his late 30s with glasses how to knead rice cake dough, flour all over his black wrist brace, the old mother holding up a faded floral apron, the old father watching from the doorway with a small smile, warm light.'),
 ('dishes','고무장갑 낀 포옹','none','A small apartment kitchen in the evening, a father in his late 30s with glasses wearing pink rubber gloves at the sink hugging his 11-year-old daughter with a bob haircut and a yellow hairpin with his wet gloved hands, water dripping, the girl complaining but not pulling away, dishes in the rack.'),
 ('store','자정의 편의점','none','A Korean convenience store at midnight, a man in his early 40s with glasses in a navy hoodie standing very seriously in front of a shelf of feminine care products holding a basket full of different packages, a kind middle-aged female cashier smiling and placing a hand warmer pack on the counter, fluorescent light, gentle humor.'),
 ('school_office','교무실','motes',"A Korean middle school teachers' office in spring, a 14-year-old girl in a navy school uniform with a bob haircut, a yellow hairpin and a small cut on her lip turning her face away, her father in his 40s with glasses, a navy hoodie and a company ID lanyard standing beside her out of breath, a female homeroom teacher at a desk, a boy with tissue on his nose and his mother in the background, tense."),
 ('teen_fight','세게 닫힌 문','none','An apartment hallway at night, a 14-year-old girl in a navy school uniform shouting with tears in her eyes in front of her bedroom door, her father in a navy hoodie standing frozen with car keys in his hand, harsh shadows, emotional confrontation.'),
 ('framed','<문 앞의 접시>','motes','An apartment hallway at night, a 15-year-old girl with a bob haircut and a yellow hairpin opening her bedroom door wide and holding out a framed painting of a dark hallway with a plate of apple slices in front of a closed door and a big hand with a wrist brace, a silver prize ribbon on the frame, her father in a navy hoodie looking at it with wet eyes.'),
 ('umbrella_teen','기울어진 우산','rain','A rainy afternoon in front of a Korean middle school gate, a father in his 40s with glasses and his 15-year-old daughter in a navy school uniform walking home under one transparent umbrella, the daughter tilting the umbrella toward her father, both half wet, puddles, soft gray light.'),
 ('hand_sketch','손 크로키','motes','A small apartment kitchen at night, a father in his 40s with glasses resting his hand with a black wrist brace on the table under a lamp, his 17-year-old daughter with a bob haircut and a yellow hairpin, charcoal-stained fingers, sketching his hand intensely in a sketchbook, a stack of hand drawings beside her.'),
 ('ex_window','카페 건너편 길','motes','A summer street in Seoul in front of a cafe, a father in his 40s with glasses waiting alone across the street under a tree, seen from behind, and through the cafe window his 17-year-old daughter in a school uniform sitting across from an elegant woman in her 40s with long hair in a beige blouse, heat haze, lonely.'),
 ('peephole','문구멍 너머','none','View through a door peephole with a strong fisheye lens effect, an apartment corridor at night, an 18-year-old girl with a bob haircut and a yellow hairpin in a winter coat receiving a gift-wrapped box from a shy teenage boy in a school uniform who is bowing, a red-faced moment.'),
 ('homecome','면접에서 돌아온 날','snow','An apartment entrance in January, an 18-year-old girl with a bob haircut and a yellow hairpin just back from a trip with a small suitcase and a winter coat, still wearing her shoes and talking excitedly with her hands, her father in a navy hoodie standing in the hallway listening with a mug in his hand.'),
 ('hangang','삼월의 한강','star','Han River park in Seoul on a summer night, a man in his late 40s with glasses in a neat shirt walking along the river path beside a woman in her 40s with a short bob and a trench coat, seen slightly from behind, city lights and bridge lights on the water, he is talking eagerly while she listens with a polite smile, hopeful but slightly distant.'),
 ('bakery','동네 빵집의 단팥빵','motes','A small old neighborhood bakery at closing time, a man in his late 40s with glasses carefully receiving a small paper bag with one sweet red bean bun and a small cake box from an elderly baker, glass display cases half empty, warm light, the man looks hopeful.'),
 ('alley_dawn','태풍이 지나간 새벽 골목','drizzle','A narrow alley at dawn after a typhoon, wet pavement scattered with leaves and broken branches, a woman with round glasses and a mustard cardigan handing a transparent umbrella with a ribbon on its handle to a man in a navy hoodie, a tiny bookstore behind them, pale blue dawn light, clearing sky.'),
 ('reading','보리차 아저씨의 낭독회','motes','Inside a tiny cozy bookstore, a man in his late 40s with glasses sitting on a small chair reading a picture book aloud with an exaggerated funny expression to six small children on floor cushions, mothers and an old man listening, a woman with round glasses and a mustard cardigan at the counter resting her chin on her hand and watching him, warm afternoon light.'),
 ('lobby','일 층 로비','motes','An office building lobby, elevator doors opening, a woman with round glasses and a mustard cardigan holding a heavy box of books and looking surprised, a man in his late 40s with glasses in a navy hoodie with an ID lanyard also surprised, a younger man with headphones around his neck between them grinning like a detective.'),
 ('book_window','유리창 너머의 두 사람','leaf','Evening in a narrow alley, seen from outside the glass window of a tiny bookstore, inside the warm shop a man in an expensive tailored suit is holding the hands of a woman with round glasses and a mustard cardigan who looks down, in the foreground the faint reflection of a man in a navy hoodie standing outside in the alley, autumn leaves on the ground, misunderstanding.'),
 ('book_notice','영업 종료 안내문','leaf','Night, the outside of a tiny bookstore in an alley with a hand-written paper notice taped to the glass door, inside a woman with round glasses alone sticking price stickers on books with small sad shoulders, a man in a navy hoodie standing in the dark alley looking at the notice, fallen autumn leaves.'),
 ('hosp_room','새벽의 병실','motes','A hospital room at dawn, a man in his late 40s with glasses lying in bed with an IV drip and just waking up, a woman with round glasses and a mustard cardigan asleep in a chair beside the bed holding his hand, her eyes red from crying, a phone on the blanket, soft blue dawn light.'),
 ('book_night','얼룩진 책','motes','A tiny bookstore late at night lit by one warm lamp, packing boxes and tape, a woman with round glasses and a mustard cardigan holding out an illustrated book with a water stain on its corner and smiling as if she has waited a long time, a man in a navy hoodie standing in the doorway out of breath holding the same book.'),
 ('ex_cafe','진눈깨비 내리는 카페','sleet','A quiet cafe on a cold December afternoon with sleet on the window, a man in his late 40s with glasses in a navy coat sitting across from an elegant woman in her late 40s with long hair, she is looking down at an illustrated book on the table, two untouched cups of coffee, restrained calm closure.'),
 ('trio_call','삼자 통화 면접','motes','Inside a tiny bookstore at night, a man with glasses and a woman with round glasses and a mustard cardigan standing side by side at the counter looking nervously at a smartphone on a stand, on the screen a young woman with a bob haircut and a yellow hairpin with crossed arms like a strict interviewer, warm lamp light, funny.'),
 ('pojang','첫눈 오는 포장마차','snow','A Korean street food tent on a December night during the first snow, steam rising from a pot of fish cake skewers, a man in his late 40s with glasses happily eating fish cake while a woman with round glasses and a mustard scarf watches him smiling with a paper cup of broth, snow falling, warm orange light.'),
 ('campus','교수의 연구실','motes','An art university studio in Kyoto in spring, large windows, easels and drawings, an elderly gray-haired Japanese professor with kind eyes bowing to a man in his late 40s with glasses who bows back even deeper and awkwardly, a 22-year-old woman with a bob haircut and a yellow hairpin standing beside them looking up at the ceiling to hold back tears.'),
 ('dorm_kitchen','공용 주방의 칼질 소리','none',"A small shared kitchen in a Japanese student dormitory at night, a man in his late 40s with glasses holding a knife over chopped yellow pickled radish, frozen and listening, a door ajar behind him spilling warm light with two women's silhouettes talking inside, quiet and emotional."),
 ('chuseok','추석, 꽃무늬 앞치마','leaf','Chuseok at an old Korean family house in autumn, in the kitchen an elderly mother tying a faded floral apron around a woman with round glasses, both laughing, barley roasting on the stove, through the open door an elderly father and a man with glasses sitting on the wooden porch, persimmons on the tree.'),
 ('wed_call','화면 너머의 축하','petal','A small outdoor spring wedding in a garden, a groom in his late 40s with glasses and a bride with round glasses in a simple dress holding up a smartphone together, on the screen a young woman with a bob haircut and a yellow hairpin crying and smiling from a small room, cherry petals falling, guests in the background, bittersweet.'),
 ('exhibition','첫 개인전','motes',"A graduation exhibition at an art university in Kyoto, a huge drawing on the gallery wall of a big hand with a black wrist brace holding a small child's hand, a 23-year-old woman with a bob haircut and a yellow hairpin in a cream hoodie standing proudly beside her father in his late 40s with glasses who is wiping his eyes, visitors in the background, bright gallery light."),
 ('lonely','그해 겨울','sleet','A bus stop on a cold winter evening in freezing rain mixed with sleet, a man in his late 40s with glasses in a navy coat holding out his transparent umbrella to a high school student who has none, he himself standing in the rain, blurred city lights, lonely but kind.'),
 ('k1_night','밤 열한 시의 부엌','rain',"A small cluttered Korean apartment kitchen at 11 p.m. on a rainy night. A tired single father in his mid 30s with glasses and short black hair (the man in the character sheet) sits ALONE at a small wooden dining table, rubbing his forehead in front of a laptop whose screen is full of red error messages. Dirty dishes piled in the sink, an overflowing laundry basket on a chair, an old fridge covered with a little child's cute stickers, one pendant lamp, heavy rain streaking down the dark window with blurred city lights. No child in the scene. Quiet, lonely, worn out, but warm-toned."),
 ('friend_visit','친구가 온 날','leaf','An autumn afternoon in the same small Korean apartment. In the kitchen a father in his late 30s with glasses (the man in the sheet) wearing an apron freezes mid-motion while flipping a Korean rolled omelette in a square pan with chopsticks, listening, his ears turning red. In the background at the front entrance, his 11-year-old daughter with a bob haircut and a small yellow hairpin (the girl in the sheet) stands proudly with her hands on her hips, explaining something to a curious classmate girl of the same age with two pigtails and an art academy bag, who is taking off her shoes and looking around the apartment. Warm afternoon sunlight, a few autumn leaves visible outside the window.'),
 ('rain_eaves','민박집 처마 밑','rain','First day of a summer trip, heavy rain. Under the eaves of an old seaside guesthouse with a tiled roof, a father in his late 30s with glasses in a short-sleeve shirt (the man in the sheet) holds a soggy, wet printed schedule table and looks apologetic, while his 12-year-old daughter with a bob haircut and yellow hairpin (the girl in the sheet) sits on the wooden step beside him, happily sketching the grey stormy sea in a sketchbook with colored pencils. Grey and navy sea, rain falling in sheets, puddles, water dripping in a line from the eaves, cool blue-grey light with a warm lamp glowing behind them.'),
 ('grad_party','이인분 상','motes',"A family celebration for an elementary school graduation in February, inside the grandparents' old Korean house: a low wooden table on the warm maru floor filled with japchae glass noodles, a box of fried chicken and a plate of slightly burst homemade kimbap rolls, a small graduation bouquet. A 12-year-old girl with a bob haircut and yellow hairpin (the girl's sheet) stands and solemnly presents a hand-drawn certificate on white drawing paper with a crayon border and a yellow colored-pencil seal to her father; the father in his late 30s with glasses (the man's sheet) receives it with both hands, deeply moved, his ears red. The elderly grandmother and grandfather (their sheets) sit at the table laughing and clapping. Soft winter sunlight through traditional paper doors."),
 ('school_gate','닫힌 교문','star','Night in autumn at the front gate of a Korean middle school. The iron sliding gate is already closed and the school building is dark, a school festival banner still hangs on the fence. An elderly school security guard in a uniform holding a flashlight hands a folded exhibition pamphlet through the bars of the gate to a tired, out-of-breath man in his early 40s with glasses, a navy hoodie and a company ID lanyard (the man in the sheet). Streetlight, a few fallen leaves, cool night air, quiet regret.'),
 ('side_job','주말의 외주','none',"Late Saturday night in the same small Korean apartment kitchen. A man in his early 40s with glasses (the man in the sheet) hunches over a laptop at the dining table, BOTH wrists wrapped in black wrist braces, lines of code on the screen, empty energy drink cans and a cold mug of coffee, sticky notes, a calculator and a stack of art academy tuition bills. Taped on the fridge and wall behind him are his teenage daughter's charcoal drawings of hands and plaster busts. Dim desk lamp, dark circles under his eyes, tired but determined."),
 ('mom_call','십 년 만의 전화','none','A summer night in the same small Korean apartment kitchen. A man in his early 40s with glasses (the man in the sheet) sits at the table with his smartphone lying face-down in front of him, hands clasped, carefully telling his daughter something. Across from him his 17-year-old daughter with a bob haircut and a yellow hairpin (the girl in the sheet) in a white short-sleeve school uniform shirt has stopped sharpening a pencil with a box cutter, pencil shavings and charcoal sticks on spread newspaper, charcoal-blackened fingertips, looking down quietly with a complicated expression. An electric fan, an open window onto a summer night, warm lamp light, tense but tender.'),
 ('scarf','꺼진 텔레비전','none','A winter night in the same Korean apartment living room. An 18-year-old girl with a bob haircut and yellow hairpin (the girl in the sheet), wearing her navy school blazer under an open padded winter coat, sits on the sofa with flushed red cheeks, looking down at a gift-wrapped scarf box with a ribbon on her lap. Beside her, her father in his mid 40s with glasses (the man in the sheet) pretends to seriously watch a TV that is obviously switched off with a black screen, sneaking a sideways glance at her, his ears bright red. Warm lamp light, cold blue window, comedic and tender.'),
 ('candle_kimbap','촛불과 김밥','none','Night inside the same tiny cozy independent bookstore after closing, the ceiling lights switched off, several candles and a lantern glowing on the wooden counter, NO rain outside, a calm dark alley through the window. A woman with round glasses, wavy brown hair and a mustard cardigan (the woman in the sheet) holds a slice of burst homemade kimbap with chopsticks, eyes closed in delight as she chews; an open lunch box of slightly burst kimbap rolls sits between them. Across the counter a man in his late 40s with glasses and a navy hoodie (the man in the sheet) watches her nervously, hands on his knees. Two cups of barley tea, bookshelves glowing in candlelight, intimate and gentle.'),
 ('dorm_wall','그림으로 가득한 벽','motes',"Kyoto in spring, a small six-tatami student dormitory room. One entire wall is covered with pinned drawings: sketches of a big hand wearing a black wrist brace, a man's back, a man's ear, and a drawing of a man tilting his umbrella at a rainy bus stop. A man in his late 40s with glasses carrying a travel bag (the man in the sheet) stands looking at the wall, stunned and moved, while his 22-year-old daughter with a bob haircut, a faded yellow hairpin and an art supplies bag on her shoulder (the girl in the sheet) shows him the wall with a shy proud smile. A bamboo kimbap rolling mat and seaweed sheets on the small desk, soft afternoon light through a paper window. Only these two people."),
 ('uniform','교복 가게','none','Late February in a small Korean school uniform shop with racks of navy uniforms and a tall mirror. A 12-year-old girl with a bob haircut and yellow hairpin (the girl in the sheet), just changed into a brand-new navy middle school uniform blazer and skirt slightly too big for her, turns her face away and raises one hand to block the camera, embarrassed. Her father in his late 30s with glasses (the man in the sheet) holds up his smartphone to take a photo, frozen mid-gesture, his smile fading into surprise and a hint of loneliness. A shop owner with a measuring tape in the background. Soft winter daylight.'),
 ('backs100','백 장의 등','none',"Late at night in the same art academy studio, all lights off except one desk lamp. A 17-year-old girl with a bob haircut and yellow hairpin (the girl in the sheet) sits on the floor beside an easel, crying silently, wiping tears with charcoal-blackened hands. On her lap lies an open sketchbook full of charcoal drawings of the same man's back: asleep at a kitchen table, hunched at a monitor. Her father in his early 40s with glasses and black wrist braces (the man in the sheet) kneels beside her, gently holding out his smartphone whose screen is full of thumbnails of a child's crayon drawings. Tender and emotional, warm lamp light against a dark room."),
 ('portfolio','스무 장 고르기','none','An evening in December in the same art academy studio. About a hundred drawings are spread across the whole floor: a man running last in a race, a plate of fruit left at a closed door, a man asleep at a table, a bicycle on a country road, a big hand. An 18-year-old girl with a bob haircut and yellow hairpin (the girl in the sheet) kneels in the middle, overwhelmed and undecided, holding two drawings. Her father in his mid 40s with glasses (the man in the sheet) crouches beside her, showing her his phone screen full of image thumbnails and pointing at the drawings of people. Warm studio light, thoughtful mood.'),
 ('blind_date','첫 번째 소개팅','none','A bright weekday afternoon in the same cafe, clear dry weather, sunlight through the window, NO rain. A man in his late 40s with glasses (the man in the sheet), wearing a neat new light-blue shirt instead of his hoodie, leans forward eagerly showing photos of his daughter on his smartphone, beaming and talking too much. Across the table a woman in her early 40s with a short bob and a beige blouse smiles politely but a little distantly, her coffee untouched. Two cups and a small dessert. Gently comedic and a bit sad.'),
 ('allnighter','닷새째 새벽','none','Before dawn in the same game studio office, the room dark except for monitor glow and a faint blue window. A man in his late 40s with glasses and black wrist braces (the man in the sheet), hollow-eyed with heavy dark circles and messy hair, stares at a monitor showing a cozy bookstore web shop with green check marks. Beside him a young man in his late 20s with headphones around his neck and a flannel shirt (the young man in the sheet) rolls his chair close and looks at him with worry. Empty energy drink cans, cold coffee, sticky notes. Exhausted, about to collapse.'),
 ('call_cry','내가 매일 골랐어','none','Night in the same apartment. A man in his late 40s with glasses (the man in the sheet) holds a thin picture book whose cover shows a big hand holding a small hand, his smartphone propped up on a video call; tears run down his face, his ears are bright red, and he smiles through the tears. On the phone screen his 21-year-old daughter with a bob haircut and yellow hairpin (the girl in the sheet), in a Kyoto dorm room, is crying openly while smiling. Warm lamp light, deeply moving.'),
 ('book_angry','아무거나','none','Thursday evening in the same small independent bookstore. A woman in her early 40s with round glasses, wavy brown hair and a mustard cardigan (the woman in the sheet) has put a roll of packing tape down hard on the counter beside half-wrapped book parcels; she frowns with her hands on her hips, honestly annoyed but not cruel. Across the counter a man in his late 40s with glasses (the man in the sheet) stands startled and flustered, holding a parcel, eyes wide. Warm bookstore light, tense but slightly comedic.'),
 ('kamo_umbrella','가모가와의 봄비','drizzle','Dusk in spring on the stone bank of the Kamo River in Kyoto, a gentle spring rain beginning to fall, cherry petals on wet stones, lanterns of the riverside restaurants glowing. A woman in her early 40s with round glasses, wavy brown hair and a mustard cardigan (the woman in the sheet) holds a cheap clear vinyl umbrella over the head of the man sitting beside her, tilting it toward him so that her own shoulder gets wet. The man in his late 40s with glasses (the man in the sheet) looks up at her, stunned and moved. Far in the background on a bridge, the tiny silhouette of a young woman holding a sketchbook. Romantic and tender.'),
 ('dorm_two','둘만의 아침','motes','Morning in the same small Kyoto student dormitory room with tatami mats. Only two people: a 22-year-old girl with a bob haircut and yellow hairpin (the girl in the sheet) sits at the low table with her arms crossed like a gentle detective, looking at her father with worried kindness; her father in his late 40s with glasses (the man in the sheet) sits across from her looking down, sheepish and a little sad. Between them a bamboo kimbap mat and two rolls of slightly burst kimbap. Soft morning light through a paper window. Bittersweet and warm.'),
 ('parents_move','네 식구의 저녁','none','Moving day: the grandparents move into the small apartment with two earthenware jars; grandma fills the cupboard, grandpa pins a timetable on the fridge, the 7-year-old jumps with joy and the father carries a box.'),
 ('valley_trip','여섯 식구의 계곡','motes','A summer valley trip: the aunt braids the 9-year-old girl’s wet hair on a rock, the uncle splashes water, the father in dress shoes watches with tongs in hand, grandparents grill and slice watermelon.'),
 ('parents_leave','용달차','none','A late-February morning: a small truck with two jars, grandma hugging the crying 12-year-old, grandpa with glistening eyes, the father standing a step back with an open palm.'),
 ('aunt_shop','작은엄마와 백화점','none','A department store: the father waits on a bench staring at the ceiling while the aunt and the 13-year-old girl laugh together at a pastel girls’ shop.'),
 ('aunt_kimbap','새벽의 꽃 김밥','motes','Autumn dawn in the family kitchen: the aunt in a floral apron rolls flower-shaped and rabbit-face kimbap for the school picnic, the father holds a plate of his own burst kimbap, the 9-year-old girl peeks in from the doorway in pajamas.'),
 ('picnic_box','가을 소풍 도시락','leaf','School picnic under golden ginkgo trees: the girl opens a two-tier lunchbox of flower kimbap with one burst piece in the corner, classmates crowd around amazed.'),
 ('chilsun_sea','칠순의 바다','none','Grandpa’s 70th-birthday trip to the East Sea: the aunt and the 17-year-old girl talk on a breakwater with a sleeping toddler; the father pretends not to listen on a bench.'),
 ('side_dishes','격주 토요일','none','Saturday morning: the sleepy father opens the door to a tower of side-dish containers held by his sister-in-law; his brother carries a toddler on his shoulders.'),
]
# 대사에 맞춰 더한 장면(3D 그림만 있음, new_scenes.json: 키·이름·효과·프롬프트·원본 장면)
NEW += [tuple(n[:4]) for n in json.load(open('new_scenes.json'))]
# 나이별 장면은 이야기 순서에 맞게 끼워 넣습니다 (갤러리 순서)
order_after = dict(kitchen_hair='officekid', birthday='kitchen_hair', yard_hw='sports', graduation='beach', photos='graduation', yard_talk='door',
  kitchen_teen='artroom', kimjang='kitchen_teen', kitchen_lesson='desk', yard_bye='kitchen_lesson', kansai='signing', dorm='kansai', kamo_night='kamogawa')
newBG = {}
for k, v in BG.items(): newBG[k] = {kk: v[kk] for kk in ('name','img','fx','p')}
for k, n, f, p in NEW: newBG[k] = {'name': n, 'img': 'images/anim/bg_%s.jpg' % k, 'fx': f, 'p': p}
# 갤러리 순서: 이야기에 처음 등장하는 순서
S_src = open('S.gen.js').read()
S = json.loads(S_src[S_src.index('['):S_src.rindex(']')+1])
first = []
def walkbg(seq):
    for n in seq:
        if isinstance(n, dict) and 'bg' in n and n['bg'] not in first: first.append(n['bg'])
        if isinstance(n, dict) and 'c' in n:
            for o in n['c']: walkbg(o['r'])
        if isinstance(n, dict) and 'cnd' in n: walkbg(n['a']); walkbg(n['b'])
walkbg(S)
BGo = {k: newBG[k] for k in first}
# 표정 바뀐 그림(@=표정): 장면마다 쓰는 변형 목록을 붙입니다 (3D 애니메이션 그림만 있음)
import os
lastbg = None
for n in S:
    if isinstance(n, dict) and 'bg' in n: lastbg = n['bg']
    if isinstance(n, dict) and n.get('v'):
        assert any(os.path.exists(ROOT + 'images/anim/bg_%s_%s.%s' % (lastbg, n['v'], e)) for e in ('jpg', 'avif')), (lastbg, n['v'])
        BGo[lastbg].setdefault('v', [])
        if n['v'] not in BGo[lastbg]['v']: BGo[lastbg]['v'].append(n['v'])
# 대본에서 빠진 장면(연애 줄이기로 덜어 낸 장면)은 갤러리에서도 뺍니다
RETIRED = {'blackout', 'alley_dawn', 'reading', 'lobby', 'candle_kimbap', 'bakery'}
assert set(newBG) - set(BGo) == RETIRED, set(newBG) ^ set(BGo)
for k in RETIRED: newBG.pop(k)
SA = dict(C['SCENE_AUDIO'])
SA.update(kitchen_hair=['warm',''], birthday=['spring',''], yard_hw=['warm',''], graduation=['warm',''], photos=['farewell',''], yard_talk=['farewell',''],
  kitchen_teen=['warm',''], kimjang=['warm',''], kitchen_lesson=['warm',''], yard_bye=['farewell',''], kansai=['spring','airport'], dorm=['warm',''], kamo_night=['reveal',''], cooking=['rain',''], notice=['rain',''], songpyeon=['spring',''], k1_question=['rain',''], k1_lunch=['warm',''], hairpin=['warm',''], entrance=['spring',''], flu=['rain',''], songpyeon_prep=['warm',''], dishes=['warm',''], store=['rain',''], school_office=['rain',''], teen_fight=['rain',''], framed=['reveal',''], umbrella_teen=['farewell',''], hand_sketch=['farewell',''], ex_window=['rain',''], peephole=['warm',''], homecome=['warm',''], hangang=['farewell',''], bakery=['warm',''], alley_dawn=['reveal',''], reading=['warm','bell'], lobby=['warm','keys'], book_window=['rain',''], book_notice=['rain',''], hosp_room=['reveal',''], book_night=['reveal','bell'], ex_cafe=['rain',''], trio_call=['warm','ring'], pojang=['spring',''], campus=['reveal',''], dorm_kitchen=['farewell',''], chuseok=['warm',''], wed_call=['spring',''], exhibition=['spring',''], lonely=['rain',''])
for k in 'k1_lunch hairpin entrance officekid kitchen_hair sports birthday songpyeon_prep songpyeon dishes bike graduation'.split(): SA[k] = ['child', SA.get(k, ['',''])[1]]
for k in 'book reading lobby alley_dawn blackout trio_call pojang'.split(): SA[k] = ['jisoo', SA.get(k, ['',''])[1]]
for k in 'kansai dorm signing campus kamogawa kamo_night dorm_kitchen exhibition'.split(): SA[k] = ['kyoto', SA.get(k, ['',''])[1]]
# 'rain' 곡에는 빗소리가 섞여 있으므로 비 오는 장면에만 씁니다 (초등 조리실 등에서 빗소리가 나던 문제)
SA.update(k1_night=['rain',''], friend_visit=['child',''], rain_eaves=['rain',''], grad_party=['child',''], school_gate=['farewell',''], side_job=['farewell',''], mom_call=['farewell',''], scarf=['warm',''], candle_kimbap=['jisoo',''], dorm_wall=['kyoto',''])
SA.update(aunt_kimbap=['warm',''], picnic_box=['child',''])
SA.update(parents_move=['warm',''], valley_trip=['child',''], parents_leave=['farewell',''], aunt_shop=['warm',''], chilsun_sea=['warm',''], side_dishes=['warm',''])
SA.update(uniform=['farewell',''], backs100=['farewell',''], portfolio=['farewell',''], blind_date=['warm',''], allnighter=['warm',''], call_cry=['reveal',''], book_angry=['jisoo',''], kamo_umbrella=['kyoto',''], dorm_two=['kyoto',''])
SA.update(street=['farewell',''], door=['farewell',''], living=['warm',''], cooking=['farewell',''], notice=['farewell',''], store=['warm',''], school_office=['farewell',''], teen_fight=['farewell',''], ex_window=['farewell',''], book_window=['farewell',''], book_notice=['farewell',''], cafe=['farewell',''])
SA.update(k1_box=['warm',''], k1_late=['warm','keys'], lan_braid=['child',''], paper_board=['child',''], sports_eve=['child',''], art_award=['child',''],
  lunchbox_night=['warm',''], bday_bed=['child',''], bday_search=['child',''], coupon=['child',''], meeting_call=['farewell',''], gate_lanyard=['farewell',''],
  postit=['warm','keys'], freezer=['child',''], night_phone=['warm',''], vac_plan=['child',''], bus_home=['farewell',''], commute_call=['farewell',''],
  car_back=['warm',''], server_down=['farewell','keys'], ex_call=['farewell',''], brochure=['farewell',''], desk_postit=['farewell',''], hiragana_office=['warm','keys'],
  alley_sign=['jisoo',''], taxi_night=['farewell',''], taxi_mom=['warm',''], shirt_mirror=['warm',''], alley_run=['reveal',''], bestseller=['warm',''],
  menu_board=['warm',''], dorm_night_post=['kyoto',''], plane=['kyoto',''], plane_solo=['kyoto',''])
# 슬픈 장면이 모두 한 곡(farewell)에 몰려 있던 것을 넷으로 나눴습니다: 헤어짐 farewell, 문 앞 tender, 혼자 alone, 소동 comic
for k in 'door teen_fight framed yard_talk photos notice hand_sketch uniform umbrella_teen mom_call commute_call desk_postit homecome call'.split(): SA[k] = ['tender', SA.get(k, ['',''])[1]]
for k in 'street cafe living ex_call ex_window book_window book_notice lonely hangang side_job taxi_night ex_cafe blind_date shirt_mirror'.split(): SA[k] = ['alone', SA.get(k, ['',''])[1]]
for k in 'kitchen_hair lan_braid hiragana_office songpyeon_prep bday_search birthday side_dishes menu_board peephole scarf store officekid trio_call'.split(): SA[k] = ['comic', SA.get(k, ['',''])[1]]
# 2026-12: 교토 두 장이 한 곡(158줄)이던 것과, 평범한 아침이 모두 warm이던 것을 나눴습니다
SA['kamo_umbrella'] = ['river', '']
for k in 'dorm_wall dorm_kitchen kitchen_teen kitchen_lesson postit car_back'.split(): SA[k] = ['morning', SA.get(k, ['',''])[1]]
# 장소 소리(audio/amb_*.mp3): 장면마다 하나. 비 오는 장면은 브라우저가 합성한 빗소리만 씁니다
PLACE = {
  'sea': 'beach chilsun_sea',
  'river': 'valley_trip kamogawa kamo_night kamo_umbrella hangang',
  'summer': 'bike yard_hw',
  'night': 'yard_talk',
  'street': 'store alley_run busstop street taxi_night taxi_mom night_phone commute_call',
  'office': 'office officekid k1_late postit server_down hiragana_office allnighter meeting_call',
  'airport': 'airport kansai',
  'kitchen': 'kitchen_hair k1_box lunchbox_night kitchen_teen kitchen_lesson dorm_kitchen aunt_kimbap songpyeon_prep friend_visit',
  'school': 'sports entrance songpyeon cooking school_gate gate_lanyard graduation',
  'cafe': 'cafe ex_cafe signing exhibition blind_date bestseller',
  'car': 'car_back bus_home',
  'wind': 'lonely hill',
  'pojang': 'pojang',
  'ward': 'hospital hosp_room',
  'shop': 'book book_night book_notice trio_call',
  'garden': 'yard yard_bye wed wed_call chuseok picnic_box campus kimjang',
  'room': 'living side_job notice freezer mom_call scarf desk door',
}
for p, ks in PLACE.items():
    for k in ks.split():
        assert k in SA, k
        SA[k] = [SA[k][0], SA[k][1], p]
# 실내 장면: 그림의 창밖에 이미 비·눈이 그려져 있으므로 빗줄기를 화면에 덧그리지 않고, 소리만 창문 너머처럼 작게 냅니다
INDOOR = 'k1_night k1_question flu homecome ex_cafe kitchen lonely_fridge lonely_wallet'.split()
from focus import FOC
PLAN = [r for r in C['PLAN'] if r[0] not in ('L','M','N','O')] + [['J','몰입형 화면과 표정','done','성장 단계별 배경 13장, 인물 10명분 표정 시트(8종씩 80개)를 VARCO로 만들었습니다. 대사마다 표정이 바뀌고, 조작은 톱니 버튼 하나로 모았습니다. 장면 전환, 켄 번스, 날씨 입자, 장 카드, 문자·책 연출, 엔딩 크레딧을 넣었습니다.']] + [['K','엄마가 없어 불편했던 일','done','3장에 학부모 참여 수업 사건(봄의 조리실, 구겨진 가정통신문, 가을의 송편 수업)을 넣고, 15장 딸의 책과 18장 추석 장면에서 다시 떠오르게 했습니다. 장면 그림 3장 추가.']] + [
 ['L','대본 다듬기','done','7·8장 합격 장면 중복과 학비 설명의 모순을 고치고, 나이·햇수 표기를 맞췄습니다. 2·3장 순서를 학년 순으로 다시 엮고 3장 제목을 ‘어머님들께서는’으로 바꿨습니다. 면접 답변은 17장 교수의 연구실에서 밝혀지고, 9장 세 번째 만남(은정)과 15장 전처와의 마지막 만남을 장면으로 새로 썼습니다. 이름 없이 따옴표로만 있던 대사 14곳에 이름표를 달고, 선택지마다 정우의 속마음 질문을 붙였습니다.'],
 ['M','고른 갈래에 따른 엔딩 넷','done','선택지에 ‘지수에게 낸 용기’와 ‘서윤에게 솔직했던 순간’을 기록합니다. 가모가와에서 고백했는지, 용기가 쌓였는지, 딸에게 솔직했는지에 따라 A 우리 가족, B 두 사람의 봄, C 우리 둘, D 착한 아저씨로 갈라집니다. 17·18장 일부가 갈래마다 다르게 흐르고, 찾은 엔딩은 갤러리에 모입니다. 아직 지나지 않은 장은 장 이동에서 잠겨 있습니다.'],
 ['N','대사에 맞는 장면 그림 34장','done','대사와 동떨어진 배경이 나오던 곳마다 그 순간을 그린 장면을 VARCO로 새로 만들고(1,800포인트), 선택지에 따라 그림이 바뀌는 곳도 넣었습니다. 서윤 10세·18세 표정 시트를 더해 나이별 얼굴이 여섯 단계가 되었습니다.'],
 ['O','계절 연출','done','가을 장면에는 바람에 뒤집히며 떨어지는 낙엽, 겨울비 장면에는 빗줄기와 녹은 눈이 섞인 진눈깨비, 태풍 밤에는 번개와 천둥, 비에는 바닥에 튀는 물방울을 넣었습니다. 빗소리는 브라우저에서 직접 합성하고, 배경음은 장면이 바뀔 때 겹쳐 넘어갑니다.']]
PLAN.append(['P','영어·일본어 번역','done','대사·선택지 2,350줄과 화면 문구, 장면 이름, 엔딩 문구를 영어와 일본어로 옮겼습니다. 타이틀 아래나 설정(게임 중 톱니)에서 한국어·English·日本語를 고르면 보던 자리 그대로 바뀌고, 처음에는 브라우저 언어를 따릅니다. 번역문은 i18n/en.js·ja.js로 따로 두어 고를 때만 불러오고, 글꼴은 영어는 손글씨체 Caveat, 일본어는 고딕체 Noto Sans JP로 바꿉니다. 제작 자료 화면은 한국어로 둡니다.'])
PLAN.append(['Q','그림풍 전환','done','장면 74장과 표정 시트 12장(96컷)을 원본 그대로의 구도에서 3D 애니메이션풍으로 다시 그렸습니다(VARCO EditImage). 기본은 3D 애니메이션이고, 설정의 그림 항목에서 처음 그린 일러스트로 바로 바꿀 수 있습니다. 3D 그림은 images/anim/, 일러스트는 images/에 그대로 있고, GitHub의 backup/art-illust 브랜치에도 백업했습니다.'])
PLAN.append(['R','빗소리와 장면 그림 바로잡기','done','빗소리가 섞인 배경음 ‘비 오는 부엌’을 실제로 비가 오는 장면에만 쓰도록 바꿔, 초등 조리실처럼 비가 오지 않는 장면에서 빗소리가 나던 문제를 고쳤습니다. 대사와 그림이 어긋나던 열 곳에 3D 영화풍 장면을 새로 그렸습니다(밤 열한 시의 부엌, 친구가 온 날, 민박집 처마 밑, 이인분 상, 닫힌 교문, 주말의 외주, 십 년 만의 전화, 꺼진 텔레비전, 촛불과 김밥, 그림으로 가득한 벽). 비 예보만 있던 카페와 촛불 켠 책방의 두 번째 밤에서는 빗줄기를 걷고, 가모가와의 봄비에는 빗방울을 더했습니다.'])
PLAN.append(['S','표정과 장면 다시 맞추기','done','표정을 8종에서 16종으로 늘렸습니다(걱정, 눈물 고인 미소, 진지, 지침, 삐침, 장난, 머뭇, 당황). 인물 12명 모두 새 표정 시트를 그렸고, 대사 1,087줄의 표정을 한 줄씩 읽고 직접 지정했습니다. 장면도 아홉 장을 더 그렸습니다(교복 가게, 백 장의 등, 스무 장 고르기, 첫 번째 소개팅, 닷새째 새벽, 내가 매일 골랐어, 아무거나, 가모가와의 봄비, 둘만의 아침). 3장 첫머리 민호와의 대화는 회사 장면으로 옮겼습니다.'])
PLAN.append(['T','연애는 덜고 가족은 더하기','done','지수와의 연애 장면(태풍 밤, 새벽 골목, 낭독회와 회사 로비, 버스 세 대, 촛불 김밥)과 소개팅·단팥빵을 덜어 내고, ‘목요일의 사람’ 장을 없애 전 17장으로 줄였습니다. 대신 가족 장면을 넣었습니다. 서윤이를 돌보려 서울로 올라와 육 년을 함께 산 부모님, 여섯 식구의 계곡 여행과 아버지 칠순의 바다 여행, 동생 정민과 보건 선생님인 제수씨 혜린(서윤이의 작은엄마)이 첫 생리 뒤 쇼핑을 데려가고, 출국 날 파우치를 챙기고, 빈집에 격주로 반찬을 들고 오는 장면입니다. 새 인물 둘의 표정 16종과 장면 여섯 장을 그렸고, 지수와의 갈래 기준(용기 5 이상)도 줄어든 장면에 맞췄습니다.'])
PLAN.append(['U','대사를 따라가는 컷','done','한 장면 그림으로 긴 대화가 이어지던 곳(운동회 달리기 등 75곳)을 컷으로 나눴습니다. 같은 장소의 다른 컷 115장(@+컷)과 대사에 맞는 새 장면 34장을 VARCO EditImage로 원본 장면과 인물 시트를 참고해 그렸습니다(다시 그린 7장 포함 7,800포인트). 운동회는 전날 밤 → 출발선 → 달리기 → 결승선 → 그림 대회 상장 순서로 바뀝니다.'])
PLAN.append(['V','3D 그림풍으로 통일','done','설정의 ‘그림’(3D 애니메이션/일러스트 고르기)을 없애고 장면과 표정을 모두 3D 그림으로만 보여 줍니다. 쓰지 않게 된 일러스트 장면 69장과 표정 224개(12MB)를 지웠습니다. 일러스트 원본은 backup/art-illust 브랜치에 남아 있습니다. 회의 중 전화·포스트잇 장면은 30대 아빠 모습으로 다시 그렸습니다.'])
PLAN.append(['W','itch.io 출시 준비','done','손잡이가 두 개인 사무실 컵 5장, 아빠가 뒤에서 치는데 화면이 앞을 보던 노트북 5장, 실제 에너지 음료 로고가 보이던 7장을 고쳤습니다(바뀐 부분만 원본에 붙여 넣음). 엔딩 크레딧에 생성형 AI(VARCO)와 ElevenLabs 표기를 넣고, itch.io용 압축파일·커버·영어 스크린샷·페이지 문구를 만들었습니다.'])
SP = C['SP'] + [['서윤 10세 표정 시트','10-year-old Korean girl, short bob haircut with a small yellow hairpin, bright round eyes, pale yellow hooded sweatshirt (8 expressions, references: 7세·15세)'],['서윤 18세 표정 시트','18-year-old Korean girl, high school senior, short bob haircut with a small yellow hairpin, navy school blazer with a loosened ribbon tie, a pencil behind one ear (8 expressions, references: 15세·20세)'],['표정 시트 (공통 틀)', 'Character expression sheet for a visual novel. The same character drawn 8 times in a grid of 4 columns and 2 rows, head-and-shoulders, identical outfit and lighting; top row: neutral, gentle smile, big laugh, sad; bottom row: crying, surprised, angry, embarrassed with red ears. No text, solid green background. + 인물 묘사']]
J = lambda x: json.dumps(x, ensure_ascii=False)
import glob, os
I18N = json.load(open('i18n/ui.json'))
os.makedirs(ROOT + 'i18n', exist_ok=True)
for lang in ('en', 'ja'):
    T = {}
    for f in sorted(glob.glob('i18n/%s/ch*.txt' % lang)):
        for ln in open(f, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if ln: i, tx = ln.split('|', 1); T[int(i)] = tx
    arr = [T[i] for i in range(len(T))]
    open(ROOT + 'i18n/%s.js' % lang, 'w', encoding='utf-8').write('(window.I18N_T = window.I18N_T || {}).%s = %s;\n' % (lang, J(arr)))
SFX = dict(C['SFX'])
for k, n in dict(door='방문 닫히는 소리', slam='문이 쾅 닫히는 소리', pencil='연필 소리', chop='도마 소리', umbrella='우산 펴는 소리', tea='보리차 따르는 소리',
                 crumple='종이 구기는 소리', clap='박수', beat='심장 소리', pistol='출발 총소리', knock='노크 소리',
                 dish='접시 내려놓는 소리', paper='종이 펼치는 소리', water='설거지하는 물소리', tape='포장 테이프 뜯는 소리', splash='물에 돌 떨어지는 소리', bus='버스 떠나는 소리', peel='과일 깎는 소리', wave='파도 한 번', velcro='보호대 찍찍이', buzz='휴대폰 진동').items():
    SFX[k] = {'name': n, 'file': 'audio/%s.mp3' % k}
BGM = dict(C['BGM'])
BGM['child'] = {'name': '작은 손', 'file': 'audio/child.mp3', 'use': '1~5장 어린 시절의 일상', 'p': 'playful and tender music box, ukulele and soft felt piano with light pizzicato strings, childhood memories of a single father raising a little daughter, warm, a little clumsy, gently funny, 90 bpm, instrumental, seamless loop, 90 seconds'}
BGM['jisoo'] = {'name': '책방 쉼표', 'file': 'audio/jisoo.mp3', 'use': '11~16장 책방과 지수', 'p': 'intimate soft jazz trio with brushed drums, warm upright bass and gentle piano, a tiny cozy bookstore on a rainy evening with barley tea, quietly romantic, shy and hopeful, 78 bpm, instrumental, seamless loop, 90 seconds'}
BGM['kyoto'] = {'name': '가모가와의 봄', 'file': 'audio/kyoto.mp3', 'use': '16~18장 교토, 엔딩 C', 'p': 'gentle koto and soft piano with light strings and a faint shakuhachi, spring evening by the Kamo river in Kyoto with falling cherry blossoms, nostalgic, tender reunion of a father and daughter, 72 bpm, instrumental, seamless loop, 90 seconds'}
BGM['tender'] = {'name': '문 앞에서', 'file': 'audio/tender.mp3', 'use': '사춘기의 닫힌 문, 말을 고르는 장면', 'p': 'hesitant and tender, sparse warm electric piano with muted nylon guitar, a father outside a closed bedroom door, 70 bpm, instrumental (VARCO Sound)'}
BGM['alone'] = {'name': '일 인분', 'file': 'audio/alone.mp3', 'use': '빈집과 거절, 혼자 남은 저녁', 'p': 'lonely quiet solo felt piano with a single soft cello line, a middle-aged man alone at night, 60 bpm, instrumental (VARCO Sound)'}
BGM['comic'] = {'name': '랜선 세 가닥', 'file': 'audio/comic.mp3', 'use': '서툰 아빠의 소동', 'p': 'light slice-of-life pizzicato strings, clarinet, small ukulele, a clumsy dad in the morning, 104 bpm, instrumental (VARCO Sound)'}
BGM['river'] = {'name': '한 뼘', 'file': 'audio/river.mp3', 'use': '가모가와 강변, 말할지 말지', 'p': 'intimate evening by a river, warm nylon guitar arpeggio and soft felt piano, a shy middle-aged man about to confess, gentle upright bass, 66 bpm, instrumental (VARCO Sound)'}
BGM['morning'] = {'name': '이인분 아침', 'file': 'audio/morning.mp3', 'use': '서로 놀리는 아침 식탁', 'p': 'cozy everyday kitchen morning theme, soft acoustic guitar, light glockenspiel, mellow electric piano, father and teenage daughter teasing each other, 88 bpm, instrumental (VARCO Sound)'}
# 곡마다 녹음 크기가 달라(-14 ~ -21 LUFS) 같은 크기로 들리게 맞추는 값
for k, g in dict(rain=1, warm=.55, farewell=.6, reveal=.62, spring=.6, child=.9, jisoo=.78, kyoto=.7, tender=.9, alone=.8, comic=.92, river=.76, morning=.74).items(): BGM[k]['g'] = g
CAST = C['CAST'] + [['한정민·이혜린', '정우의 동생 부부', '동생 정민과 보건 선생님인 제수씨 혜린. 서윤이의 작은아빠, 작은엄마. 아빠가 해 줄 수 없는 일을 맡아 준다.'], ['은정', '빈집의 세 번째 만남', '석 달을 만난 사람. 정우에게 딸 말고 당신이 좋아하는 게 뭐냐고 처음 물었다.'], ['민경', '서윤의 엄마', '정우의 전처. 서윤의 책을 읽고 십사 년 만에 정우를 찾아와 사과한다.']]
CHAPTERS = [list(c) for c in C['CHAPTERS']]
CHAPTERS[1] = ['꼴찌 아빠', '초등학교 1~3학년. 입학식, 토요일 출근, 랜선 머리 땋기, 가족 신문, ‘아빠 (2인분)’, 운동회 꼴찌, 풍선 오십 개의 생일, 진눈깨비 내리던 독감의 밤.']
CHAPTERS[2] = ['어머님들께서는', '4~5학년. 학부모 참여 수업, 구겨진 가정통신문, 목욕탕, 할머니의 꽃무늬 앞치마와 송편, 친구의 질문.']
CHAPTERS[6] = ['마지막 겨울', '수험의 겨울. 히라가나 냉장고, 포트폴리오, 문구멍 너머의 목도리, 김장, 끝내 비밀로 남은 면접 답변.']
CHAPTERS[8] = ['빈집', '혼자 남은 일 년. 세 번의 만남과 거절, 한강과 단팥빵, 그리고 비 오는 밤.']
CHAPTERS[14] = ['책에 없는 이야기', '진눈깨비 속 전처와의 마지막 만남, 반쯤 열린 문, 삼자 통화, 어묵과 첫눈, 봄의 약속.']
CHAPTERS[15] = ['가모가와', '교토. 재회, 사인회, 강변에서 말할지 말지.']
CHAPTERS[16] = ['교토의 닷새', '교수의 연구실에서 밝혀진 면접 답변, 서로에게 숨긴 일요일들, 게이트 앞.']
CHAPTERS[17] = ['우리 가족', '게임 출시, 그리고 고른 길에 따라 갈라지는 네 개의 엔딩.']
CHAPTERS[0] = ['옆구리 터진 김밥', '일곱 살. 이혼 직후의 집, 첫 김밥, 서울로 올라오기를 자처한 부모님, 노란 머리핀, 아빠 손 그림.']
CHAPTERS[1] = ['꼴찌 아빠', '초등학교 1~3학년. 네 식구의 식탁, 토요일 출근, 랜선 머리 땋기, ‘아빠 (2인분)’, 여섯 식구의 계곡 여행과 작은엄마, 운동회 꼴찌, 독감의 밤.']
CHAPTERS[3] = ['열세 살의 여름', '육 학년. 시골집 자전거, 둘만의 바다 여행, 졸업식의 이인분 상, 육 년 만에 시골로 돌아가신 부모님.']
CHAPTERS[4] = ['닫힌 문', '중학교. 사춘기, 문 앞의 과일 접시, 작은엄마와의 첫 쇼핑, 싸움과 화해, 우산 하나.']
CHAPTERS[5] = ['백 장의 등', '고등학교. 입시와 주말 외주, 전처의 연락, 아버지 칠순의 바다 여행, 백업 폴더와 등 백 장.']
CHAPTERS[7] = ['간사이행 7시 40분', '합격과 출국. 김밥 수업, 작은엄마의 꽃무늬 파우치, 공항, 불 켜 둔 빈방.']
CHAPTERS[8] = ['빈집', '혼자 남은 일 년. 격주 토요일의 반찬통, 짧게 끝난 만남들, 비 오는 밤.']
CHAPTERS[10] = ['자꾸 마주치는 사람', '응급실의 율무차, 할머니의 깁스, 바다 건너 새끼손가락 약속.']
del CHAPTERS[11]
# 2장이 다른 장의 두 배로 길어서 둘로 나눴습니다 (17장 → 18장)
CHAPTERS[1] = ['아빠 (2인분)', '초등학교 1~3학년. 네 식구의 식탁, 토요일 출근, 랜선 머리 땋기, 숙제 종이의 두 칸, 여섯 식구의 계곡 여행과 작은엄마.']
CHAPTERS.insert(2, ['꼴찌 아빠', '삼 학년 가을부터 겨울. 구두를 신고 뛴 운동회, 풍선 오십 개의 생일, 진눈깨비 내리던 독감의 밤.'])
# 그림 파일: AVIF로 바꾼 장면(원래 JPG 경로로 적음)과, 일러스트 없이 3D로만 있는 장면
IMGD = ROOT
AVS = sorted('images/anim/' + f[:-5] + '.jpg' for f in os.listdir(IMGD + 'images/anim/') if f.endswith('.avif'))
for v in BGo.values(): v['img'] = v['img'].replace('images/anim/', 'images/').replace('images/', 'images/anim/')
for k in BGo:
    assert any(os.path.exists(IMGD + 'images/anim/bg_%s.%s' % (k, e)) for e in ('jpg', 'avif')), k
def noP(v):
    return {a: b for a, b in v.items() if a != 'p'}

data = '\n'.join([
 '// 장면: img 그림, fx 입자 효과(rain snow petal leaf motes firefly star confetti none). 생성 프롬프트(p)는 cur_consts.json에만 두고 게임에는 넣지 않습니다.',
 'const BG = {\n' + ',\n'.join('  %s:%s' % (k, J(noP(v))) for k, v in BGo.items()) + '\n};',
 S_src.strip(),
 'const CHAPTERS = %s;' % J(CHAPTERS),
 'const FOC = %s;' % J(FOC), 'const INDOOR = new Set(%s);' % J(INDOOR), 'const BGM = %s;' % J({k: noP(v) for k, v in BGM.items()}), 'const SFX = %s;' % J({k: noP(v) for k, v in SFX.items()}),
 '// 그림 파일: AVS는 AVIF로 줄인 장면 그림(원래 JPG 경로로 적음). AVIF를 못 여는 브라우저는 OLD(마지막 JPG 판)에서 같은 그림을 받습니다.',
 'const AVS = new Set(%s);' % J(AVS),
 'const OLD = "https://raw.githubusercontent.com/kosj/novel-farther/d6e325e/";',
 'const SCENE_AUDIO = %s;' % J({k: v for k, v in SA.items() if k in BGo}),
 '// 언어: UI 문구·이름·장면 이름은 여기, 대사 번역은 i18n/en.js, i18n/ja.js (처음 고를 때 불러옴)',
 'const I18N = %s;' % J(I18N),
 '// 얼굴: 장 번호에 따라 나이별 표정 세트(images/anim/face_세트_표정.webp)를 고릅니다.',
 'const FACE = {',
 '  "정우": ch => ch<=5 ? "jw30" : "jw40",',
 '  "서윤": ch => ch<=3 ? "sy7" : ch===4 ? "sy10" : ch===5 ? "sy12" : ch===6 ? "sy15" : ch<=8 ? "sy18" : "sy20",',
 '  "지수": () => "jisoo", "어머니": () => "mom", "아버지": () => "dad", "박민호": () => "minho", "정민": () => "jm", "혜린": () => "hr",',
 '};',
])
# 제작 자료 화면(기획서·대본·프롬프트)은 2026-12-04에 게임에서 뺐습니다. 원본은 cur_docs.js, cur_plan.html, cur_prom.html에 남아 있습니다.
t = open('tpl2.html').read()
out = t.replace('/*DATA*/', data)
open(ROOT + 'index.html', 'w').write(out)
open(CHECK_JS, 'w').write(out.split('<script>')[1].split('</script>')[0])
print(len(out), 'bg', len(BGo))
