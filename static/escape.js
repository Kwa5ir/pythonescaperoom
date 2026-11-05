$(function () {
    $(".story-part").hide().first().show();
    register_clickhandler();
    load_rooms();
    //$("#message").hide();
    $("#end").hide();
});

var room = -1;
var level = -1;
var hints;
var level_counter = 0;
var hint_counter = 0;

function register_clickhandler() {

    $(document).on("click", ".story-next", function () {
    const currentPart = $(this).closest(".story-part");
    const nextPart = currentPart.next(".story-part");

    if (nextPart.length) {
        currentPart.hide();
        nextPart.show();
    }
    });

    $(document).on("click", ".story-back", function () {
    const currentPart = $(this).closest(".story-part");
    const previousPart = currentPart.prev(".story-part");

    if (previousPart.length) {
        currentPart.hide();
        previousPart.show();
    }
    });
    $(document)
        .off("click.roomPanels", ".room-panel__toggle")
        .on("click.roomPanels", ".room-panel__toggle", function () {
            const button = this;
            const wasOpen = button.getAttribute("aria-expanded") === "true";

            // Beide Panels schließen
            document.querySelectorAll(".room-panel__toggle").forEach((item) => {
                item.setAttribute("aria-expanded", "false");
            });

            document.querySelectorAll(".room-panel__content").forEach((item) => {
                item.hidden = true;
            });

            // Nur das angeklickte Panel öffnen, falls es vorher geschlossen war
            if (!wasOpen) {
                button.setAttribute("aria-expanded", "true");
                document
                    .getElementById(button.getAttribute("aria-controls"))
                    .hidden = false;
            }
    });

    $("#btn_submit").click(function () {
        upload();
    });
    $("#btn_hint").click(function () {
        show_hint();
    });
    $("#message").click(function (e) {
        if (e.target.matches('.messageitem')) {
            console.log("close");
            $(e.target).remove();
        }
    });
    $("#load").click(function () {
        notify("Lade Räume...", false, false, "SHORT");
        console.log("loading rooms...");
        var deferreds = [];
        $("input.room:checked").each(function (elem) {
            room_name = ($(this).val());
            deferreds.push(
                $.post("/rooms/" + room_name, function (data) {
                    console.log("room loaded: ", room_name);
                    //console.log(data);
                })
            );
        }).promise().done(function () {
            $.when.apply($, deferreds).done(function () {
                show_loaded_rooms();
                next_room(); //i.e. the first one
            });
        });
    });
    $("#btn_exit").click(function () {
        leave_game();
    });
}

function leave_game() {
    window.location.href = "/";
}


function load_rooms() {
    $.get("/rooms/available", function (data) {
        data.forEach(function (item, index) {
            $("#rooms").append("<input type='checkbox' class='room' id='"+item+"' value='" + item + "'><label for='"+item+"'>"+item+"</label><br>");
        });
    });
}

function show_loaded_rooms() {
    $("#game").show();
    $("#play").show();
    $("#load_rooms").hide();
    $.get("/rooms", function (data) {
        notify("Räume geladen: " + data.room_names, true, true, "SHORT")
    });
}

function next_room() {
    room++;
    $.get("/rooms/" + room,
        function (room_data) {
            level = -1;
            show_room_data(room_data);
            next_level();
        }).fail(
            function (data) {
                console.log("no more rooms");
                end_game();
            }
        );
}

function notify(message, replace=false, fadeout=true, duration="LONG") {
    console.log(message)
	if(replace){
		$("#message").empty();
	}
	
	let p = $(document.createElement("p"));
	p.html(message);
	p.addClass("messageitem")
	$("#message").append(p)
	
    timeout = (duration == "SHORT")? 400 : 2700

    if (fadeout) {
		p.fadeTo(500, 1).delay(timeout).fadeTo(500, 0, function(){p.remove()});
    }
    else {
        p.fadeTo(500, 1)
    }
}

function show_hint() {
    displayed_number_of_hints = $("#hints li").length
    if (displayed_number_of_hints < hints.length) {
        $("#hints").append("<li>" + hints[displayed_number_of_hints] + "</li>");
        $("#hints").show();
        hint_counter++;
    }
    else {
        notify("Keine weiteren Hinweise.");
    }
}

function next_level() {
    level++;
    $.get("/rooms/" + room + "/levels/" + level, function (level_data) {
        show_level(level_data);
        level_counter++;
    }).fail(function () {
        next_room();
    });
}

function show_room_data(data) {
    $("#room").text(data.room_name);
    $("#author").text(data.author);
    $("#levels").text(data.levels);
}

function show_level(data) {
    $("#level").text(level + 1);
    $("#task-description").empty();
    $("#story-text").empty();
    $("#zeitkern-content").empty();
    $("#tagebuch-content").empty();
    $("#hints").empty().hide();
    $("#author").text(data.author);
    // TAsk 
    data.tasks.forEach(function (item, index) {
        $("#task-description").append("<li>" + item + "</li>")
    });
    // Story
    data.story_messages.forEach(function (item) {
    $("#story-text").append(item);
    });
    // TimeCore
    data.status_timecore.forEach(function (item) {
    $("#zeitkern-content").append(item);
    });
    // diary
    data.status_diary.forEach(function (item) {
    $("#tagebuch-content").append(item);
    });

    hints = data.hints;
}

function end_game() {
    $("#play").hide();
    $("#task-description").empty();
    $("#story-description").empty();
    $("#end_game_message").html("Du hast " + level_counter + " Level gemeistert und " + hint_counter + ' Tipp(s) benötigt.<br><a href="/"><button type="button" class="start-button btn btn-primary">Ein neues Spiel starten</button></a>')
    $("#end").show();
    notify("Das Spiel ist zu Ende.")
}

function upload() {

    var form = document.getElementById("upload");
    var formData = new FormData(form);
    $.ajax({
        type: "POST",
        enctype: "multipart/form-data",
        url: "/rooms/" + room + "/levels/" + level + "/solve",
        data: formData,
        processData: false,
        contentType: false,
        cache: false,
        success: function (data) {
            show_result(data);
        }
    });
}

function show_result(result) {
    if (result.correct) {
        notify("Deine Lösung ist: <b>" + result.solution + "</b>.<br>Juhu, das war <b>richtig</b>!<br> Neuer Tagebucheintrag verfügbar");
        next_level();
    }
    else {
        notify("Deine Lösung ist: <b>" + result.solution + "</b>.<br>Das ist leider <b>falsch</b>.");
    }
}