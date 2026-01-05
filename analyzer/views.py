from django.shortcuts import render

def index(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        words = len(text.split())
        characters = len(text)
        reading_time = words // 3

        return render(request, 'analyzer/index.html', {
            'text': text,
            'words': words,
            'characters': characters,
            'reading_time': reading_time,
            'result': True
        })

    return render(request, 'analyzer/index.html')

