import scrapy

class GlassesSpider(scrapy.Spider):
    name = "glasses"
    allowed_domains = ["www.glassesshop.com"]

    async def start(self):
        yield scrapy.Request(
            url="https://www.glassesshop.com/bestsellers",
            callback=self.parse,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/"
            })
        
    def parse(self, response):
        for product in response.xpath('//div[@class="home-product text-center"]'):
            yield {
                'name': product.xpath('.//div/div/div[1]/span[1]/text()').get(),
                'price': product.xpath('.//div/div/div[1]/span[2]/span/text()').get(),
                'image_url': product.xpath('.//div/div/a[1]/div[2]/span[@data-product]/@data-product').get(),
                'product_url': response.urljoin(product.xpath('.//div/div/a[1]/@href').get())
            }
