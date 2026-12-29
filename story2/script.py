"""NOOM: the story as data. Screen text is English, at most 3 lines of 30 characters from CH; ru is the translation, line by line.
key    scene name                     pic   picture in scenes.pkl (n = number on the sheet)
when   where the game shows it        pal   palette set, only for the shared picture 'gate'
fx     flash:N  N white blinks at the start   shake:N  frames of screen shake     zoom   push in: start 8 px lower, ease up
       red      red tint while the text types blood    red curtain on exit        cut    no fade in, hard cut
anim   frames per phase, 0 = still; mode loop | once | rand (long hold on phase 0, short visits to the others)
music  adrenaline | dread | grief | rage | hope | cut (silence, effects only)"""
import os, sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools'))
MOODS=('adrenaline','dread','grief','rage','hope','cut'); FX=('flash','shake','zoom','red','blood','cut'); SCENES=[]
def s(key,pic,when,text,ru,music,fx=(),anim=0,mode='loop',**k): SCENES.append(dict(n=len(SCENES)+1,key=key,pic=pic,when=when,text=text,ru=ru,music=music,fx=list(fx),anim=anim,mode=mode,**k))
# ---- prologue
s('p1','ostrog','intro',['TITAN. PRISON OSTROG.','SEVEN YEARS AGO','I SHUT A DOOR HERE.'],['Титан. Тюрьма «Острог».','Семь лет назад','я закрыл здесь дверь.'],'dread',['zoom'],30)
s('p2','hands','intro',['TWENTY-THREE WERE BEHIND IT.','MY SQUAD. MY BROTHER ILYA.','IT KEPT TWO OF MY FINGERS.'],['За ней осталось двадцать три.','Моё отделение. Мой брат Илья.','Мне она отрубила два пальца.'],'rage',['cut','flash:2','shake:30','blood'],10)
s('p3','krechet','intro',['TODAY OSTROG CALLED AGAIN.','A GIRL. SHE GAVE HER NAME.','VERA. ILYA HAS A DAUGHTER.'],['Сегодня «Острог» снова вышел на связь.','Девушка. Назвала имя.','Вера. У Ильи есть дочь.'],'grief',['zoom'],24)
s('p4','oath','intro',['SERGEANT MATVEY KRECHET.','THREE FINGERS, SLOW TRIGGER.','I DO NOT MISS.'],['Старшина Матвей Кречет.','Три пальца. Стреляю медленно.','Не промахиваюсь.'],'adrenaline',['flash:1'],40,'rand')
# ---- 1 OSTROG
s('g1','gate','L1 after part 1',['CELL BLOCK SEALED.','GO OVER THE WALL.'],['Блок камер запечатан.','Иди через стену.'],'cut',['shake:8'],16,pal='01')
s('b1','gaoler','L1 before the boss',['MAJOR SABUROV RAN THIS PLACE.','HE GAVE ME THE ORDER.','HE STILL COUNTS HEADS.'],['Здесь командовал майор Сабуров.','Приказ закрыть дверь отдал он.','Он до сих пор считает по головам.'],'dread',['zoom','shake:20'],14,'rand')
s('m1','keys','L1 to L2',['HIS KEYS OPEN EVERY DOOR','BUT ONE. DOOR NINE.','THE ONE I SHUT.'],['Его ключи открывают все двери,','кроме одной. Девятой.','Той, что закрыл я.'],'grief',['blood'],20)
s('m2','vera','L1 to L2',['VERA: IS THAT YOU, UNCLE?','DO NOT ANSWER THE RADIO.','DAD IS ON IT.'],['Вера: дядя, это ты?','Не отвечай по рации.','Там папа.'],'dread',['flash:1'],50,'rand')
# ---- 2 FURNACES
s('g2','gate','L2 after part 1',['THE BELTS STILL RUN.','DO NOT ASK WHAT THEY CARRY.'],['Ленты ещё ходят.','Не спрашивай, что на них.'],'cut',['shake:8'],16,pal='02')
s('b2','furnace','L2 before the boss',['ZHILA. MY MACHINE GUNNER.','HE KEPT THE OTHERS WARM.','HE BURNED WHAT THERE WAS.'],['Жила. Мой пулемётчик.','Он не дал остальным замёрзнуть.','Жёг то, что было.'],'rage',['flash:2','shake:24','red'],8)
s('m3','eleven','L2 to L3',['HE HELD IT OPEN WITH HIS ARMS.','ELEVEN SECONDS. FOR ME.','I WALKED OUT.'],['Он держал её руками.','Одиннадцать секунд. Ради меня.','Я вышел.'],'grief',['cut','flash:1','blood'],18)
s('m4','quarry','L2 to L3',['THE QUARRY. SHE IS BELOW.','THE DRILL HAS NO CREW.','SOMEONE PULLS IT FROM UNDER.'],['Карьер. Она внизу.','У бура нет бригады.','Его тянут снизу.'],'adrenaline',['zoom'],6)
# ---- 3 QUARRY
s('g3','gate','L3 after part 1',['MIND THE DRILL.','IT MINDS YOU.'],['Следи за буром.','Он за тобой следит.'],'cut',['shake:16'],16,pal='03')
s('b3','king','L3 before the boss',['CAPTAIN ROGOV: SERGEANT.','WE KNOCKED FOR 19 DAYS.','THEN SOMETHING KNOCKED BACK.'],['Капитан Рогов: старшина.','Мы стучали девятнадцать дней.','Потом нам постучали в ответ.'],'rage',['flash:3','shake:30'],12,'rand')
s('m5','truth','L3 to L4',['VERA: NINETEEN DAYS!','YOU SAT BY THAT DOOR.','YOU HEARD THEM. YOU LEFT.'],['Вера: девятнадцать дней!','Ты сидел у той двери.','Ты их слышал. И ушёл.'],'cut',['cut','shake:10'])
s('m6','shaft','L3 to L4',['SHE SHUT THE HATCH ON ME.','I DID NOT SHOUT.','I KNOW WHAT IT IS WORTH.'],['Она закрыла надо мной люк.','Я не кричал.','Я знаю, чего это стоит.'],'grief',['zoom'],5)
# ---- 4 THROAT
s('g4','gate','L4 after part 1',['THIS DOOR IS WARM.','IT BREATHES IN.'],['Эта дверь тёплая.','Она вдыхает.'],'cut',['shake:8'],16,pal='04')
s('b4','choir','L4 before the boss',['MY SQUAD. ALL IN ONE THROAT.','THEY SAY MY NAME','THE WAY I USED TO CALL THEIRS.'],['Моё отделение. Одна глотка на всех.','Они зовут меня по имени,','как я когда-то звал их.'],'dread',['zoom','red'],20)
s('m7','carry','L4 to L5',['IT HAD HER. I CUT HER OUT.','YES, I HEARD THEM KNOCK.','I WAS AFRAID. THAT IS ALL.'],['Оно её держало. Я вырезал.','Да, я слышал, как они стучат.','Я боялся. Вот и всё.'],'hope',['blood'],22)
s('m8','yard','L4 to L5',['UNDER THE ICE: OUR OWN YARD.','ILYA REMEMBERED IT FOR THEM.','DOOR NINE IS IN THE MIDDLE.'],['Подо льдом наш двор.','Илья вспомнил его для них.','Посреди двора девятая дверь.'],'grief',['zoom'],24)
# ---- 5 HOME
s('g5','gate','L5 after part 1',['THREE KNOCKS.','THAT WAS OUR SIGNAL.'],['Три удара.','Это был наш знак.'],'cut',['shake:8'],16,pal='05')
s('b5','ilya','L5 before the boss',['ILYA: YOU GOT OLD, MATVEY.','OPEN IT WIDE THIS TIME.','WE ALL WANT TO GO HOME.'],['Илья: постарел ты, Матвей.','На этот раз открой настежь.','Мы все хотим домой.'],'dread',['zoom'],36,'rand')
# ---- finale
s('e1','brothers','finale',['FOR A SECOND IT WAS HIM.','HE SAID: NOW. PLEASE.','I DO NOT MISS.'],['На секунду это был он.','Сказал: давай. Прошу.','Я не промахиваюсь.'],'grief',['zoom'],70,'once')
s('e2','lastdoor','finale',['DOOR NINE SHUTS FROM INSIDE.','RUN, VERA.','I WILL HOLD ELEVEN SECONDS.'],['Девятая закрывается изнутри.','Беги, Вера.','Одиннадцать секунд я продержу.'],'hope',['shake:20'],14)
s('e3','ascent','finale',['TITAN BROKE LIKE A PLATE.','ONE SHIP GOT OUT.','ONE SEAT WAS EMPTY.'],['Титан треснул, как тарелка.','Ушёл один корабль.','Одно место было пустым.'],'adrenaline',['flash:3','shake:40'],9)
s('e4','knock','finale',['NINE DAYS OUT. DEAD CHANNEL.','THREE KNOCKS.','VERA KNOCKED BACK.'],['Девятый день пути. Пустой эфир.','Три удара.','Вера постучала в ответ.'],'cut',['zoom'],30,'rand')
s('dead','dead','death',['KRECHET IS SILENT.','SOMETHING IS LEARNING','HIS VOICE. PRESS START.'],['Кречет молчит.','Кто-то учит его голос.','Нажми START.'],'dread',['cut','blood'],26)
SEQS=dict(intro=['p1','p2','p3','p4'],end=['e1','e2','e3','e4'],dead=['dead'],**{f'gate{i}':[f'g{i}'] for i in range(1,6)},**{f'boss{i}':[f'b{i}'] for i in range(1,6)},after1=['m1','m2'],after2=['m3','m4'],after3=['m5','m6'],after4=['m7','m8'])
def check():
    from gfx import CH
    keys=[c['key'] for c in SCENES];assert len(set(keys))==len(keys)==sum(map(len,SEQS.values())) and {k for v in SEQS.values() for k in v}==set(keys)
    for c in SCENES:
        assert 1<=len(c['text'])<=3 and len(c['ru'])==len(c['text']),c['key'];assert c['music'] in MOODS and c['mode'] in('loop','once','rand'),c['key'];assert all(f.split(':')[0] in FX for f in c['fx']),c['key']
        for l in c['text']: assert len(l)<=30 and all(ch in CH for ch in l),(c['key'],l,len(l))
check()
if __name__=='__main__':
    for c in SCENES: print(c['n'],c['key'],c['pic'],c['music'],'|',' / '.join(c['text']),'|',' / '.join(c['ru']))
