let water = localStorage.getItem("water") || 0;
const messages = [
    "💖 You are amazing!",
    "🌸 Keep taking care of yourself.",
    "✨ One sip closer to your goal!",
    "🦋 Keep shining.",
    "💕 Don't forget how special you are."
];
water = Number(water);

document.getElementById("counter").innerText =
    water + " / 2000 ml";

document.getElementById("progressBar").value =
    water;


function addWater() {
document.getElementById("message").innerText =
    messages[Math.floor(Math.random() * messages.length)];
    water += 250;

    if (water > 2000) {
        water = 2000;
    }

    localStorage.setItem("water", water);

    document.getElementById("counter").innerText =
        water + " / 2000 ml";

    document.getElementById("progressBar").value =
        water;
    if (water === 2000) {

    alert(
`🎉 Congratulations!

You reached your water goal today! 💧

I'm proud of you ❤️

Love,
Sevan`
    );

}
}


function openLetter() {

    alert(
`Happy Birthday 🎂❤️

Dear Sis,

This little app was made especially for you.

Drink water.
Stay healthy.
Keep smiling.

Love,
Sevan ❤️`
    );

}
function enableNotifications() {

    Notification.requestPermission()
        .then(function(permission){

            if(permission === "granted"){

                new Notification(
                    "💖 Drops of Love",
                    {
                        body: "Notifications enabled successfully!"
                    }
                );

            }

        });

}
setInterval(function(){

    if(Notification.permission === "granted"){

        new Notification(
            "💧 Drops of Love",
            {
                body: "Time to drink some water ❤️"
            }
        );

    }

}, 3600000);