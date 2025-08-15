
define e = Character("El Sibon", color="#0bff2c", image="sibon")
define n = Character("Niva", color="#aed709", image="niva")
define f = Character("[player_name]", color="#20b6d4", image="player")
define s = Character("La Tunda", color="#ba08ce", image="siren")
define i = Character("Niva", color="#ba08ce", image="siren")
define u = Character("???")
define h = Character("Hunter")
define libre_font = "fonts/LibreBaskerville-Regular.ttf" 
default player_name = "Player"
image bg NEWS1= im.Scale("images/news1.png", 1920, 1080)
image bg NEWS2= im.Scale("images/news2.png", 1920, 1080)
image bg city1= im.Scale("images/city1.png", 1920, 1080)
image bg city2= im.Scale("images/city2.png", 1920, 1080)
image bg city3= im.Scale("images/city3.png", 1920, 1080)
image bg city5= im.Scale("images/city5.png", 1920, 1080)
image bg city6= im.Scale("images/city6.png", 1920, 1080)
image bg city7= im.Scale("images/city7.png", 1920, 1080)
image bg city8= im.Scale("images/city8.png", 1920, 1080)
image bg front= im.Scale("images/front.png", 1920, 1080)
image bg back= im.Scale("images/room.png", 1920, 1080)
image bg door1= im.Scale("images/door1.png", 1920, 1080)
image bg door2= im.Scale("images/door2.png", 1920, 1080)
image bg creep= im.Scale("images/CREEP.png", 1920, 1080)
image bg staircase= im.Scale("images/staircase to f1.png", 1920, 1080)

image sibon_true= im.Scale("images/sibon_true.png", 1200, 1000)
image bg really= im.Scale("images/really.png", 1920, 1080)
image bg room= im.Scale("images/room.avif", 1920, 1080)
image bg manorwalls= im.Scale("images/Manor walls.png", 1920,1080)
image key= im.Scale("images/keyhole1.png", 1920, 1080)
image sibon torso= im.Scale("images/sibon.png", 1500, 1580)
image niva blind= glitch("image/niva blindfolded.png")
image niva= "images/niva.png"
image player= "images/player.png"
image side player mask = "images/side player mask.png"
image bg blank= im.Scale("images/blanknews.png", 1920, 1080)
image glitch_animation = Animation(
    im.Scale("city3.png", 1920, 1080), 0.15,
    im.Scale("city4.png", 1920, 1080), 0.15,
    im.Scale("CREEP.png", 1920, 1080), 0.15,
    im.Scale("really.png", 1920, 1080), 0.15,
    im.Scale("CREEP.png", 1920, 1080), 0.15,
    im.Scale("city5.png", 1920, 1080), 0.15,
    im.Scale("really.png", 1920, 1080), 0.15,
    im.Scale("city4.png", 1920, 1080), 0.15,
    im.Scale("city5.png", 1920, 1080), 0.15
)
image glitch_animation2 = Animation(
    glitch("city3"), 0.15,
    glitch("city4"), 0.15,
    glitch("creep"), 0.15,
    glitch("really"), 0.15,
    glitch("creep"), 0.15,
    glitch("city5"), 0.15,
    glitch("really"), 0.15,
    glitch("city4"), 0.15,
    glitch("city5"), 0.15
)

image talking_animation = Animation(
    "niva.png", 0.15,
    "niva_talking.png", 0.15,
    "niva.png", 0.15,
    "niva_talking.png", 0.15
)
image clock_animation = Animation(
    im.Scale("clock1.png", 228, 540), 1,
    im.Scale("clock2.png", 228, 540), 1,
    im.Scale("clock3.png", 228, 540), 1,
    im.Scale("clock2.png", 228, 540), 1
)


