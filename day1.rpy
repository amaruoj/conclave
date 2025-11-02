# this file contains code for day 1 -- first day!
# slight tutorial still, but mostly normal gameplay

label day1:

    $ day_number = 1

    stop music

    scene bg black with dissolve:
        xzoom 1.5 yzoom 1.5

    ""

    if r.pray:
        "{i}The morning after...{/i}"

    else:
        "{i}The next morning...{/i}"

    "Mmm... Five more minutes..."

    "..."

    "WAIT!! IT'S THE FIRST DAY OF THE CONCLAVE!!!" with hpunch

    "shitshitshitshitshitshitshitshitshitshitshitshit"

    scene bg self_room:
        xzoom 2 yzoom 1.75

    play music fireplace

    "{i}You rush to dress yourself.{/i}"

    $ clothing = 0
    menu:
        "{i}What do you wear?{/i}"

        "Your habit (used for daily wear).":
            $ clothing = 1
            jump habit
        
        "Your cassock (used for special occasions).":
            $ clothing = 2
            jump cassock

        "Your alb (used for the most important of occasions).":
            $ clothing = 3
            jump alb

    label habit:
        "{i}You throw on your habit as fast as you can. {w}It feels a little informal, but you don't have time to rethink your decision.{/i}"

        jump leo_intro

    label cassock:
        "{i}You throw on your cassock as fast as you can. You've never liked the excess ornamentation on most cassocks, but you've modified yours to keep it simpler.{/i}"

        "{i}Feels just right.{/i}"

        jump leo_intro

    label alb:
        "{i}You throw on your alb as fast as you can. Since it goes over your cassock, it takes an extra 10 minutes to put on.{p}Feels way too formal. Why did you even bring this?{/i}"

        "{i}You don't have time to rethink your decision so you continue to put it on as fast as you can.{/i}"

        jump leo_intro

    label leo_intro:
        "{i}Just as you finish getting dressed you hear a knock on your door.{/i}"

        "???" "HEY! Are you awake yet?" with vpunch

        "{i}You open the door.{/i}"

        show leo neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        $ relationships.append(l)

        "{i}An older man is standing in your doorway. He's quite a bit shorter than you, but his aura is twice your height.{/i}"

        "{i}Dean Cardinal Leo, the Dean of the College of Cardinals and the leader of this conclave. He's in charge of organizing everything from our meals to our sleeping arrangements.{/i}"

        "(Check your relationship with him with your journal!)"

        "{i}You'd met during your ordination as cardinal a few years back but haven't really kept up contact.{/i}"

        "{i}Leo's always been more of a recluse, more interested in writing theological treatises than politicking in the Vatican.{p}Maybe that's why the Pope chose him as Dean?{/i}"

        l.c "Cardinal [name]. Only ever-so-slightly tardy, and––"

        "{i}He takes a good look at what you're wearing.{/i}"

        $ early = False
        if clothing == 2:
            show leo happy:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            $ early = True
            $ l.rel_change(2)
            l.c "Ah, your personalized cassock, I see. Wise choice for first impressions. Let's get going and get a head start on breakfast. I had a few matters I wanted to discuss with you."

        elif clothing == 1:
            show leo angry:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            l.c "What are you wearing?! I know you think you're too good for traditional dress, but have some decency! Go change into your cassock!"

        elif clothing == 3:
            show leo angry:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            l.c "Why did you go so elaborate for your first day?! I thought you hated this kind of dress! Go change into your cassock!"

        if clothing != 2:
            "{i}You rush to change into your cassock.{/i}"

            l.c "Much better. Let's get going!"

        show leo neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}You and Dean Cardinal Leo descend the staircase from the cardinals' quarters to the dining room for breakfast.{/i}"

        if r.pray:
            "{i}You wonder how Roman is holding up without you.{/i}"

        if early:
            jump leo_early

        else:
            jump leo_convo

    label leo_early:
        scene bg quarters with dissolve

        show leo neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        play music fireplace

        l.c "I'm glad you were ready on time, [name]. It's been a while, I was looking forward to speaking with you in private."

        "{i}Leo's always been incredibly terse with you in the past. This is unlike him.{/i}"

        menu:
            "{i}What do you say?{/i}"
            "\"I've been looking forward to talking to you too!\"":
                $ l.rel_change(-1)
                jump leo_strange

            "\"Is something the matter?\"":
                $ l.rel_change(1)
                jump leo_ask

            "\"What's up?\"":
                $ l.rel_change(-2)
                jump leo_strange

            "{i}[perspective_plant.name]{/i}: \"...\"" if perspective_plant in perspectives:
                jump leo_nothing

    label leo_strange:
        show leo concerned:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}Leo gives you a puzzled look.{/i}"

        l.c "...On second thought, maybe this should wait for later."

        jump leo_convo

    label leo_nothing:
        "{i}Leo understands your lack of a response as an invitation to proceed.{/i}"

        jump leo_ask

    label leo_ask:
        # this line is to communicate to the player that the only character that's fully dateable at the moment is bruce
        l.c "I just wanted to let you know...{p}With your prayerful reputation, many of us here in the conclave expect you to perform well here." 
        
        l.c "From discussing with others yesterday, I get the sense you almost have a simple majority."

        "{i}He pauses.{/i}"

        l.c "However, there is one caveat. A competitor...{w} Cardinal Bruce.{w} He's been around a bit longer than you have and doesn't share your... {i}open-mindedness.{/i}"

        l.c "Now, I'm friends with Bruce, but I don't necessarily agree with all of his positions. The Papacy {i}should{/i} be a young man's game anyways, I'm tired of it being us old...."

        "{i}His thought trails off.{/i}"

        l.c "Ah, I also wanted to give you a heads up.{w} As you know, we are sequestered here in the conclave from the outside world.{w} Everyone's cell phones and laptops have been confiscated, much to my dismay. I was really hoping to work on my latest book––"

        "{i}He stops himself.{/i}"

        l.c "No matter. Since we're sequestered, there are only three places you can visit while during the conclave: your quarters, the dining hall, and the courtyard in the center of the building." 
        
        l.c "You'll be able to visit a new location every morning, afternoon, and evening. I suggest you don't stay up too late, but I suppose I can't stop you..."

        l.c "Of course, we will also be visiting the Sistine Chapel every evening to hold the voting session.{w} Prepare yourself, these sessions can be quite tense."

        jump leo_convo

    label leo_convo:
        scene bg diningroom with dissolve:
            yalign 0.0
            yzoom 1.25
        
        play music dininghall

        "{i}Finally you arrive at the dining room of Casa Santa Marta.{/i}"

        "{i}The room is incredibly busy and filled with a nervous energy as the first day of the conclave begins.{/i}"

        "{i}Nuns hurry around left and right, carrying food and dishes for the cardinals. You recognize one of them –– Sister Nini. She's from an adjacent parish to yours, so you've interacted a bit, but you don't know each other very well.{/i}"

        "{i}You try to flag her down to greet her but she runs right past without even looking.{w} Better wait for later.{/i}"

        show leo neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}You turn to [l.name]. He appears to be unimpressed with the bustle –– when you met last, he mentioned he's been desensitized from his ministry in the heart of Manila.{/i}"

        l.c "Ah, the dining hall. You know, last conclave they had these little mango treats that were absolutely to die for. I tried to order extra for this time, but we shall see––"

        show leo happy:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}You see Leo's face light up for the first time ever. He beckons another cardinal that you don't recognize towards you.{/i}"

        l.c "There he is!{p}Cardinal [name], meet Cardinal Bruce, an old friend of mine."

        show leo neutral:
            ypos 0.1
            xpos 0.05
            xysize (750, 750)
        with move

        show bruce neutral:
            ypos 0.1
            xpos 0.5
            xysize (750, 750)
        with moveinright

        "{i}Leo gestures towards a man a few feet from you.{w} He's of average height and despite his flowy cassock you can tell he's much thinner than the rest of the cardinals.{/i}"

        "{i}His skin is pale as a communion host, starkly contrasted by long, jet-black hair that flows over his eyes.{/i}"

        "{i}You notice that Bruce is looking past you as he walks over, almost as if making it a point to avoid eye contact with you.{/i}"

        $ relationships.append(b)

        b.c "Cardinal Leo, it's fantastic to see you again. Did you see they brought in those mango––"

        hide leo

        "{i}Before Bruce finishes his sentence, Leo rushes off in search of his beloved mango candies. You had no idea he liked them this much.{/i}"

        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        with move

        "{i}You finally get a good look at [b.name]. Through his hair you can make out his heterochromatic eyes –– one a light hazel, the other a deep black that hides its pupil.{/i}"

        "{i}[b.name] catches you staring so you quickly look away. You stand next to him awkwardly. It feels like you're both waiting for the other to start the conversation.{/i}"

        $ walked = False
        $ direct = False
        menu:
            "{i}What do you do?{/i}"
            "\"Cardinal Butch, was it?\"":
                $ direct = True
                $ b.rel_change(-1)
                jump bruce_intro

            "\"Bruce! It's been far too long.\"":
                $ b.rel_set(2)
                jump bruce_strange

            "Walk away.":
                $ walked = True
                $ b.rel_change(-2)
                jump bruce_reachout

            "Do nothing.":
                $ b.rel_change(-1)
                jump bruce_reachout

            "{i}Plant{/i}: \"...\"" if perspective_plant in perspectives:
                jump bruce_reachout

    label bruce_strange:
        show bruce embarrassed:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}Bruce gives you a strange look as if he was put off by your answer.{w} The blush in his cheeks betrays a different emotion.{/i}"

        b.c "I don't think we've met before...{w} I would have remembered someone with your stature that talks like... that."

        "{i}You shrug your shoulders.{/i}"

        jump bruce_intro

    label bruce_reachout:
        show bruce angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        if walked:
            "{i}As you start walking away, you hear Bruce clear his throat as if trying to get your attention.{/i}"

            "{i}You turn around to look at him.{/i}"

        else:
            "{i}After a long and uncomfortable silence, Bruce finally speaks up.{/i}"

        jump bruce_intro

    label bruce_intro:
        if direct:
            show bruce angry:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            b.c "No, it's {i}Bruce{/i}. Didn't Cardinal Leo tell you as I was walking up?"

            b.c "..."

            b.c "Doesn't matter."

        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        b.c "So, Cardinal [name]. Leo tells me you're one of the favored cardinals for this conclave. Is that right?"

        "{i}You can tell he's trying to size you up.{/i}"

        b.c "I've heard about your ministry, [name]. Sounded interesting, but I'm concerned your approach to prayer won't be as applicable worldwide..."

        b.c "See, I feel I have a more... {i}fundamental{/i} approach.{p}We spend a little too much on pageantry, sure, but how will others truly feel the {b}unbridled strength{/b} of prayer without a little {i}flair{/i}?"

        show bruce angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        b.c "Your rejection of our traditional aesthetics concerns me and makes me question your {i}true devotion{/i} to prayer. Who will want to pray with you dressed the way you are?"

        if early:
            "{i}He gestures to your personalized cassock. This is the first time you've received criticism on its appearance.{/i}"
        else:
            "{i}He gestures to your cassock. You've personalized it by removing ornamentation that you find excessive. This is the first time you've received criticism on its appearance.{/i}"

        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        b.c "...That being said, you wouldn't look half bad if you cleaned up a little bit and added more flair to your life, starting with this thing."

        # b.c "What do you have to say to that?" # a choice would probably go here to react to what he's said

        show bruce neutral:
            ypos 0.1
            xpos 0.5
            xysize (750, 750)
        with move

        show leo happy:
            ypos 0.1
            xpos 0.05
            xysize (750, 750)
        with moveinleft

        "{i}Just as you open your mouth in retort, [l.name] rushes back to you holding a bowl full of mango candies.{/i}" with hpunch

        l.c "Cardinals! So great to see you connecting and getting to know each other better. You know, Cardinal [name], [b.name] and I caught the same flight after my layover in Hong Kong."

        show bruce embarrassed:
            ypos 0.1
            xpos 0.5
            xysize (750, 750)

        "{i}Leo lets out a chuckle. Bruce suddenly looks on edge.{/i}"

        l.c "The flight was long, but it felt {i}even longer{/i} because Bruce here spent the entire flight talking about how badly he wanted to pray with y––"

        show leo angry:
            ypos 0.1
            xpos 0.05
            xysize (750, 750)

        b.c "{size=*1.5}HEY!{/size}{p}That conversation was private, theologically motivated, and {i}purely{/i} hypothetical." with hpunch

        "{i}You recognize the sweat on his brow as the same reaction you had to Roman yesterday...{/i}"

        "{i}Leo does not seem happy that Bruce cut him off like that. He puts the bowl of candies on a nearby table, sneaking one into his pocket as he sets it down.{/i}"

        l.c "Excuse us, [name]. [b.name] and I must discuss in private regarding {i}conclave-appropriate{/i} behavior."

        hide leo with dissolve

        hide bruce with dissolve

        "{i}The pair walk away together. You can tell Leo is scolding Bruce for having acted out, but they quickly go back to talking like normal.{/i}"

        "{i}You turn and look for a seat to have your breakfast. Before leaving, you notice the bowl of candies sitting on the table.{/i}"
 
        menu:
            "{i}What do you do?{/i}"
            "Take a candy.":
                $ l.rel_change(2)
                jump candy_one

            "Grab the bowl.":
                $ l.rel_change(-5)
                jump candy_bowl

            "Leave the candy alone.":
                jump morning1_end

    label candy_one:
        show leo neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        with moveinright

        "{i}[l.name] rushes back to grab the bowl of candy.{/i}"

        show leo happy:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "You like mango candies as well, hmm?{p}Well, we must be generous. Here, have another."

        hide leo with dissolve

        "{i}He rushes off with the rest of the bowl.{/i}"

        jump morning1_end

    label candy_bowl:
        show leo neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        with moveinright

        "{i}[l.name] rushes back, looking for the bowl of candy.{/i}"

        show leo angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "Are you planning on taking that {i}entire bowl{/i} of candy? Did seminary not teach you anything about the sin of {i}{b}gluttony{/i}{/b}???"

        hide leo with dissolve 

        "{i}He snatches the bowl out of your hands and rushes off with it. You weren't even able to grab a candy.{/i}"

        jump morning1_end

    label morning1_end:
        play music fireplace

        scene bg foyer with dissolve:
            center
            xzoom 1.25

        "{i}After your breakfast, you decide to head back into the foyer to stretch your legs and reminisce on what occurred this morning.{/i}"

        "{i}What will you say when you meet [b.name] again? What was he talking to [l.name] on their flight?{p}...What does [b.name] really think of you??{/i}"

        "{i}Just as that last thought crosses your mind, you hear the bells chime announcing it's midday.{p}Better find somewhere else to go before the voting session this afternoon.{/i}" with vpunch

        menu:
            "{i}Where do you want to go for the afternoon?{/i}"
            "The quarters.":
                "dev note: i wasn't able to finish this branch of the story so you're being sent to the courtyard now!{w} bye!"
                jump afternoon1_courtyard

            "The courtyard.":
                jump afternoon1_courtyard

    label afternoon1_courtyard:
        scene bg courtyard with dissolve:
            yalign 0.0
            xzoom 1.25

        play music birds_chirping volume 0.75

        "{i}You meander your way to the courtyard.{p}This is the only place where you'll find any sunlight throughout the duration of the conclave.{/i}"

        "{i}Being cooped up for the past few hours has already made you feel antsy, but the sun's rays always find a way to rejuvenate you.{/i}"

        "{i}As your eyes scan the courtyard, you see [l.name] under an arch reading a book and [b.name] sitting near the fountain.{/i}"

        $ bruce_first = False
        menu:
            "{i}Who do you want to talk to?{/i}"
            "[l.name]":
                jump courtyard1_leo

            "[b.name]":
                $ bruce_first = True
                jump courtyard1_bruce

    label courtyard1_bruce:
        show bruce neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        
        "{i}You approach [b.name] by the fountain. You know you've walked through his line of sight, but for some reason he seems to be ignoring you.{/i}"

        "{i}Finally you reach him. He pensively stares into the fountain.{/i}"

        $ talked = True
        menu:
            "{i}What do you do?{/i}"
            "Do nothing.":
                $ talked = False
                $ b.rel_change(-2)
                jump bruce_silence

            "\"Excuse me, [b.name]?\"":
                $ b.rel_change(2)
                jump bruce_silence

            "{i}[perspective_plant.name]{/i}: \"...\"" if perspective_plant in perspectives:
                jump bruce_silence

            "{i}[perspective_openminded.name]{/i}: \"So, about that conversation from earlier...\"" if b.mood >= 1 and perspective_openminded in perspectives:
                $ b.rel_change(3)
                jump bruce_talks

    label bruce_silence:
        if talked:
            "{i}He definitely heard you, but for some reason isn't responding to you.{/i}"

        "{i}He continues to sit in silence. Maybe he's reflecting on your conversation from earlier?{/i}"

        menu:
            "{i}Do you try again?{/i}"
            "Try to get his attention again.":
                $ b.rel_change(-3)
                jump bruce_annoyed

            "Do not.":
                $ b.rel_change(3)
                "{i}You decide to leave him alone so as to not disturb his meditation. Instead, you turn to [l.name].{/i}"
                hide bruce with dissolve
                jump courtyard1_leo

    label bruce_annoyed:
        show bruce angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        b.c "Could you please take a hint and leave me be? I am thinking about the upcoming voting session. You should be doing the same."

        hide bruce with dissolve

        "{i}[b.name] storms off to meditate elsewhere.{w} You suppose it's time to talk to Leo.{/i}"

        jump courtyard1_leo

    label bruce_talks:
        show bruce smiling:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        b.c "Ah, Cardinal [name]. It's good to see you again. How was your breakfast?"

        menu:
            b.c "Ah, Cardinal [name]. It's good to see you again. How was your breakfast?"
            "\"Fantastic!\"":
                $ b.rel_change(1)
                b.c "I'm happy to hear that. I hope you were able to grab a mango candy before Leo took them all..."
                jump bruce_exit

            "\"Could've been better.\"":
                $ b.rel_change(3)
                b.c "Ah, I'm sorry to hear that. It would seem Leo has hyperfocused on those damn candies and forgot to order {i}substantive{/i} food."
                b.c "...That being said, they are quite good. I hope you were able to grab one before he took the rest of the bowl."
                jump bruce_exit

    label bruce_exit:
        b.c "...{w}Well, I'll be on my way. I hope you're prepared yourself for the voting session this evening."

        hide bruce with dissolve

        "{i}[b.name] leaves the courtyard.{p}You turn and walk towards [l.name]{/i}"

        jump courtyard1_leo

    label courtyard1_leo:
        show leo neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}You approach [l.name] while he continues to read. As you get closer, you see that he is reading a book he published last year on John the Beloved.{/i}"

        "{i}You're generally familiar with Leo's work, but you're {b}extra{/b} familiar with this one.{/i}"

        "{i}You'd always felt a connection to the relationship between Jesus and John the Beloved, and it was reassuring to know others had similar views on their relationship in prayer.{/i}"

        if bruce_first:
            l.c "Cardinal [name]. Good afternoon. How was your conversation with [b.name]? Not as embarrassing as this morning, I hope."

            "{i}He continues flipping through his book.{/i}"

            l.c "No matter. Are you feeling prepared for this evening's voting session?"

        else:
            l.c "Cardinal [name]. Good afternoon. How may I help you? Are you feeling prepared for this evening's voting session?"

            "{i}He continues flipping through his book as he asks this.{/i}"

        menu:
            "{i}How do you respond?{/i}"
            "\"Voting session?\"":
                if early:
                    $ l.rel_change(-3)
                    jump leo_disbelief
                else:
                    jump leo_votingexp

            "\"What are you reading?\"":
                $ l.rel_change(2)
                jump leo_predebate

    label leo_disbelief:
        show leo concerned:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "You're kidding, right?"

        "{i}He scoffs at your question and continues flipping through his book.{/i}"

        show leo neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "I guess it could bear repeating again."

        jump leo_votingexp

    label leo_votingexp:
        if not early:
            l.c "Ah, I meant to discuss this with you this morning but we were...{w} encumbered by your outfit choice."
        
        "{i}Leo closes his book but keeps a finger on the page he was at.{/i}"

        l.c "I was trying to tell you two things earlier. The first, it seems, you've already figured out –– that we are sequestered here and thus can only visit the dining hall, quarters, and this courtyard during the conclave."

        l.c "The second was regarding the voting session. Every evening we will hold a voting session in the Sistine Chapel to determine who will claim the Papacy."

        l.c "Although votes aren't public, the tallies are. Hopefully your vote count will encourage you to pay more attention in conversation."

        l.c "Now that I think about it, we'll probably head to the voting session right after this."

        "{i}Leo opens his book again and continues flipping through it.{/i}"

        "{i}After a while, you ask:{/i} What are you reading?"

        jump leo_predebate

    label leo_predebate:
        show leo happy:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "Ah, this old thing? Just a book I put together last year on the {i}visceral, prayerful{/i} relationship between our Lord Jesus and his apostle, John the Beloved."

        show leo neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "Are you familiar with their story?"

        $ leo_positive = False
        menu:
            l.c "Are you familiar with their story?"
            "\"John the Beloved? Don't you mean John the {i}Apostle{/i}?\"":
                $ l.rel_set(1)
                jump leo_irritated

            "\"I'm actually quite fond of your work on this topic!\"":
                $ leo_positive = True
                $ l.rel_change(3)
                jump leo_debate

            "\"John the Beloved? I don't know if I'm clear on the details of that story.\"":
                $ l.rel_change(-2)
                jump leo_johnexp

    label leo_irritated:
        show leo angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "The {i}Apostle{/i}? How do you claim to be interested in prayer while misrepresenting the nature of their relationship? I'm beginning to doubt your commitment to the cloth entirely."

        "{i}Leo takes a deep breath.{/i}"

        jump leo_johnexp

    label leo_johnexp:
        show leo neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "John the Beloved. The disciple that Jesus loved. The apostle that never left his side."

        l.c "One of the seven fishermen that became fishers of men."

        l.c "I am of the opinion that John and our Lord's prayerful relationship was much stronger than that of His other disciples."

        l.c "Of course, the Church would be nothing without the appointment of Saint Peter as our first Pope, but our dear Lord Jesus had a completely different relationship with John."

        l.c "The intimacy of their prayer is the blueprint by which we should all model prayer in our own lives."

        jump leo_debate

    label leo_debate:
        if leo_positive:
            show leo happy:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            l.c "Ah, so you are familiar then! I'm overjoyed to hear about your interest in my work. What do you think of my analysis on the nature of their relationship?"
        else:
            l.c "Well, so now that you've heard the story, what do you think of my analysis on the nature of their relationship?"

        show leo neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        
        $ ans1 = False
        $ ans2 = False
        $ ans3 = False
        $ leo_plant = False
        $ engaged = False
        label leo_debate1_loop:
            show leo neutral:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            menu:
                l.c "{i}What do you think of my analysis on the nature of their relationship?{/i}"
                "\"I'm curious what you meant by their relationship being different from Peter's?\"" if not ans1:
                    $ engaged = True
                    $ ans1 = True
                    $ l.rel_change(2)
                    jump leo_question1
                
                "\"Are you sure 'the Beloved' refers to John?\"" if not ans2:
                    $ engaged = True
                    $ ans2 = True
                    $ l.rel_change(1)
                    jump leo_question2

                "\"I think I'd push back on the intimacy of their prayer.\"" if not ans3:
                    $ engaged = True
                    $ ans3 = True
                    $ l.rel_change(3)
                    jump leo_pushback

                "{i}[perspective_openminded.name]{/i}: \"I understand... I feel as if I've modeled their prayer in my own life already.\"" if engaged:
                    if ans1:
                        $ l.rel_change(5)
                    else:
                        $ l.rel_change(1)
                    jump leo_openminded1

                "{i}[perspective_unorthodox.name]{/i}: \"Could it be that others experienced a similar intimacy in prayer with our Lord?\"" if perspective_unorthodox in perspectives and engaged:
                    if ans3:
                        $ l.rel_change(7)
                    else:
                        $ l.rel_change(-1)
                    jump leo_unorthodox1

                "{i}[perspective_plant.name]{/i}: \"...\"" if perspective_plant in perspectives and engaged:
                    $ leo_plant = True
                    $ l.rel_set(0)
                    jump leo_furious

        label leo_question1:
            l.c "Ah, yes. Although I believe it's possible Saint Peter and our Lord shared prayer as we do, I do not believe their intimacy was like that of Jesus and John."

            l.c "John's relationship was... subtle. Deep. Personal. Visceral, but deeply spiritual."

            l.c "Isn't it beautiful how all those things can coexist?"

            jump leo_debate1_loop

        label leo_question2:
            show leo concerned:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)
            
            l.c "I understand there is some debate on whom exactly the Gospel is referring to when describing \"the disciple that Jesus loved,\" but other interpretations don't have the same... satisfaction."

            l.c "Given the descriptions of their closeness throughout the Gospel, how could it be anyone but John?"

            l.c "Some say the line might not even refer to an apostle but rather Mary Magdalene. Although this is possible, I firmly believe the nature of Mary's relationship with our Lord was fundamentally different than that of John's."

            jump leo_debate1_loop

        label leo_pushback:
            l.c "Oh really? So the moment they share at the Last Supper, one of our Lord's most vulernerable moments, meant that little to you?"

            l.c "That after the Supper, when referred to by Peter, that our Lord implied that He would save his beloved's soul?"

            show leo happy:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            "{i}Leo chuckles and shakes his head.{/i}"

            l.c "Maybe you have yet to find this intimacy through prayer. Perhaps you will find it here."

            jump leo_debate1_loop

        label leo_furious:
            show leo angry:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            l.c "Have you nothing to say at all? Not a thought rolling around inside your head?"

            "{i}[l.name] slams his book shut and stands up at once.{/i}"

            l.c "I cannot {i}believe{/i} you were even ordained if you have such little consideration for these stories. They are what drives us, they give us purpose and a reason to live."

            l.c "If you haven't learned anything from our Lord and his disciples, you have no place here and certainly not in the Papacy."

            "{i}[l.name] begins to storm off. Right before he leaves, he turns to you.{/i}"

            l.c "I hope you will have more to say the next time we meet."

            hide leo with dissolve

            "{i}Leo leaves you in the courtyard.{/i}"

            jump afternoon1_end

        label leo_openminded1:
            show leo happy:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            if ans1 or ans2 or ans3:
                l.c "I think that is correct my friend! From what I understand you are quite familiar with John's intimate style of prayer. Perhaps you and I could..."
            else:
                l.c "I think that is correct my friend! From what I understand you are quite familiar with John's intimate style of prayer..."

            "{i}He trails off again.{/i}"

            show leo neutral:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            l.c "Well, I truly enjoyed our conversation today. Thank you so much for talking with me about my book. Would you like this copy? I've made some notes in the margins which might assist your reading."

            menu:
                "{i}Leo offers you his book.{/i}"
                "Take it.":
                    $ l.rel_change(5)
                    l.c "Here you go! I hope you learn as much from it I did during our friendly discussion."
                    jump afternoon1_end

                "Tell him you already have a copy.":
                    $ l.rel_change(2)
                    if not leo_positive:
                        l.c "You already have a copy? Then why did you pretend you'd never heard of my book?"
                    else:
                        l.c "Ah, that's right! You'd said you were familiar with my work. No worries then, I can continue marking this copy up!"
                    "{i}Leo chuckles at himself.{/i}"
                    jump afternoon1_end

        label leo_unorthodox1:
            "{i}[l.name] becomes quiet. He looks pensively off into the distance.{w} After a while, he looks back up at you.{/i}"

            show leo happy:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)

            l.c "That is a fascinating insight, Cardinal [name]. Although I am certain of John's depth of prayer in communion with our Lord Jesus, the debate has almost always been about a singular beloved and never considered {i}multiple{/i} beloved..."

            l.c "I must consider this more. In my own life, I find myself with many a beloved partner in prayer... why couldn't that be the case with the Twelve? Or with others Jesus met in his travels?"

            l.c "Thank you for this my friend."

            menu:
                l.c "Thank you for this my friend."
                "{b}Gain Perspective{/b}: Prayerful Intimacy":
                    $ l.rel_set(3)
                    $ perspectives.append(perspective_intimate)

    label afternoon1_end:
        "{i}The bells chime again announcing it's time for the voting session to commence.{/i}" with hpunch
        if leo_plant:
            "{i}You hurry off to the foyer in search of directions. Next stop: the Sistine Chapel.{/i}"
        else:
            "{i}Leo stands and adjusts his cassock.{/i}"

            l.c "Well, I suppose we must get going. Thank you again for having this discussion with me. I won't forget what we've talked about today, and will share my thoughts with the other cardinals."

            l.c "Let us head to the voting session together. I hope you're ready."

            "{i}[l.name] pops another mango candy in his mouth. You walk together into the foyer in search of directions. Next stop: the Sistine Chapel.{/i}"

        jump voting1

    label voting1:
        scene bg sistinechapel with dissolve:
            center
            yzoom 2.25
            xzoom 2.25

        play music chapel

        "{i}You've made it.{/i}"

        "{i}The Sistine Chapel, one of the most beautiful buildings in the history of the world.{/i}"

        "{i}Despite your general lack of interest for the more pageantrous elements of the Church, you have always admitted a soft spot for the Chapel.{/i}"

        "{i}One by one the cardinals file in from the bus outside. They're really trying hard to keep you sequestered –– you never even got to see the bus driver.{/i}"

        "{i}Strangely enough, as you file into your seat, a flash blinds you.{w} The press.{/i}"

        # "{i}Sunlight spills into the chapel from outside.{/i}"

        "{i}You were under the impression that you were done contacting the outside world the moment you stepped foot into Casa Santa Marta. You didn't expect to see anyone until it was all over.{/i}"

        "{i}For a moment, this glimpse into the outside world relaxes you. The world didn't stop spinning because you've been in here.{/i}"

        show leo neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        "{i}This feeling quickly turns to a renewed claustrophobia as [l.name] stands before the cardinals and addresses the press:"

        l.c "{size=*1.5}Extra, omnes.{/size}" with hpunch

        "{i}The press is escorted out and [l.name] shuts the door to the chapel.{/i}"
        
        hide leo with dissolve

        "{i}Alone again.{/i}"

        "{i}You feel a familiar anxiety start to creep across your body. The bus ride was fine, but suddenly your seat feels like it's on a ship in rough waters.{/i}"

        "...ugghhhh{p}{i}You audibly groan.{/i}"

        "{i}You shoot up straight in your seat and look around to make sure no one heard. You have got to get yourself under control.{/i}"

        if b.mood >= 3:
            "{i}You see [b.name] look up at you from across the chapel. He looks as concerned as you are.{/i}"
        elif b.mood == 2:
            "{i}You see [b.name] look up at you from across the chapel. He immediately looks back down at his ballot, writing furiously.{/i}"
        else:
            "{i}You see [b.name] look up at you from across the chapel. He frowns disapprovingly and looks back down at his ballot.{/i}"

        "{i}Suddenly, you hear a voice in your head –– Roman, your old friend.{/i}"

        show roman happy with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        r.c "You've got this, [name]. You were born for this. You can't do anything about the voting session, just write your name down and wait for it to be over. Deep breaths, okay?"

        "{i}This memory relaxes you. You finally feel well enough to pick up your pen and scribble your own name down on your ballot.{/i}"

        scene bg black with dissolve

        scene bg sistinechapel with dissolve:
            center
            yzoom 2.25
            xzoom 2.25

        "{i}The voting has ended and the ballots have been tallied.{/i}" 

        show christine with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)
        
        "{i}You recognize [c.name] as the cardinal reading out the counts. You should really look for them after the session is over to reconnect...{/i}"

        c.c "The results of the first ballot are..."

        if l.mood < 2:
            c.c "[b.name]: 28 votes.{p}Cardinal Leo: 20 votes.{p}[c.name]: 26 votes.{p}Cardinal [name]: 20 votes."

        elif l.mood >= 2:
            c.c "[b.name]: 23 votes.{p}Cardinal Leo: 10 votes.{p}[c.name]: 21 votes.{p}Cardinal [name]: 40 votes."

        c.c "Other cardinals: 6 votes."

        hide christine with dissolve 

        "{i}[c.name] takes the ballots into the next room to burn them.{/i}"

        show leo neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)

        l.c "My cardinals, this concludes the first ballot. None has earned the requisite 67 votes, so we will adjourn for the evening and meet again tomorrow."

        l.c "Have a good night. Pray well. Thank you."

        hide leo with dissolve

        "{i}You're filed back out to the busses. As you climb onto the bus, you see the black smoke billowing from the chapel.{/i}"

        "{i}Maybe tomorrow...{/i}"

        jump evening1

    label evening1:
        scene bg foyer with dissolve:
            center
            xzoom 1.25

        play music fireplace

        "{i}You file back into the foyer of Casa Santa Marta. Most of the other cardinals head up to their quarters, but you notice a few head towards the dining hall and the courtyard.{/i}"

        menu:
            "{i}Where would you like to go for the evening?{/i}"
            "The quarters.":
                jump evening1_quarters

    label evening1_quarters:
        scene bg quarters with dissolve

        "{i}You climb the stairs into the cardinal's quarters. As you reach the top of the stairs, you see [b.name] leaning against the door to his room down the hall from yours, sulking.{/i}"

        menu:
            "{i}What do you do?{/i}"
            "Greet him.":
                $ b.rel_change(2)
                jump bruce_greet

            "Walk towards your room.":
                $ b.rel_change(-1)
                jump bruce_stop

            "Stare at him from across the hall.":
                $ b.rel_change(1)
                jump bruce_stare

    label bruce_greet:
        "{i}[b.name] looks away as you call out to him.{/i}"
        menu:
            "{i}What do you do?{/i}"
            "Greet him again.":
                $ b.rel_change(2)
                jump bruce_eveningconvo

            "Walk towards your room.":
                $ b.rel_change(-1)
                jump bruce_stop

    label bruce_stop:
        "{i}You start walking towards your room. Just as you reach your door, you hear him call out to you.{/i}"

        b.c "Cardinal––"

        "{i}You whip around to look at him and suddenly he's five inches from your face.{w} He must've started walking towards you, but you didn't even hear him and now you're closer than you've ever been.{/i}"

        if b.mood >=2:
            show bruce embarrassed with dissolve:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)        

            "{i}Although you're face to face, he doesn't seem uncomfortable. You stare into each others' eyes for a moment until he turns around and backs up.{/i}"
        else:
            show bruce neutral with dissolve:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)        

            "{i}He immediately turns and backs away from you.{/i}"
        
        "{i}...did you just see him blush?{/i}"

        jump bruce_eveningconvo

    label bruce_stare:
        "{i}You stand at the top of the stairs and study him as he leans on his door. He notices you staring and turns his head away from you.{/i}"

        menu:
            "{i}What do you do?{/i}"
            "Greet him.":
                $ b.rel_change(1)
                jump bruce_greet

            "Walk towards your room.":
                $ b.rel_change(-1)
                jump bruce_stop

    label bruce_eveningconvo:
        show bruce neutral with dissolve:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        "{i}Silence lingers in the air for a moment. Bruce breaks the ice.{/i}"

        b.c "...congratulations on your votes..."

        "{i}You can tell he's hurt by the results from the voting session.{/i}"

        b.c "I figured you'd get a decent share of the votes, but I guess I just wasn't expecting that..."

        b.c "..."

        show bruce angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "How am I to move on in the face of such adversity? How can I, {i}how can I{/i}? I've devoted my entire life to this." 
        
        b.c "I've sacrificed everything; my friends, my family, my livelihood in pursuit of––"

        "{i}He stops himself. He seems to be wondering why he's sharing this information with you.{/i}"

        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        "{i}After a moment, he gives a dismissive wave.{/i}"

        b.c "Ah, would you even understand? Your ministry has been challenging, but what do you know of the sanctity of prayer? The requisite flair to engage the populus?"

        $ intimate_used = False
        $ engaged = False
        $ ans1 = False
        $ ans2 = False
        $ ans3 = False

        jump bruce_debate

    label bruce_debate:
        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        menu:
            b.c "{i}What do you know of the sanctity of prayer?{/i}"
            "\"How dare you say that about me!\"" if not ans1:
                $ ans1 = True
                $ engaged = True
                $ b.rel_change(-3)
                jump bruce_apology

            "\"Tell me more. Why do you feel I misunderstand the cloth?\"" if not ans2:
                $ ans2 = True
                $ engaged = True
                $ b.rel_change(1)
                jump bruce_exp

            "\"Maybe we should pray together so I can show you...?\"" if not ans3 and (ans1 or ans2):
                $ ans3 = True
                $ engaged = True
                if b.mood >= 2:
                    $ b.rel_change(3)
                else:
                    $ b.rel_change(-1)
                jump bruce_comeon

            "{i}[perspective_unorthodox.name]{/i}: \"Must we have this pageantry to engage the populus? Where are they now?\"" if engaged:
                $ b.rel_change(3)
                jump bruce_unorthodox

            "{i}[perspective_plant.name]{/i}: \"...\"" if perspective_plant in perspectives and engaged:
                $ b.rel_change(1)
                jump bruce_plant

            "{i}[perspective_intimate.name]{/i}: \"On the contrary, Bruce. I understand the sanctity of prayer quite viscerally.\"" if perspective_intimate in perspectives and engaged:
                $ intimate_used = True
                $ b.rel_set(3)
                jump bruce_intimate

    label bruce_apology:
        show bruce embarrassed:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        "{i}[b.name] recoils from your response. He didn't seem to have expected you to react in that way.{/i}"

        b.c "I'm... sorry. Stakes are high and I occasionally lose my temper. I shouldn't have said that of you. Please forgive me."

        menu:
            "{i}What do you do?{/i}"
            "Forgive him.":
                $ b.rel_change(4)
                jump bruce_forgiven

            "Do not.":
                $ b.rel_change(1)
                jump bruce_notforgiven

    label bruce_exp:
        show bruce angry:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "Your devotion to simplifying our aesthetics seems... misplaced. Couldn't you be spending this energy on using our aesthetics to draw more people in and save them?"

        "{i}You pause and consider what he's said before responding.{/i}"

        "...But [b.name], is the purpose of our ministry to be salespeople? Aren't we meant to be something more?{p}Isn't prayer supposed to mean something more?"

        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        "{i}[b.name] becomes silent and considers what you have said to him.{/i}"

        jump bruce_debate

    label bruce_comeon:
        if b.mood >= 2:
            show bruce embarrassed:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)        

            "{i}[b.name]'s eyes become wide. His face becomes flushed as he looks away from you to try and hide his emotions.{/i}"
        else:
            "{i}[b.name] gives you a puzzled look.{/i}"

        b.c "I... I don't think that would be appropriate... {w}{size=*0.5}not yet anyway...{/size}"

        jump bruce_debate

    label bruce_forgiven:
        show bruce smiling:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "Thank you, [name]. Your understanding will not go forgotten."

        jump bruce_debate

    label bruce_notforgiven:
        show bruce embarrassed:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "...I understand, Cardinal [name]. I hope we can come to an understanding..."

        jump bruce_debate

    label bruce_unorthodox:
        "{i}Bruce opens his mouth as if to say something in retort but stops himself. He looks up and down the dark empty hall.{/i}"

        show bruce embarrassed:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "...But is that really the same thing? Isn't it important to keep us from the rest of the world to reduce outside influences?{w} What if someone was bribed?"

        "{i}You reply{/i}: Couldn't someone have been bribed {i}before{/i} the conclave?{w} And wasn't the press at the voting session earlier?"

        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "I suppose... Let's hope not...."

        show bruce smiling:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "Thank you for sharing your perspective with me. I will meditate on this as I rest tonight."

        jump day1_end

    label bruce_plant:
        "{i}[b.name] sits and waits for your response.{w} When he realizes no response is coming, he speaks up.{/i}"

        jump day1_end

    label bruce_intimate:
        show bruce smiling:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        "{i}[b.name] lets out a hearty chuckle. You've never seen him react like this before.{/i}"

        b.c "Oh {i}really{/i}? You understand it {i}viscerally{/i}?"

        "{i}You recall your conversation with Leo earlier and respond.{/i}{w} Of course I would! One of my biggest inspirations for prayer is the delicate intimacy of John the Beloved."

        show bruce flirting:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        "{i}[b.name]'s eyebrows raise at you.{/i}"

        b.c "John the Beloved... [l.name] loves his story. His relationship with our Lord is one I hold very close to my heart as well. I suppose if your approach to prayer is like that..."

        "{i}He contemplates for a moment.{/i}"

        show bruce smiling:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "Perhaps I misjudged you, Cardinal [name].{w} To be honest, I've been concerned that our visions were at odds or a while. It's reassuring to know you have this perspective."

        b.c "Very well. I will support you in your bid for the Papacy. You can count on me to help you find the requisite votes.{w} It has to be one of us, right?"

        jump day1_end

    label day1_end:
        show bruce neutral:
            ypos 0.1
            xpos 0.3
            xysize (750, 750)        

        b.c "Ah, I'm sorry for getting like this. It's late and I haven't had a chance to pray on what occurred earlier... maybe I will turn in early and relieve this pressure."

        "{i}[b.name] turns and heads towards his door.{w} He opens his door and turns to you.{/i}"

        if intimate_used:
            show bruce flirting:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)        

            b.c "...Maybe you should come by my room tomorrow night.{w} If the disciple that Jesus loved means this much to you, maybe we should pray on that togther."
        elif b.mood >= 2:
            show bruce smiling:
                ypos 0.1
                xpos 0.3
                xysize (750, 750)        

            b.c "Perhaps next time you can join me and we can relieve this pressure together..."
        else:
            b.c "Have a restful night."

        hide bruce with dissolve

        "{i}[b.name] shuts the door behind him.{/i}"

        "{i}You look up and down the hall.{p}No one else is out. Better head into your room to get some rest.{/i}"

    return
