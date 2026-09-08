from app.scraping.spiders.cooky import CookySpider
from app.scraping.spiders.monngonmoingay import MonNgonMoiNgaySpider

# Đăng ký spider theo tên trang -> class.
SPIDERS = {
    CookySpider.SITE: CookySpider,
    MonNgonMoiNgaySpider.SITE: MonNgonMoiNgaySpider,
}