image title_animation = Animation(
    im.Scale("brown.png", 1920, 1080), 0.15,
    im.Scale("blue.png", 1920, 1080), 0.15,
    im.Scale("black.png", 1920, 1080), 0.15,
    im.Scale("grey.png", 1920, 1080), 0.15,
    im.Scale("yellow.png", 1920, 1080), 0.15,
    im.Scale("brown.png", 1920, 1080), 0.15,
    im.Scale("blue.png", 1920, 1080), 0.15,
    im.Scale("black.png", 1920, 1080), 0.15,
    im.Scale("pink.png", 1920, 1080), 999.0
)
image act1_animation = Animation(
    im.Scale("fog10.png", 1920, 1080), 0.15,
    im.Scale("fog1.png", 1920, 1080), 0.15,
    im.Scale("fog2.png", 1920, 1080), 0.15,
    im.Scale("fog3.png", 1920, 1080), 0.15,
    im.Scale("fog4.png", 1920, 1080), 0.15,
    im.Scale("fog5.png", 1920, 1080), 0.15,
    im.Scale("fog6.png", 1920, 1080), 0.15,
    im.Scale("fog7.png", 1920, 1080), 0.15,
    im.Scale("fog8.png", 1920, 1080), 0.15,
    im.Scale("fog9.png", 1920, 1080), 0.15,
    im.Scale("fog10.png", 1920, 1080), 0.15,
    im.Scale("fog11.png", 1920, 1080), 0.15,
    im.Scale("fog12.png", 1920, 1080), 0.15,
    im.Scale("fog13.png", 1920, 1080), 0.15,
    im.Scale("fog14.png", 1920, 1080), 0.15,
    im.Scale("fog15.png", 1920, 1080), 0.15,
    im.Scale("fog16.png", 1920, 1080), 0.15,
    im.Scale("fog17.png", 1920, 1080), 999.0
)
image eye_blink:
    "eyelid.png"
    alpha 0.0
    anchor (0.5, 0.5)
    xpos 0.5 ypos 0.5
    xysize (1920, 1080)
    alpha 0.0

    linear 0.5 alpha 1.0   
    linear 0.5 alpha 0.0   
    pause 0.8

    linear 0.2 alpha 1.0
    linear 0.2 alpha 0.0
    pause 0.3

    linear 0.2 alpha 1.0
    linear 0.2 alpha 0.0
    pause 0.6

image vision_blur:
    "blur_overlay.jpg" 
    alpha 1.0
    anchor (0.5, 0.5)
    xpos 0.5 ypos 0.5
    xysize (1920, 1080)
    alpha 0.0
    linear 3.0 alpha 0.0  

screen game_title():
    text "The Whistler" at title_pop:
        size 80
        color "#ff0000"  
        font "fonts/Metro.otf"
        xpos 0.13
        ypos 0.65

transform show_bg:
    pos (0.5, 1.0)
    linear 1.0 xpos 0.71
    linear 1.0 pos (0.25, 0.97)
    linear 1.0 pos (0.5, 1.0)



transform title_pop:
    alpha 0.0
    zoom 0.8
    linear 0.8 alpha 1.0 zoom 1.0

transform zoom_right_middle:
    zoom 2.5                         
    xalign 0.8                     
    yalign 0.5 
    easein 2.0

transform dialog:
    zoom 0.6        
    xalign 0.1
    yalign 1.0

transform sibon_red_eyes_fx():
    subpixel True
    pos (0.0, -0.08)
    zoom 3.76

    parallel:
        matrixcolor InvertMatrix(0.0) * ContrastMatrix(1.0) * SaturationMatrix(1.0) * BrightnessMatrix(0.0) * HueMatrix(0.0)
        blend 'normal'
        linear 2 blend 'multiply' matrixcolor InvertMatrix(0.0) * ContrastMatrix(1.0) * SaturationMatrix(1.0) * BrightnessMatrix(0.01) * HueMatrix(0.0)
        linear 1 blend 'multiply' matrixcolor InvertMatrix(0.0) * ContrastMatrix(1.0) * SaturationMatrix(1.0) * BrightnessMatrix(0.0) * HueMatrix(0.0)
        linear 1 blend None matrixcolor InvertMatrix(0.95) * ContrastMatrix(1.0) * SaturationMatrix(1.0) * BrightnessMatrix(0.0) * HueMatrix(0.0)

    parallel:
        matrixtransform ScaleMatrix(1.62, 1.42, 1.0)
        linear 1 matrixtransform ScaleMatrix(2.53, 1.42, 1.0)
        linear 1 matrixtransform ScaleMatrix(2.53, 1.42, 1.0)

