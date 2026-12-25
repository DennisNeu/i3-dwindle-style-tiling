import i3ipc

def on_focus(i3, event):
    window = i3.get_tree().find_focused()
    print(window)
    if window is None or window.floating in (True, "auto_on", "user_on"):
        return

    print(window.rect.width, window.rect.height)
    # Your turn: choose a split and send it to the window.

    if window.rect.width > window.rect.height:
        i3.command("split h")
    else:
        i3.command("split v")

i3 = i3ipc.Connection()
i3.on(i3ipc.Event.WINDOW_FOCUS, on_focus)
i3.main()