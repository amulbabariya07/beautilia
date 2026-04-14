with open('index.html', 'r') as f:
    content = f.read()

with open('scratch/product_html.txt', 'r') as f:
    product_html = f.read()

# 1. Replace the product section
start_tag = '<div class="row mb-n4 mb-sm-n10 g-3 g-sm-6">'
# We find the first occurrence after line 290
start_idx = content.find(start_tag)
# We find the balancing closing div. For speed, we'll just find the next <!--== End Product Area Wrapper ==--> or similar.
# In the file, Line 611 is <!--== End Product Area Wrapper ==-->
end_tag = '<!--== End Product Area Wrapper ==-->'
end_idx = content.find(end_tag)

# The row ends just before the container closing div and section closing div.
# Looking at the file:
# 608:                     </div>
# 609:                 </div>
# 610:             </section>
# 611:             <!--== End Product Area Wrapper ==-->

# So we want to replace everything between start_tag and the container closing.
# Let's be safer and just replace the inner part of the row.
row_content_start = start_idx + len(start_tag)
row_content_end = content.find('</div>\n                </div>\n            </section>', start_idx)

new_content = content[:row_content_start] + "\n" + product_html + "\n                    " + content[row_content_end:]

# 2. Add CSS to head
css = """
    <style>
        .product-thumb-slider { position: relative; overflow: hidden; border-radius: 10px; }
        .product-thumb-slider .swiper-pagination { bottom: 10px !important; }
        .product-thumb-slider .swiper-pagination-bullet { width: 8px; height: 8px; background: #fff; opacity: 0.5; }
        .product-thumb-slider .swiper-pagination-bullet-active { opacity: 1; background: #ff7004; }
        .product-item .product-thumb img { transition: transform 0.5s ease; }
        .product-item:hover .product-thumb img { transform: scale(1.05); }
    </style>
"""
new_content = new_content.replace('</head>', css + '\n</head>')

# 3. Add JS to body
js = """
    <script>
        document.addEventListener('DOMContentLoaded', function() {
            var productSwiper = new Swiper('.product-thumb-slider', {
                slidesPerView: 1,
                loop: true,
                speed: 800,
                autoplay: {
                    delay: 3000,
                    disableOnInteraction: false,
                },
                pagination: {
                    el: '.swiper-pagination',
                    clickable: true,
                },
                effect: 'fade',
                fadeEffect: {
                    crossFade: true
                }
            });
        });
    </script>
"""
new_content = new_content.replace('</body>', js + '\n</body>')

with open('index.html', 'w') as f:
    f.write(new_content)
