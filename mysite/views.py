from django.http import HttpResponse
from django.shortcuts import render
from django.http import HttpResponse


def home(request):

    return render(request, 'index.html')


def analyze(request):
    # here we are taking the text form textarea
    text = request.GET.get('text', 'default')
    #getting the operation value
    operation = request.GET.get('operation')
    if text == "":
    
        return render(request, 'notext.html')

    if operation is None:

        return render(request, "error.html")

    analyzed = ""
    purpose = ""

    if operation == "removepunc":

        punctuation = '''!`()-[]{};:'"\,<>./?@#$%^&*_~'''

        for char in text:

            if char not in punctuation:

                analyzed += char

        purpose = "Remove Punctuation"

    elif operation == "fullcaps":

        analyzed = text.upper()

        purpose = "Convert To UPPERCASE"

    elif operation == "newlineremover":
    
        for char in text:

            if char == "\n" or char == "\r":

                analyzed += " "

            else:

                analyzed += char

        purpose = "Remove New Lines"

    elif operation == "extraspaceremover":

        for i in range(len(text)):

            if i == len(text) - 1:

                analyzed += text[i]

            elif text[i] == " " and text[i + 1] == " ":

                pass

            else:

                analyzed += text[i]

        purpose = "Remove Extra Spaces"

    elif operation == "capitalize":

        analyzed = text.title()

        purpose = "Capitalize Text"

    elif operation == "charcount":

        analyzed = len(text)

        purpose = "Character Count"

    elif operation == "wordcount":

        analyzed = len(text.split())

        purpose = "Word Count"

    elif operation == "reversetext":

        analyzed = text[::-1]

        purpose = "Reverse Text"

    params = {

        'purpose': purpose,

        'analyzed_text': analyzed
    }

    return render(request, 'analyze.html', params)
