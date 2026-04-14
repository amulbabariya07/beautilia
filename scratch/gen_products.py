products = [
    { "name": "Hyaluronic Acid body wash", "price": "285", "folder": "haydro body wash", "images": ["pdf24_converted (1)-images-5.jpg", "pdf24_converted (1)-images-8.jpg", "pdf24_converted (1)-images-6.jpg", "pdf24_converted (1)-images-9.jpg", "pdf24_converted (1)-images-7.jpg"] },
    { "name": "Tea Tree body wash", "price": "279", "folder": "teel body wash", "images": ["ChatGPT Image Apr 9, 2026, 09_56_36 AM.png", "pdf24_converted (1)-images-0.jpg", "pdf24_converted (1)-images-1.jpg", "pdf24_converted (1)-images-2.jpg", "pdf24_converted (1)-images-3.jpg", "pdf24_converted (1)-images-4.jpg"] },
    { "name": "Vitamin C Face Wash", "price": "249", "folder": "teel fash wash", "images": ["pdf24_converted (1)-images-10.jpg", "pdf24_converted (1)-images-11.jpg", "pdf24_converted (1)-images-12.jpg"] },
    { "name": "Tea Tree Face Wash", "price": "249", "folder": "teel fash wash", "images": ["ChatGPT Image Apr 9, 2026, 10_11_46 AM.png", "pdf24_converted (1)-images-13.jpg", "pdf24_converted (1)-images-14.jpg"] },
    { "name": "SPF 50 PA++++ Sun Screen", "price": "335", "folder": "SUN screen ph50", "images": ["pdf24_converted (1)-images-20.jpg", "pdf24_converted (1)-images-23.jpg", "pdf24_converted (1)-images-21.jpg", "pdf24_converted (1)-images-24.jpg", "pdf24_converted (1)-images-22.jpg"] },
    { "name": "SPF50 Sun Screen", "price": "325", "folder": "sun screen", "images": ["ChatGPT Image Apr 9, 2026, 10_13_30 AM.png", "ChatGPT Image Apr 9, 2026, 10_13_40 AM.png", "ChatGPT Image Apr 9, 2026, 10_13_46 AM.png", "pdf24_converted (1)-images-25.jpg", "pdf24_converted (1)-images-26.jpg", "pdf24_converted (1)-images-27.jpg", "pdf24_converted (1)-images-28.jpg", "pdf24_converted (1)-images-29.jpg"] },
    { "name": "Rice Water & Niacinamide Serum", "price": "325", "folder": "rice SERUM", "images": ["pdf24_converted (1)-images-36.jpg", "pdf24_converted (1)-images-39.jpg", "pdf24_converted (1)-images-37.jpg", "pdf24_converted (1)-images-40.jpg", "pdf24_converted (1)-images-38.jpg"] },
    { "name": "Anti-Aging Retinol Night Serum", "price": "362", "folder": "serum", "images": ["ChatGPT Image Apr 9, 2026, 10_08_31 AM.png", "ChatGPT Image Apr 9, 2026, 10_08_37 AM.png", "ChatGPT Image Apr 9, 2026, 10_08_40 AM.png", "ChatGPT Image Apr 9, 2026, 10_08_44 AM.png", "pdf24_converted (1)-images-30.jpg", "pdf24_converted (1)-images-31.jpg", "pdf24_converted (1)-images-32.jpg", "pdf24_converted (1)-images-33.jpg", "pdf24_converted (1)-images-34.jpg", "pdf24_converted (1)-images-35.jpg"] }
]

html_output = ""
for p in products:
    html_output += f"""
                        <div class="col-6 col-lg-3 mb-4 mb-sm-9">
                            <!--== Start Product Item ==-->
                            <div class="product-item">
                                <div class="product-thumb">
                                    <div class="swiper product-thumb-slider">
                                        <div class="swiper-wrapper">"""
    for img in p['images']:
        html_output += f"""
                                            <div class="swiper-slide">
                                                <a class="d-block" href="pages/product-details.html">
                                                    <img src="assets/images/products_images/{p['folder']}/{img}" width="370" height="450" alt="{p['name']}">
                                                </a>
                                            </div>"""
    html_output += f"""
                                        </div>
                                        <div class="swiper-pagination"></div>
                                    </div>
                                    <span class="flag-new">new</span>
                                    <div class="product-action">
                                        <button type="button" class="product-action-btn action-btn-quick-view" data-bs-toggle="modal" data-bs-target="#action-QuickViewModal"><i class="fa fa-expand"></i></button>
                                        <button type="button" class="product-action-btn action-btn-cart" data-bs-toggle="modal" data-bs-target="#action-CartAddModal"><span>Add to cart</span></button>
                                        <button type="button" class="product-action-btn action-btn-wishlist" data-bs-toggle="modal" data-bs-target="#action-WishlistModal"><i class="fa fa-heart-o"></i></button>
                                    </div>
                                </div>
                                <div class="product-info">
                                    <div class="product-rating">
                                        <div class="rating"><i class="fa fa-star"></i><i class="fa fa-star"></i><i class="fa fa-star"></i><i class="fa fa-star"></i><i class="fa fa-star"></i></div>
                                        <div class="reviews">1,250 reviews</div>
                                    </div>
                                    <h4 class="title"><a href="pages/product-details.html">{p['name']}</a></h4>
                                    <div class="prices">
                                        <span class="price">₹{p['price']}</span>
                                        <span class="price-old">₹{int(int(p['price'])*1.2)}</span>
                                    </div>
                                </div>
                                <div class="product-action-bottom">
                                    <button type="button" class="product-action-btn action-btn-quick-view" data-bs-toggle="modal" data-bs-target="#action-QuickViewModal"><i class="fa fa-expand"></i></button>
                                    <button type="button" class="product-action-btn action-btn-wishlist" data-bs-toggle="modal" data-bs-target="#action-WishlistModal"><i class="fa fa-heart-o"></i></button>
                                    <button type="button" class="product-action-btn action-btn-cart" data-bs-toggle="modal" data-bs-target="#action-CartAddModal"><span>Add to cart</span></button>
                                </div>
                            </div>
                            <!--== End Product Item ==-->
                        </div>"""

print(html_output)