transform attack_zoom:
    zoom 1.8
    xalign 0.5 yalign 0.5
    easein 0.7 zoom 1.0


transform hideside (old, new):
    contains:
        old
        alpha 1
        yalign 1.0
        xoffset 0
        ease 0.3 xoffset 900 alpha 0
    contains:
        new
        alpha 0
        yalign 1.0
        xoffset 900
        ease 0.3 xoffset 0 alpha 1
define config.side_image_change_transform = hideside

screen typewriter_popup(message):
    default xpos = 0.5
    default ypos = 0.5

    text message slow_cps 20:
        xalign xpos
        yalign ypos
        font "fonts/LibreBaskerville-Regular.ttf"

screen typewriter_popup2(message):
    modal True
    text message:
        slow_cps 35
        xalign 0.5
        yalign 0.5
        color "#000000"  # black
        font "fonts/LibreBaskerville-Regular.ttf"
    key "dismiss" action Return()

screen jump_menu():
    tag menu  # Optional: prevents multiple screens stacking

    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5

        vbox:
            spacing 20

            text "Jump To..." size 30
            textbutton "Go to start" action Jump("start")
            textbutton "Go to act1" action Jump("city")
            textbutton "Go to manor" action Jump("manor")
            textbutton "Go to killroom" action Jump("killroom")
            textbutton "Go to read room" action Jump("bookshelf")
            textbutton "Go to lost" action Jump("lost")
            textbutton "Go to act2" action Jump("act2")
            textbutton "Close Dev Menu" action Hide("jump_menu")

screen dev_buttons():
    frame:
        align (0.98, 0.02)
        has vbox

        textbutton "Jump Menu" action Show("jump_menu")
        
    

