$(document).ready(function() {
    var $textarea = $('textarea[name=text]');
    if ($textarea.length) {
        var $counter = $('<small class="muted counter"></small>').insertAfter($textarea);
        function update() {
            $counter.text($textarea.val().length + ' симв.');
        }
        $textarea.on('keyup', update);
        update();
    }
});
