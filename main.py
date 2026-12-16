
import geodepy

geodepy.name = "Quotes"
geodepy.id = "occularpixel.quotes"
geodepy.desc = "A random quote button for Geometry Dash."
geodepy.version = "v1.0.0"
geodepy.developer = "OccularPixel"
geodepy.geode = "6.1.0"

geodepy.gd = {
    "win": "2.2091",
    "mac": "2.2091",
    "android": "2.2091",
    "ios": "2.2091",
}


@geodepy.on_menu
def main_menu():
    geodepy.info_button(
        text="Quote",
        id="quotes-main-menu-button",
        parent="bottom-menu",
        on_click=show_quote,
    )


@geodepy.on_menu
def pause_menu():
    geodepy.info_button(
        text="Quote",
        id="quotes-pause-menu-button",
        parent="custom",
        parent_id="right-button-menu",
        page_layer_id="mainlayer",
        page_layer_class="PauseLayer",
        on_click=show_quote,
    )


@geodepy.on_click
def show_quote():
    quotes = [
        "Keep building cool mods!",
        "Geometry Dash never gets easier.",
        "One more attempt.",
        "Practice makes progress.",
        "You found the secret quote button!",
        "Stay determined.",
        "Don't let the spikes win.",
        "Another day, another level.",
        "Tuff Quote 2.",
        "Never give up!",
        "Every attempt brings you closer.",
        "Failure is just another step toward success.",
        "Your hardest level today might be your easiest tomorrow.",
        "Don't stop until you're proud.",
        "Progress takes patience.",
        "Believe in yourself, even when the level doesn't.",
        "You are capable of more than you think.",
        "Small improvements lead to big victories.",
        "Keep going. Your future self will thank you.",
        "The only impossible level is the one you never attempt.",
        "Great things take time.",
        "Your limits are further away than you think.",
        "Every expert was once a beginner.",
        "Turn frustration into determination.",
        "Don't let one bad run ruin your day.",
        "Consistency beats perfection.",
        "Make every attempt count.",
        "You don't need luck when you have practice.",
        "Be better than you were yesterday.",
        "The best time to start was yesterday. The next best time is now.",
        "A new best is always possible.",
        "One percent better is still better.",
        "Your dedication defines your progress.",
        "Keep your focus. Ignore the distractions.",
        "Dream big. Practice harder.",
        "The road to success is paved with failed attempts.",
        "You can't improve if you give up.",
        "Every click is a chance.",
        "Stay calm and trust your muscle memory.",
        "You have survived every difficult attempt so far.",
        "Create something you're proud of.",
        "Your ideas deserve to exist.",
        "Don't wait for inspiration. Start creating.",
        "Every great creator started somewhere.",
        "Build it, test it, improve it.",
        "A simple idea can become something amazing.",
        "Don't be afraid to experiment.",
        "The best mods start with curiosity.",
        "Make something that makes someone smile.",
        "Your next project could be your best one.",
        "Debugging is just problem-solving in disguise.",
        "Every bug has a solution.",
        "If it doesn't work, learn why.",
        "Good code is built one improvement at a time.",
        "Keep experimenting. Keep learning.",
        "The compiler is not your enemy.",
        "Errors are clues, not dead ends.",
        "A great developer never stops learning.",
        "Turn your imagination into reality.",
        "Build something nobody has seen before.",
        "The cube has no idea how many attempts you've made.",
        "Spikes are temporary. Victory is forever.",
        "99% is still progress.",
        "The soundtrack knows when you're about to die.",
        "You didn't die. You learned where not to go.",
        "That was definitely a lag spike.",
        "Practice mode is a lifestyle.",
        "The attempt counter is just a number.",
        "You were one frame away. Probably.",
        "The hitbox is innocent. Trust me.",
        "Don't trust the triple spike.",
        "The hardest demon is opening the editor.",
        "Your ship skills are being tested.",
        "Another attempt? Obviously.",
        "The level isn't impossible. You're just warming up.",
        "The wave demands precision.",
        "The cube demands sacrifice.",
        "The robot believes in you.",
        "The spider says teleport responsibly.",
        "Never underestimate a two-star level.",
        "The real demon was the lag all along.",
        "You can do this. The level is just pixels.",
        "Stay determined, stay focused, stay alive.",
        "A thousand attempts start with one click.",
        "Your next run could be the winning run.",
        "Don't count the attempts. Count the improvements.",
        "The only way out is through.",
        "Even the longest level eventually ends.",
        "Your progress is worth celebrating.",
        "Take a break. Come back stronger.",
        "You are not stuck. You are learning.",
        "Keep your standards high and your expectations realistic.",
        "Make mistakes, learn, repeat.",
        "Greatness is built through repetition.",
        "You don't have to be the best. Just keep improving.",
        "One day, this level will feel easy.",
        "Keep building. Keep creating. Keep improving.",
        "Never let a difficult level decide your limits.",
        "Today is another opportunity for a new best.",
        "Tuff quote.",
        "Thanks for using Quotes!",
    ]

    quote_index = geodepy.random_int(0, 99)
    quote = quotes[quote_index]
    geodepy.alert("Quote", quote, "Alright")


@geodepy.on_load
def on_load():
    geodepy.log("Quote mod loaded successfully!")