label start:
    camera:
        perspective True 
    scene black
    e "You have a choice to make"
    menu:
        e "do you wish to make them suffer"
        "Yes":
            e "very well"
        "No":
            e "You are a kind person"
            $ renpy.quit()
    window hide
    $ renpy.pause(4, hard=True)
    play music "audio/typing.mp3" fadeout 0.2
    show screen typewriter_popup("That day, Everything changed")
    $ renpy.pause(1.8, hard=True)
    stop music
    $ renpy.pause(2, hard=True)
    hide screen typewriter_popup
    $ renpy.pause(1, hard=True)
    scene bg NEWS1 with dissolve
    pause
    show bg NEWS2 with pushup
    pause
    show bg blank with pushleft
    $ renpy.pause(1.0, hard=True)
    call screen typewriter_popup2("""MISSING: Niva R. – South Bitmore Student Still Unaccounted For.
    Authorities continue their search for Niva R., a third-year student at South Bitmore College of Science, who
    disappeared under unexplained circumstances two weeks ago. Known on campus for her remarkable intellect, 
    athleticism, and relentless drive, Niva was widely considered one of the top students in her department. 
    A multitalented achiever, Niva captained the university’s track team while maintaining a place at the top of
    her class. She was equally admired for her leadership in student-led research and her fearless approach to any
    challenge. She wasn’t just smart,” said one classmate. she was fierce. Always the first to volunteer, never
    the one to give up. Anyone with information on her whereabouts is urged to contact local authorities.""")
    $ renpy.pause(0.3, hard=True)

    if player_name == "Player":
        $ player_name = renpy.input("Enter your name:") 
        $ player_name = (player_name.strip() or "Player").capitalize()
    if player_name.lower() == "amrit":
        $ dev_mode = True
    else:
        $ dev_mode = False
        window hide
    if dev_mode:
        $ renpy.notify("Dev mode activated.")
        show screen dev_buttons

    $ message_text = f"""MISSING: {player_name} – South Bitmore Student Reported Missing
    Very little is known about {player_name}, a quiet and reclusive student at South Bitmore College of
    Science who was reported missing earlier this month. Described by classmates as reserved and intensely
    private, {player_name} rarely engaged in campus events and preferred to keep to himself. The only person
    believed to have known him well was Niva R., who remains missing under similarly unclear circumstances.
    Authorities have not released further details, and both disappearances are now considered part of an 
    ongoing investigation. Anyone with relevant information is urged to contact local officials immediately.

    NOTE: {player_name} is now considered a prime suspect in the case, having reportedly been seen breaking 
    into Niva’s residence just days after her disappearance."""
    show screen typewriter_popup2(message_text)
    $ renpy.pause()  
    hide screen typewriter_popup2
    scene black 
    play sound "audio/typing.mp3"
    show screen typewriter_popup("We heard it, it was far away but we definitely heard it")
    $ renpy.pause(2.8, hard=True)
    stop sound fadeout 1.0
    $ renpy.pause(2, hard=True)
    hide screen typewriter_popup
    show screen typewriter_popup("We will never forget that sound")
    play music "audio/whistle.mp3" fadein 1.0
    $ renpy.pause(8, hard=True)
    hide screen typewriter_popup
    stop music
    $ renpy.pause(4, hard=True)
    play sound "audio/Tada.mp3"
    show title_animation
    $ renpy.pause(1.7, hard=True)
    show screen game_title
    $ renpy.pause(1.9, hard=True)
    hide screen game_title
    stop sound
    play music "audio/Tadada.mp3" fadeout(0.5)
    scene black
    show act1_animation
    $ renpy.pause(3.2, hard=True)
    stop music
    play sound "audio/Switch.wav"
    $ renpy.pause(0.7, hard=True)
    hide act1_animation
    jump city

#---------------------------------ACT 1------------------------------------------

label city:
    scene black
    pause(3)
    n "Isn't the day just lovely today"
    show city1 with dissolve
    f "It is, right?. A cold windy day in a summer after noon just hits the right spots"
    n "The sun had mercy for us today I guess"
    scene city2 with pushup
    n "Last month of classes huh"
    f "Feels surreal to me too"
    scene city3 with pushup 
    n "The last three years"
    f "It went by in a blink, didn't it?"
    n "For you maybe, you spend your days cooped up inside playing video games"
    scene city5 with dissolve
    n "The only time you come out is to hang out with me"
    f "Its about priorities"
    scene city6 with dissolve
    n "You know, you need to socialise more, with people who arer't me"
    f "What. I totally do"
    n "The cafeteira lady doesn't count"
    f "But she is fun"
    f "Beside you are more than enough socialising I need"
    f "With the amount of extroverted energy you bring its like hanging out with 5 people"
    scene really with dissolve
    n "Oh is it. Then maybe I should stop hanging out with you"
    f "Umm, aaa~~"
    scene city5 with dissolve 
    n "PLEASE. I'm messing with you"
    f "You know what maybe you should"
    scene city8 with dissolve
    n  ".."
    scene city5
    n "No need to be so dramatic now"
    n "Its not that easy to get rid of me"
    f "Its not fun if you don't continue the banter"
    show city7 with dissolve
    n "27 days of banter is all we have left, use it sparringly"
    n " besides"
    scene city5 at glitch
    f "Niva??"
    scene city6 at glitch
    f "What is hapenning"
    window hide
    hide scene
    show glitch_animation2 at animated_glitch
    $ renpy.pause(1.8, hard=True)
    hide glitch_animation2
    jump manor

