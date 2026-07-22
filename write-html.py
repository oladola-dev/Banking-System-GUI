import webbrowser

f = open("my-html-page.html", "w")
message = "<h1> Hello World </h1>"
f.write(message)

f.close()

#How to open HTML directly from the server in PYTHON
webbrowser.open_new_tab("my-html-page.html")