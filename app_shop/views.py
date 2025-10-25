from django.shortcuts import render, HttpResponse
from django.core.mail import send_mail, EmailMessage
from django.template.loader import render_to_string
from django.conf import settings
from datetime import datetime
from app_shop.models import Category, Product, Contact
from app_shop.forms import ContactForms, UserProfileForm
import feedparser

# Create your views here.

def trang_chu(request):
    danh_sach_danh_muc = Category.objects.all()

    return render(request, 'index.html', 
        {'danh_sach_danh_muc': danh_sach_danh_muc,
                      
})

def gioi_thieu(request):
   danh_sach_danh_muc = Category.objects.all()
   return render(request, 'about.html',{
       'danh_sach_danh_muc': danh_sach_danh_muc,
   })

def tin_tuc(request):
    feed_url = 'https://eapokcafe.com/rss/ca-phe-cuoc-song/'
    feed = feedparser.parse(feed_url)
    entries = feed.entries[:5]
    #print(entries[0].key())

    return render(request, 'news.html', {
        'entries': entries,
    })


def lien_he(request):
    danh_sach_danh_muc = Category.objects.all()

    # thực hiện form
    form_lien_he = ContactForms()
    thong_bao = ''
    
    # khi người dùng click nút "gửi thông tin"
    if request.POST.get('name'):
        # gán biến
        ho_ten = request.POST.get('name')
        email = request.POST.get('email')
        tieu_de = request.POST.get('subject')
        noi_dung = request.POST.get('message')
        # lưu vào CSDL
        #cách 1
        # lh1 = Contact(name=ho_ten, email=email, subject=tieu_de, message=noi_dung)
        # lh1.save()
        # cách 2
        Contact.objects.create(name=ho_ten, email=email, subject=tieu_de, message=noi_dung)

        # Gửi Email cơ bản
        # nguoi_gui = settings.EMAIL_HOST_USER
        # ds_nguoi_nhan = [email]
        # send_mail(tieu_de, noi_dung, nguoi_gui, ds_nguoi_nhan, fail_silently=False)

        # Gửi Email với Django template
        noi_dung_mail = render_to_string('contact_sendmail.html', {
            'ho_ten': ho_ten,
            'tieu_de': tieu_de,
            'noi_dung': noi_dung,
        })
        nguoi_gui = settings.EMAIL_HOST_USER
        ds_nguoi_nhan = [email]
        email = EmailMessage(tieu_de, noi_dung_mail, nguoi_gui, ds_nguoi_nhan)
        email.content_subtype = 'html'
        email.send()

        # thông báo 
        thong_bao = '''
        <div class="alert alert-success" role="alert">
            Gửi thông tin thành công!
        </div>
        '''
    

    return render(request, 'contact.html',{
        'danh_sach_danh_muc': danh_sach_danh_muc,
        'form_lien_he': form_lien_he,
        'thong_bao': thong_bao,
    })

def danh_muc(request, danh_muc_id):
    danh_muc_san_pham = Category.objects.get(id=danh_muc_id)
    danh_sach_san_pham = Product.objects.filter(category_id=danh_muc_id)
    danh_sach_danh_muc = Category.objects.all()

    return render(request, 'menu.html', {
        'danh_sach_danh_muc': danh_sach_danh_muc,
        'danh_muc_san_pham': danh_muc_san_pham,
        'danh_sach_san_pham': danh_sach_san_pham,
    })
    

def dang_ky(request):
    form_dang_ky = UserProfileForm()
    thong_bao = ''

    # Khi người dùng click nút "Đăng ký"
    if request.method == 'POST':
        form_dang_ky = UserProfileForm(request.POST, request.FILES)
        if form_dang_ky.is_valid(): 
            # kiểm tra upload hình ảnh 
            if 'avatar' in request.FILES:
                form_dang_ky.avatar = request.FILES['avatar']

            # ghi thông tin vào CSDL 
            form_dang_ky.save()

            # Thông báo kết quả
            thong_bao = '''
            <div class="alert alert-success" role="alert">
                Đăng ký thành công!
            </div> '''
        else:
            # Thông báo kết quả
            thong_bao = '''
            <div class="alert alert-danger" role="alert">
                Đăng ký thất bại!
            </div> '''


    return render(request, 'register.html', {
        'form_dang_ky': form_dang_ky,
        'thong_bao': thong_bao,
    })



def demo_dtl(request):

    dtb = 8

    dssv = [
        'Sinh Viên A',
        'Sinh Viên B',
        'Sinh Viên C',
        'Sinh Viên D',
    ]

    danh_sach_sinh_vien_2 = [
        {'ma_sv': 'SV001', 'ho_ten': 'Sinh Viên 1', 'dia_chi': 'TPHCM'},
        {'ma_sv': 'SV002', 'ho_ten': 'Sinh Viên 2', 'dia_chi': 'Hà Nội'},
        {'ma_sv': 'SV003', 'ho_ten': 'Sinh Viên 3', 'dia_chi': 'Đà Nẵng'},
        {'ma_sv': 'SV004', 'ho_ten': 'Sinh Viên 4', 'dia_chi': 'Nha Trang'},
        {'ma_sv': 'SV005', 'ho_ten': 'Sinh Viên 5', 'dia_chi': 'Đà Nẵng'},
    ]

    noi_dung = '''Nhiều người dân Ukraine bày tỏ thất vọng khi hội nghị thượng đỉnh Mỹ - Nga kết thúc mà không có bước đột phá nào nhằm chấm dứt chiến sự.

                Pavlo Nebroev, cư dân thành phố Kharkov ở đông bắc Ukraine, đã thức đến nửa đêm 15/8 để chờ cuộc họp báo giữa Tổng thống Mỹ Donald Trump và Tổng thống Nga Vladimir Putin sau hội nghị thượng đỉnh ở Alaska. Tại họp báo, ông Trump đánh giá Mỹ và Nga đã đạt được tiến triển lớn nhưng chưa có thỏa thuận nào.

                "Kết quả không ngoài dự đoán của tôi. Tôi cho rằng đây là thắng lợi ngoại giao lớn cho ông Putin", Nebroev cho hay.'''
    
    thong_bao = '''
                <div class="alert alert-success" role="alert">
                    Chúc Mừng! Bạn đã đăng ký thành công.
                </div>

                '''
    thoi_gian = datetime.now()


    return render(request, 'demo_dtl.html', {
        'diem_tb': dtb,
        'dssv': dssv,
        'dssv2': danh_sach_sinh_vien_2,
        'noi_dung': noi_dung,
        'thong_bao': thong_bao,
        'thoi_gian': thoi_gian,
    })