label manor:
    scene black
    f "*huff huff huff*"
    scene bg back with fade
    show clock_animation:
        pos (0.42, 0.32) zpos 504.0 
    f "Why do i feel so thirsty"
    f "Uggh! head feels heavy"
    f "Where is this place"
    f "Niva!"
    f "Thats right she was with me"
    f "what is this headache"
    f "A voice in my head"
    show white
    n "can you hear me?"
    hide white
    f "Huh niva is that you"
    show white
    n "Oh thank god you can hear me ive been trying to talk to you for more than 35 hours now"
    n "I started to think I was trapped alone in this limbo"
    hide white
    f "what is this some kind of telepathy? or am I halucinating"
    f "where are you"
    show white
    n "I think I'm actually in your head, i see what you see, feel what you feel"
    n "I feel disconnected from my body"
    hide white
    f "How is that even possible"
    f "Is this a joke"
    show white
    n "Look arround you does this feel like a joke"
    n "Focus [player_name], this no time to be disoriented"

    n blindfolded "I know i can't physically help you but lets go get out of this situation"
    hide white
    n "what was that sound? Where is its comming from"
    
    hide clock_animation
    stop sound
    scene bg front with pushleft
    f "sounds like its coming from behind the door"
    f "It looks locked from outside"
    "DUN"
    n "Look through the keyhole"
    f "What no. You do it"
    show white
    n blindfolded "Are you serious right now?"
    f "Oh right"
    hide white
    n "Get your shit together and do it"
    f "Alright alright, fine,  geez"
    window hide
    camera:
        subpixel True 
        parallel:
            xpos 0 
            linear 0.79 xpos 108 
            linear 0.49 xpos 279 
            linear 0.46 xpos 666 
        parallel:
            ypos 0 zpos 0.0 
            linear 0.79 ypos 54 zpos -414.0 
            linear 0.49 ypos 126 zpos -648.0 
            linear 0.46 ypos 207 zpos -1017.0 
            linear 0.63 ypos 162 zpos -1125.0 
    $ renpy.pause(3, hard=True)
    show black with dissolve
    camera:
        pos (0, 0) zpos 0
    scene bg manorwalls
    show sibon at left
    show keyhole1:
        zpos 45.0 
    $ renpy.pause(0.3, hard=True)
    n "Oh move your eye to the left, no right, more right"
    show bg manorwalls at show_bg
    $ renpy.pause(3, hard=True)
    f "Can you be silent for one second, i can't even hear my thoughts"
    f "Let alone outside"
    f "shhh!"
    show sibon:
        zoom 2.0                
        linear 2.0 xalign 0.8
    f "there is someone there"
    n blindfolded "he must be the kidnapper"
    e "Krrr"
    f "WHo are you want do you want"
    e "I dont like to talk much but I'll say this once"
    e "The door is open, you can leave if you want"
    show sibon:
        zoom 2.0                
        linear 1 xalign -0.8
    e "But voices in your head is no way to live"
    e "You can choose to stay, indulge in play"
    e "Win or tie so you won't die"
    e "Go home in your own body, own mind to see one more day"
    e "Poetic isnt it"
    hide sibon
    scene black with dissolve
    show bg front
    call camera_doorzoomout

    n "Oh lord have mercy"
    f "He used poetic in the wrong context"
    n "wait what!"
    f "Just because he rhymed a few words doesn't mean its poetic"
    show white
    n blindfolded "That's the part you are worried about and not the whistling creep"
    f "I mean, I would be scared but .."
    f "I think I'm too tired and weak to register fear"
    n "Oh my god that's right you have been without water for 2 days now"
    hide white
    n "We need to find you water, because now my conciousness also depends on your body"
    n "lets go out and look at where we are right now"
    camera:
        pos (0, 0) zpos 0.0
    scene bg manorwalls
    show keyhole1
    show bg manorwalls at show_bg
    f "Looks clear"
    window hide
    $ renpy.pause(2.3, hard=True)
    show keyhole1:
        subpixel True 
        zpos 45.0 
        linear 1.00 zpos 90.0 
        linear 0.92 zpos 1152.0 
    with Pause(2.02)
    show keyhole1:
        zpos 1152.0 
    window show
    hide keyhole1

    menu:
        n "what do we do, do we get out or indulge in his game"
        "Run":
            e "Not so smart"
            f "lets get the hell out this freaky place, we will come back with help"
            scene door with pushleft
            "Goes outside"
            "Hears wolf howling"
            "Blood before we know anything"
            show black
            jump manor
        "stay":
            e "smart"
            f "what the hell? is he still near"
            n "No i think it was telepathy"
            f "we need to get you and this freak out of my head immedietely"
            f "Can't have you going through my thoughts"
            n "lets go find you water"
    n "lets go"
    scene hallway1 with pushright
    n blindfolded "lets find a kitchen or something"
    f "Alright"
    n "man this place is massive"
    window hide
    camera:
        subpixel True 
        xpos 0 zpos 0.0 
        linear 1.03 xpos -9 zpos -711.0 
    $ renpy.pause(1.0, hard=True)
    scene hallway3 with pushright
    f "nice more hallways"
    camera:
        linear 1.0 xpos 0 zpos 0.0
    f "are we sure we are going the right way, I'm starting to feel dizzy"
    n blindfolded "we have no way of knowing do we, so just keep going"
    
    window hide
    camera:
        subpixel True 
        yzoom 1.0 
        linear 2.00 yzoom 1.48 
    show hallway3:
        subpixel True crop_relative True 
        ypos 1.0 zpos 0.0 yzoom 1.0 zoom 1.0 crop (0.0, 0.0, 1.0, 1.0) alpha 1.0 
        linear 2.00 ypos 1.0 zpos 1035.0 yzoom 1.0 zoom 1.0 crop (0.0, 0.0, 1.0, 1.0) alpha 1.0 
    with Pause(2.10)
    camera:
        yzoom 1.48 
    show hallway3:
        ypos 1.0 zpos 1035.0 yzoom 1.0 zoom 1.0 crop (0.0, 0.0, 1.0, 1.0) alpha 1.0     
    f "shh you can still hear him faintly whistling"
    n "Go away from that sound, left maybe"
    n "His voice there is something very off about it"
    f "Right its almost not human"
    camera:
        yzoom 1.0
    show hallway3:
        ypos 1.0 zpos 0.0 yzoom 1.0 zoom 1.0 crop (0.0, 0.0, 1.0, 1.0) alpha 1.0
    with pushleft
    $ renpy.pause(0.3, hard=True)
    n "He sounds far, now is our time to establish distance"
    show hallway3 at attack_zoom
    window hide
    show sibon_true:
        subpixel True 
        xpos 362 ypos 0.32 zpos -413.0 
        linear 0.5 xpos 362 ypos 0.35 zpos 982.0 
    $ renpy.pause(0.9, hard=True)
    e "Death's debt still remains unpaid"
    f "AHHhhhhh! Sfx too"
    n "Oh Heavens core help"
    n "Run"
    show bg manorwalls with pushright
    f "that thing was not human"
    show bg manorwalls with wipedown
    n "no shit sherlock"
    scene hallway3 with wipeleft
    n "We are not equiped to handle something like him, we should leave and come back later"
    f "sounds like a plan"
    i "here turn right"
    
    jump killroom
