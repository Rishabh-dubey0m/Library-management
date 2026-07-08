from django.shortcuts import render
from django.http import HttpResponse
from notice_board.models import Notice


def notice(request):
    data = Notice.objects.all()
    notice = {"details":data}
    return render(request,'notice_board/notice_board.html',context=notice)


