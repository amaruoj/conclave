# this file contains the code for the tutorial section of P2
# starts when you meet Roman, ends before day 1

label tutorial:

    $ relationships.append(r)
    $ perspectives.append(perspective_openminded)

    scene bg black:
        xzoom 1.5 yzoom 1.5

    "Damn."

    scene bg foyer:
        center
        xzoom 1.25

    play music fireplace

    "A familiar face appears." 

    show roman neutral with dissolve:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)
    
    "Father Roman, an old friend of yours. Not actually a Roman, by the way –– you’ll never forget {i}that{/i} conversation."
    
    "Those late nights of prayer feel like forever ago back home, but the warmth in his smile makes you feel like you just saw him yesterday."

    r.c "{i}Cardinal!{/i} What a pleasure to see you again. It’s been far too long!"

    "He always emphasizes \"Cardinal\" way too much. He knows it bugs you –– you've always disliked all the lofty titles and pageantry. As Pope, you can try to change that!"
    
    "Roman's smile grows larger."

    r.c "How was your trip? I know it’s a long flight, or else you’d be here visiting me more often!"

    $ did_something = True

    menu:
        r.c "How was your trip? I know it’s a long flight, or else you’d be here visiting me more often!"
        "Reach out for a handshake.":
            jump roman_1

        "Go in for a hug.":
            jump roman_2

        "Do nothing.":
            $ did_something = False
            jump roman_3
    
    label roman_1:
        show roman happy with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "You extend your hand to shake his and he bats it away to give you a hug."

        "You'd almost forgotten what he smelled like. The faint scent of {i}palo santo{/i} incense lingers on his collar. {p}Smells like home."

        jump roman_done

    label roman_2:
        show roman happy with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "You raise your arms and he rushes into you, holding you closer than you expected."

        "You know he's being reserved, but his strong arms still squeeze you a little too tightly."

        "You'd almost forgotten what he smelled like. The faint scent of {i}palo santo{/i} incense lingers on his collar."

        jump roman_done

    label roman_3:
        "Roman continues smiling at you. He seems to be expecting something, but doesn't want to say what it is."

        jump roman_done

    label roman_done:
        show roman happy:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "Here, let me bring you to your quarters. You must be exhausted!"

    "You see an all-too-familiar glint in his eyes as he says that."

    "Thankfully the heat of the Italian summer is a good excuse for the sweat beading on your forehead."

    "You and Father Roman grab your bags and go upstairs to the cardinals’ lodging for the duration of the conclave."

    "As you walk up the stairs, you reconnect and reminisce on your shared past, longing for the simplicity of those times."

    scene bg quarters

    show roman neutral with dissolve:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    "Before you reach the door to your quarters, Roman stops you and suddenly becomes serious."

    r.c "Listen, before everything starts, I need to talk to you because I can't go into the conclave with you. I had to call in a ton of favors to get the chance to ask you one question today – {i}are you ready{/i}?"
    
    $ is_longing = False
    
    menu:
        r.c "Listen, before everything starts, I need to talk to you because I can't go into the conclave with you. I had to call in a ton of favors to get the chance to ask you one question today – {i}are you ready{/i}?"
        "\"Ready for what, exactly?\"":
            jump pre_onboarding_1

        "Stare blankly.":
            jump pre_onboarding_2

        "Stare longingly." if did_something:
            jump pre_onboarding_3
    
    label pre_onboarding_1:
        show roman angry with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "WHAT?? Are you kidding me? 15 hours on the plane and a {i}lifetime{/i} to prepare and you’re asking me that?? What happened to all those programs you wanted to implement? The change you wanted to enact?"

        jump onboarding

    label pre_onboarding_2:
        show roman satisfied with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "Uhh, hello?"

        "He snaps his fingers in your face to try and wake you up."

        r.c "Man, your ministry in Brazil has really drained you. I thought I told you to save your energy for this!!"

        jump onboarding

    label pre_onboarding_3:
        show roman blush with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        
        $ is_longing = True

        r.c "Come now, there will be {i}more than{/i} enough time for that when you get the Papacy. Don’t you think you should save your prayers for the others??"

        jump onboarding

    label onboarding:
        "Roman takes a deep breath and composes himself."

    show roman neutral:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    r.c "I’m talking about convincing the other cardinals to vote for you as Pope! That’s the only way you can have your cake and pray with it too!"

    # "He nudges you with his elbow and winks."

    r.c "I know you’ve been thinking about this since you were born, but just in case, let’s go over the basics again together, shall we?"

    r.c "Okay, to become Pope you need two-thirds of the cardinals here to vote for you. Last I heard, some electors weren’t able to make it, but you’re looking at about {b}{i}100 cardinals{/i}{/b}  that’ll be in attendance this time."

    show roman happy:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    r.c "That means you just need {i}67 votes{/i} to get the Papacy. Easy!"

    r.c "..."

    show roman neutral:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    r.c "Okay, not that easy."

    r.c "Good news is you’ve already made a name for yourself among the cardinals here! The last Pope ordained you in part because of your… {i}open-mindedness{/i} in times of prayer."

    r.c "Plus, because of the way word gets around here in the Vatican, you only have to convince a handful of cardinals here to vote for you –– they’ll do the heavy lifting by convincing their friends and supporters!"

    show roman happy:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    "You raise your hand as if asking a question. Roman lets out a hearty laugh and shakes his head."

    r.c "Let me guess –– you want to know how you’ll convince them to vote for you?"

    "You nod your head. He smiles and pats you on the back."

    r.c "Well, there’s no time like the present, my friend! In short, you need to convince the other cardinals to vote for you by sharing your perspectives on life, the Church, and your ministry."

    show roman neutral:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    r.c "But you can’t just beam your thoughts into someone else’s head – you need to strike up a conversation! Here, practice with me."

    menu:
        "Father Roman smiles at you. There is a potted plant next to your door. {p}Who do you want to talk to?"

        "\"Roman! Aren't we already talking?\"":
            $ has_plant = False
            jump date_roman

        "\"Hi there, little plant! How long have you been sitting there?\"":
            jump date_plant

    label date_plant:
        show roman angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
    
        r.c "WHAT?? You'd rather talk to the plant than me? It can't even talk!"

        p.c "..."

        r.c "Well? Is this what you wanted?"

        p.c "..."

        menu:
            p.c "..."
            "{b}Gain Perspective{/b}: Plant":
                # $ perspectives["{i}Plant{/i}"] = "You can become silent and stoic as the potted plant."
                $ perspectives.append(perspective_plant)
                $ relationships.append(p)
                jump plant_done

    label plant_done:
        $ has_plant = True
        
        "Roman looks mildly irritated that you chose the plant over him."

        r.c "Could I get some of that energy my way?"

        menu:
            r.c "Could I get some of that energy my way?"

            "\"Sorry, I got distracted! Weren't we already talking?\"":
                jump date_roman

            "{i}Plant{/i}: \"...\"":
                "{i}Roman rolls his eyes {/i}"

                r.c "{size=*0.5}\"I thought we were just having a conversation!\"{/size}{w} Ah! I'm so glad you pointed that out."

                jump date_roman
    
    label date_roman:
        show roman neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
    
        r.c "Yes, but this is different! Now we're in a real {i}conversation{/i}. Here, you'll be able to talk with your cardinal peers about anything and everything that's on your mind!"

    "He pulls a small journal out of his pocket and hands it to you."

    r.c "Here, this'll help you keep track of the people you meet and the things they say."

    $ journal_unlocked = True

    "(Open and close your journal by hitting \"J\" on your keyboard.)"

    if has_plant:
        r.c "Welcome to your journal! On the left you'll see your relationship summary. I've gone ahead and ––{p}WHAT?? How did the plant get there??"

        "Roman takes a deep breath."
    
    r.c "Welcome to your journal! On the left you'll see your Relationship summary. I've gone ahead and added myself, but you'll have to mark down everyone else you meet!"

    r.c "On the right you'll see your Perspectives summary. Here you'll keep track of the Perspectives you gain from others, which you can then share with others to improve your relationships!"

    r.c "That's enough of that, you bookworm! Now put your journal away so we can continue our conversation!"

    # "(Close your journal by hitting \"J\" again on your keyboard.)"

    r.c "Remember, these are {i}conversations{/i}, not lectures from the other cardinals! They'll often ask you questions that you need to reply to in order to improve your relationship. Got it?"

    menu:
        r.c "Remember, these are {i}conversations{/i}, not lectures from the other cardinals! They'll often ask you questions that you need to reply to in order to improve your relationship. Got it?"
        "Got it!":
            $ r.rel_set(3)

    show roman happy:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

    r.c "Great! When you make a correct choice, the person you're talking to might look a little something like this.{p}Now check out our relationship status in your journal! See how it increased?"

    show roman satisfied:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    r.c "Although I trust you will always make the right choice, in the event you make a {i}wrong{/i} choice, the person you're talking to might look differently."

    r.c "Keep a keen eye out for tells! People here at the Vatican often talk nice despite feeling otherwise."

    r.c "Finally, sometimes conversations can get heated and passionate. In these situations, a {i}debate{/i} may break out between you and another person!"

    r.c "Have no fear in these situations! Simply use the Perspectives you've gained in previous conversations to help sway their opinion."

    show roman neutral:
        ypos 0.1
        xpos 0.3
        xysize (750, 750)

    r.c "Let's try it! I'm going to say something I {i}know{/i} you think is controversial:"

    r.c "{i}I think people kneel too much during prayer{/i}."
    
    $ chose_negative = False
    $ chose_positive = False
    $ chose_plant = False
    $ engaged = False
    label roman_debate:
        show roman neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        menu:
            r.c "{i}I think people kneel too much during prayer{/i}."

            "\"We both know you don't actually think that!\"" if not chose_negative:
                $ engaged = True
                $ chose_negative = True
                $ r.rel_set(1)
                jump roman_negative

            "\"Why do you think that is?\"" if not chose_positive:
                $ engaged = True
                $ chose_positive = True
                $ r.rel_change(2)
                jump roman_positive
            
            "{i}Open-Minded{/i}: \"I see, that's a fascinating and incredibly unorthodox take.\"" if engaged:
                if chose_positive:
                    $ r.rel_change(4)
                    if chose_negative == False:
                        $ r.rel_set(4)
                else:
                    $ r.rel_change(2)
                jump roman_open

            "{i}Plant{/i}: \"...\"" if has_plant and engaged:
                $ chose_plant = True
                $ r.rel_set(0)
                jump roman_plant

        label roman_negative:
            show roman satisfied:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)
            
            r.c "{i}Of course{/i} I actually think that! This is a debate, you've gotta try and get more info out of people during the conclave!"

            r.c "Look at what you've done to our relationship. Try again!"

            jump roman_debate

        label roman_positive:
            show roman happy:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)
            
            r.c "Ah, I'm glad you asked that! Well, I feel that many of us put too much emphasis on the kneeling that we forget why it's important to prostrate and show reverence."

            r.c "After all, if we're doing something just to do it, then it loses all meaning!"

            r.c "Besides, we already kneel in enough contexts anyways... maybe we should look for other ways to show reverence?"

            jump roman_debate

        label roman_open:
            if chose_positive:
                r.c "You're right, it is! And thank you for asking me more about my position before engaging me with your perspective."

            else:
                r.c "You're right, it is! Thank you for acknowledging it as such!"

            # r.c "Even though, as you know, I don't {i}actually{/i} believe that."

            r.c "As conversations become more complex, more opportunities to respond might become available to you."

            r.c "However, once you choose a perspective to answer with, you won't get a chance to explore other dialogue available to you, so choose wisely!"

            show roman happy:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            r.c "Finally, if you learn enough about a character, you may get the chance to {i}{b}gain a perspective{/i}{/b} from them. This one's a freebie, but you'll have to work harder for them later!"

            menu:
                r.c "Finally, if you learn enough about a character, you may get the chance to {i}{b}gain a perspective{/i}{/b} from them. This one's a freebie, but you'll have to work harder for them later!"
                "{b}Gain Perspective{/b}: Unorthodox":
                    # $ perspectives["{i}Unorthodox{/i}"] = "From an old partner in prayer.\nYou hold the upmost reverence for the ideals of the Church, but question the importance of extraneous influences on your spirituality."
                    $ perspectives.append(perspective_unorthodox)

            show roman neutral:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            r.c "See how my new Perspective was added to your journal?"

            jump roman_postdebate

        label roman_plant:
            "{i}Roman stares at you for a while. His smile slowly falls from his face.{/i}"

            show roman angry:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            r.c "Are... {w}you... {w}{i}kidding...{/i} me...."

            r.c "Are you still going on about this plant thing???"

            r.c "You know, if you're not going to take this seriously, I don't need to be here!"

            "{i}Roman takes one last deep breath. You get the feeling this is the last deep breath he has left in him.{/i}"

            r.c "Listen, silence can be a powerful tool sometimes, but I really want to engage with you, alright? I don't know when we'll be able to talk like this again..."
        
            menu:
                "{i}Roman looks just about ready to leave.{/i}"

                "\"I'm sorry, I got carried away with the plant thing...\"":
                    $ rel_set(2)
                    jump roman_apology

                "{i}Plant{/i}: \"...\"":
                    jump roman_leaves
        
    label roman_apology:
        show roman satisfied:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "Well, I can understand how you might be a little on edge with everything on the line. The conclave isn't easy on anyone, so folks might be a little more sensitive than usual."

        show roman angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "THAT INCLUDES ME, BY THE WAY!!!"

        show roman happy:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "But thank you for apologizing."

        jump roman_postdebate

    label roman_leaves:
        r.c "Well, I can see now how little I meant to you."

        "{i}Roman doesn't look like he wants to leave, but you've given him no choice.{/i}"

        r.c "I... {w}I hope you find happiness while you're here at the conclave."

        "{i}Roman turns and briskly walks away, covering his eyes with his right arm.{/i}"

        hide roman with dissolve

        "Why would you do that?"

        "Well, no need to dwell on that now. You've got a big day tomorrow! Time for bed."

        return

    label roman_postdebate:
        r.c "So that's a debate! Full of ups, downs, upside downs, downside ups. {p}It's often difficult to know what the right thing to say is, but follow your heart and I trust you'll make the right choice!"

        r.c "Well, do you have any more questions for me?"
        menu:
            r.c "Well, do you have any more questions for me?"
            "\"I think I've got it! Thanks for all your help, Roman.\"":
                jump roman_end

            "\"Are you sure that's it? Are you sure we shouldn't say a quick prayer together for guidance and good luck?\"":
                if r.mood == 4:
                    jump roman_accept
                else:
                    jump roman_reject

    label roman_accept:
        $ r.pray = True
        show roman blush:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}Roman's face turns a bright red. You notice his body tense up immediately.{/i}"
      
        show roman horny with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}But just as quickly as the tension came, his body releases it all.{/i}"

        r.c "Well, I guess it couldn't hurt to hold a {i}short{/i} prayer, as long as you promise it'll be short? The folks downstairs may start wondering where I went for so long..."

        "{i}You nod your head and open the door to your quarters.{/i}"

        scene bg black with dissolve

        "{i}The sounds and smells of passionate prayer emanate from your room.{w} You hope no one notices, but you're too carried away to tell.{/i}"

        return

    label roman_reject:
        show roman blush:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        
        r.c "Oh you and I both know there's no such thing as a {i}quick{/i} prayer with you, Cardinal [name]. Don't forget what you're here for!!"

        "{i}Roman adjusts his collar.{/i}"

        r.c "That being said, do shoot me a text when you get out, alright?"

        jump roman_end
    
    label roman_end:
        show roman happy:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "I appreciate you being such a good sport and listening to my coaching about the conclave."

        r.c "Best of luck! I know you're going to get those 67 votes –– who knows, maybe you'll get all 100!"

        r.c "..."

        show roman neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "Or just focus on getting the minimum."

        r.c "Talk soon. Take care of yourself, okay?"

        show roman satisfied:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}Roman gives you a hug. {w}For a moment you forget that he's not coming into the conclave with you.{/i}"

        "{i}He turns to leave and starts walking away pensively. As he reaches the staircase, he turns to look at you one last time.{/i}"

        hide roman with dissolve

        if is_longing:
            "{i}You recognize this as the same longing look you gave him earlier.{/i}"

        "{i}Roman turns and heads down the stairs. You wonder if you'll ever see him again.{/i}"

        "Well, no need to dwell on that now. You've got a big day tomorrow! Time for bed."

    return