label killroom:
    show bg manorwalls with wiperight
    show black
    $ renpy.pause(0.9, hard=True)
    n blindfolded "[player_name], it wasn't me"
    f "what do you mean it wasn't you"
    n "the voice that said to turn right"
    n "wasn't me"
    f "Not the time to be joking arround, it was your voice no doubt"
    n "It was my voice, yes, i heard it aswell, but it wasnt me"
    f "how is that even possible"
    n "That maniacle skeliton shouldn't be possible either but he is"
    f "Can't see anything in here"
    n "look for a switch"
    'dun'
    f "ouch"
    "what is this"
    play sound "audio/Switch.wav"
    show killroom
    i "THIS will be fun"
    f ""
    
    jump bookshelf

label bookshelf:
    scene bg staircase
    s "he he eh Not bad kids"
    f "did that bird just speak"
    i "OH did I now"
    n "It lured us into the trap using my voice"
    s "He he eh"
    s "you were fast"
    s "But not fast enough"
    f "what does that mean, we beat your maze"
    s "I'll tell you this much "
    s "The longer she is in your head, the more control she'll have of your body"
    "bird flies away"
    n "what! finding my body is the top priority now."
    n "listen to me, think for yourself, you cannot trust my voice"
    n "Even if i say something to you keep patience and think "
    n "do you understand"
    f "Water finally"
    "gulp gulp gulp"
    f "ahh finally relief"
    n "alright get sturdy nigga"
    f "what"
    n "I know her"
    f "what do you mean you know her, this looks hundreds year of old"
    n "i meant I've read about"
    n "Miss anabel covet"
    n "Founder of our town"
    f "never heard of her"
    n blindfold "Thats because you don't listen, not in class, not to me"
    n "My research paper was about her"
    n "Then this place must be chataeu de murmure"
    f "and what is that"
    n "It translates to Castle of wisper"
    n "This is anabel's husband,  ancestral home, or so it was believed"
    f "meaning?"
    n "No real proof of its existence was found aside of hearsay from passerbys of a 'manor in the fog' "
    f "So we are at this moment standing on a place than doesn't exist"
    n "yes "
    f "sweet"
    n "*scoffs"
    n "we can't stay in here the whole time lets go get my body"
    scene hallway
    n "alright be careful this time"
    f "wait isn't this where we started"
    n "looks like it"
    n "Is that a snake's tale"
    f "Oh god no, oh god no please no"
    n "could you stop shivering"
    n "your eye got all teary and blury"
    n "wipe your tears man"
    f "what there is no tears in my eyes"
    f "*wipes"
    n "oh no"
    f "what"
    n "this is how i see"
    f "that makes no sense"
    n "your body is slowly becoming my body"
    "Dun"
    f "niva, did that door just open i can't see"
    n "i can't see either dumbass, not without my glasses"
    f "we can't progress like this"
    n "we need to get out of this place before we get tangled in another challange"
    n "run"
    "*GETs OUT"
    jump lost

