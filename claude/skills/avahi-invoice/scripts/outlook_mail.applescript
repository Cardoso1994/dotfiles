-- Creates an Outlook message to accounts@avahi.ai with a PDF attached.
-- Usage: osascript outlook_mail.applescript /abs/file.pdf "Subject" "Body" MODE
-- MODE is "draft" (opens the message window, does not send) or "send".
-- UNTESTED as of creation: run in draft mode first and check the result.
on run argv
    set pdfPath to item 1 of argv
    set theSubject to item 2 of argv
    set theBody to item 3 of argv
    set mode to item 4 of argv
    tell application "Microsoft Outlook"
        set msg to make new outgoing message with properties {subject:theSubject, plain text content:theBody}
        make new recipient at msg with properties {email address:{address:"accounts@avahi.ai"}}
        make new attachment at msg with properties {file:POSIX file pdfPath}
        if mode is "send" then
            send msg
        else
            open msg
            activate
        end if
    end tell
end run
