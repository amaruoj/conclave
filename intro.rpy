# this file contains the code for the intro of P2
# starts at the very beginning, ends before you meet Roman

label intro:

    scene bg black

    "This is it."

    "You finally made it."

    "After years of backbreaking work to become a cardinal, it’s finally time."

    "The old Pope passed in his sleep last week. The papal conclave is here."

    "Is it a little morbid to say you’ve been waiting for this moment for a while?"

    "Doesn’t matter. You’re here for one thing, and one thing only."

    "To become the next Pope of the Catholic Church."

    "Sure, you’ve got plans to make positive change."

    "Your life, your ministry, your experiences – especially after your ordination as cardinal – have turned you into someone with a clear vision of how the Church can be a force for good in the world."

    "But also, as Pope, you can have prayer sessions with priests from all over the world!"

    "And this conclave is just the beginning."

    "Despite your excitement, you also feel a tightness creep across your body. What if the other cardinals don’t like your perspectives? What if they already have the favor of others and will get the Papacy before you?"

    "{b}{i}What if no one wants to have a prayer session with you???{/b}{/i}"
    
    play sound car_start_short

    queue sound crowd_cheer loop fadein 0.5 volume 0.1

    scene bg car:
        xzoom 1.5 yzoom 1.5

    "You are being driven directly from the airport and haven’t been able to see anything but the back of the headrest ahead of you for the past hour. The streets of Rome fill with people clamoring to see you and the dozens of other cardinals meeting in the Vatican."

    "The frenzy in the atmosphere is infectious, but you try to not let it get the best of you."

    "Although, admittedly, it’s not doing anything for your nerves."

    "The driver is getting antsy with how crowded the streets are and keeps bouncing their left leg, rocking the car. You’re not usually one to get carsick, but this with your nervousness is really making you nauseous."

    menu:
        "What do you tell the driver?"

        "\"So, is this the first time you’ve driven during the conclave?\"":
            jump driver_1

        "Clear your throat loudly.":
            jump driver_2

        "Say nothing.":
            jump driver_3

    label driver_1:
        "The driver definitely heard you, but is trying to not reply, probably because they were told to do so by some administrator trying to keep up the mystery of the conclave."

        "You really dislike being thought of as untouchable, and the mysteriousness of the conclave just exacerbates that."

        "You’re just a person, a human being, just like your driver."

        "..."

        "Or maybe your Italian is just a little rusty."

        "His leg doesn’t stop bouncing so you wait a beat and ask again."

        d "–! Sorry, I thought we weren’t supposed to talk to you guys on account of the sequestering and stuff. Ya know, this whole conclave business is super secretive, I feel like it’s gotten crazier every single time."

        d "Yeah, I’ve driven in the past, but like I said it just gets crazier and crazier. The streets are more packed, security’s tighter, and for what? Ruining the city and putting everyone’s lives on hold just for a few old coots to –"

        "He catches himself. Finally, his leg stops bouncing."

        d "Yeah, as you can tell I ain’t really a man of God like you, Father. Probably why they picked me for this, as I’m as unbiased as someone can be!"

        "You want to say something in response but are still recovering from the nausea."

        jump driver_done

    label driver_2:
        "His leg doesn’t stop bouncing so you wait a beat and clear your throat even louder."

        "The driver immediately stops bouncing his leg. You catch him glancing at you in the rearview mirror, and starts tapping his left index finger on the steering wheel."

        "This still bothers you, but is much more manageable than the rocking car, so you let it slide and try to focus on the car seat headrest in front of you."

        jump driver_done

    label driver_3:
        "The silence in the car is deafening, and somehow seems louder than the crowd outside. The bouncing gets stronger and stronger, rocking increasingly more as traffic slows to a complete standstill."

        "You try to control yourself but it’s too much. You dry heave in the backseat – how embarrassing. You look like a cat hacking up a hairball."

        "Definitely can’t be doing this in front of the other cardinals. They might not want to pray with you."

        d "Woah, woah, are you okay back there? I can’t have you throwin’ up, they’ll bury me alive in the walls of the Sistine Chapel!"

        "Your head is swimming, but he finally stops bouncing his leg."

        d "Nah, I’m just kidding, I know I’m not good enough for the Sistine Chapel. Maybe they’d just string me up on one of those fountains in Saint Peter’s Square."

        "You want to say something in response but are still recovering from the nausea."

        jump driver_done

    label driver_done:
        d "So, uh, what’s your deal? You ain’t really wearin’ Pope-y clothes. You change when you get to Casa Santa Marta, yeah? What do you do, where’re you from?"

    python:
        name = renpy.input("What is your cardinal's name? Type below.")

        name = name.strip() or "Miku"

    "Ah, then it's great to meet you, Cardinal [name]! And you did your ministry in Brazil, you said? I think I had an uncle that had a layover at the airport there on holiday a few years back, said it was nice."

    d "Nothing like Rome, though. Lived here all my life, never thought about leaving. Too much to see, too much to do, all the friends and family and...."

    "You engage in polite conversation until you reach your destination –– Casa Santa Marta in the Vatican City, in the shadow of Saint Peter’s Basilica."

    "You feel your heart climb into your throat as you pull into the entrance."

    d "Good luck. I don’t know what you’ve got planned, but I know it’s gonna be a long and lonesome couple of days for ya."

    "Long, certainly. Lonesome, hopefully not."

    d "I’ll keep an eye out for you on the TV, maybe you’ll be the one out on that balcony of Saint Peter’s!"

    stop sound fadeout 1.0

    play music birds_chirping volume 0.25

    scene bg sunshine:
        xzoom 1.5 yzoom 1.5

    "As you step out of the car, the sunlight blinds you."

    # "You almost forgot the warmth of the sun’s rays."

    "The suns rays instantly warm your face. For a moment you forget the journey you're about to embark on."

    "Just as you begin to get comfortable, you realize you’ve already been ushered inside."

    stop music

    return