#------------------------END OF ACT 1----------------------------------------
label lost:
    n "its dark out"
    f "great, first we can't see some , now we can't see all"
    f "the house diapeared"
    n "trov tree, this is the forrestry at the end of city"
    f "what how could you possibly know that"
    n "dont you smell that awful stench"
    n "we need to get to my house, i have a pair of glasses there"
    f "what its a 4 hour drive to main city, how are we suposed to walk there"
    n "its actually 6 hour"
    n "quit whinning and just start walking"
    "*howl"
    f "bad timing for a wolf, he still seems far"
    "*HEArs gunshots"
    "A pack howling"
    "*Jeep stops"
    u "what are you doing here kid"
    f "umm lost, can you drop me to the city?"
    u "is that so"
    "throws a spoon at you"
    f "what was that"
    u "get it kid, this is no place for you to be its dangerous"
    f "tell me about it"
    u "this place is crawling with wolf"
    u "its a miracle you survived so far off from town"
    h "I'm a local hunter so you are lucky you found me"
    h "here take this jacket its gonna be a long ride and get rest you look exhausted"
    f "thanks"
    n "get some sleep you need it"
    f "it will be early morning for us"
    f "if i wake up with breasts I'm gonna lose it"
    n "shut up and sleep"
    jump act2

#-----------------------ACT 2----------------------------------------

label act2:
    n "[player_name]"
    n "wake up [player_name] "

    

    pause
    pause

label camera_doorzoomout:
    window hide
    camera:
        subpixel True 
        pos (666, 171) zpos -1107.0 
        linear 1.24 pos (279, 126) zpos -387.0 
    $ renpy.pause(1.3, hard=True)
    return




    
