Đang đánh giá: cnn
Found 25 files belonging to 5 classes.
2026-11-29 16:35:59.429024: I tensorflow/core/platform/cpu_feature_guard.cc:210] This TensorFlow binary is optimized to use available CPU instructions in performance-critical operations.
To enable the following instructions: SSE3 SSE4.1 SSE4.2 AVX AVX2 AVX512F AVX512_VNNI FMA, in other operations, rebuild TensorFlow with the appropriate compiler flags.
2026-11-29 16:36:00.200604: I tensorflow/core/framework/local_rendezvous.cc:407] Local rendezvous is aborting with status: OUT_OF_RANGE: End of sequence
Accuracy: 0.4400
Macro F1: 0.3898
Weighted F1: 0.3898

Lớp | Precision | Recall | F1 | Support
Bacterial_Leaf_Blight | 0.0000 | 0.0000 | 0.0000 | 5
Brown_Spot | 0.2857 | 0.4000 | 0.3333 | 5
Healthy_Rice_Leaf | 0.6000 | 0.6000 | 0.6000 | 5
Leaf_Blast | 0.5000 | 0.4000 | 0.4444 | 5
Sheath_Blight | 0.4444 | 0.8000 | 0.5714 | 5

Chi tiết từng ảnh:
Sai | BacLa-ChePhamSinhHocBio.jpg | Bacterial_Leaf_Blight | Sheath_Blight (99.87%)
Sai | BacLa-CongTyCoPhanHoaNongAnGiang.jpg | Bacterial_Leaf_Blight | Sheath_Blight (99.85%)
Sai | BacLa-HopTriSummit.jpg | Bacterial_Leaf_Blight | Leaf_Blast (48.25%)
Sai | BacLa-PhanBonCaMau.png | Bacterial_Leaf_Blight | Sheath_Blight (99.94%)
Sai | BacLa-Sataka.jpg | Bacterial_Leaf_Blight | Healthy_Rice_Leaf (44.13%)
Đúng | DomNau-Agri.VN.jpg | Brown_Spot | Brown_Spot (87.25%)
Sai | DomNau-BMFE.jpg | Brown_Spot | Sheath_Blight (46.89%)
Sai | DomNau-Plantix.jpg | Brown_Spot | Sheath_Blight (90.02%)
Sai | DomNau-SinhHocChauA.jpg | Brown_Spot | Healthy_Rice_Leaf (94.57%)
Đúng | DomNau-Titaco.jpg | Brown_Spot | Brown_Spot (55.36%)
Sai | LaKhoe-Shutterst-2.jpg | Healthy_Rice_Leaf | Brown_Spot (76.26%)
Đúng | LaKhoe-Shutterstock.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (100.00%)
Sai | LaKhoe-VinsaShop.jpeg | Healthy_Rice_Leaf | Brown_Spot (90.21%)
Đúng | LuaKhoe-Pxhere.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (99.30%)
Đúng | LuaKhoe-VanHoaVaDoiSong.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (95.39%)
Sai | DaoOn-BMFE.jpg | Leaf_Blast | Brown_Spot (57.29%)
Đúng | DaoOn-BaoDongThap.jpg | Leaf_Blast | Leaf_Blast (86.18%)
Đúng | DaoOn-BioVietNam.jpg | Leaf_Blast | Leaf_Blast (73.33%)
Sai | DaoOn-QuocVietArgi.jpg | Leaf_Blast | Brown_Spot (66.37%)
Sai | DaoOn-VNBio.jpg | Leaf_Blast | Brown_Spot (50.57%)
Đúng | KhoVan-DongThapSenHong.png | Sheath_Blight | Sheath_Blight (81.59%)
Đúng | KhoVan-Plantix-2.jpg | Sheath_Blight | Sheath_Blight (68.29%)
Đúng | KhoVan-Plantix-3.jpg | Sheath_Blight | Sheath_Blight (99.86%)
Đúng | KhoVan-Plantix.jpg | Sheath_Blight | Sheath_Blight (81.48%)
Sai | KhoVan-TongKhoz.jpg | Sheath_Blight | Leaf_Blast (85.47%)

Confusion matrix:
[[0 0 1 1 3]
 [0 2 1 0 2]
 [0 2 3 0 0]
 [0 3 0 2 0]
 [0 0 0 1 4]]

Đang đánh giá: mobilenetv2
Found 25 files belonging to 5 classes.
2026-11-29 16:36:02.113915: I tensorflow/core/framework/local_rendezvous.cc:407] Local rendezvous is aborting with status: OUT_OF_RANGE: End of sequence
Accuracy: 0.5200
Macro F1: 0.4060
Weighted F1: 0.4060

Lớp | Precision | Recall | F1 | Support
Bacterial_Leaf_Blight | 0.0000 | 0.0000 | 0.0000 | 5
Brown_Spot | 0.6250 | 1.0000 | 0.7692 | 5
Healthy_Rice_Leaf | 0.6667 | 0.8000 | 0.7273 | 5
Leaf_Blast | 0.0000 | 0.0000 | 0.0000 | 5
Sheath_Blight | 0.4000 | 0.8000 | 0.5333 | 5

Chi tiết từng ảnh:
Sai | BacLa-ChePhamSinhHocBio.jpg | Bacterial_Leaf_Blight | Healthy_Rice_Leaf (72.98%)
Sai | BacLa-CongTyCoPhanHoaNongAnGiang.jpg | Bacterial_Leaf_Blight | Healthy_Rice_Leaf (75.64%)
Sai | BacLa-HopTriSummit.jpg | Bacterial_Leaf_Blight | Sheath_Blight (71.13%)
Sai | BacLa-PhanBonCaMau.png | Bacterial_Leaf_Blight | Sheath_Blight (96.31%)
Sai | BacLa-Sataka.jpg | Bacterial_Leaf_Blight | Brown_Spot (33.48%)
Đúng | DomNau-Agri.VN.jpg | Brown_Spot | Brown_Spot (49.63%)
Đúng | DomNau-BMFE.jpg | Brown_Spot | Brown_Spot (62.84%)
Đúng | DomNau-Plantix.jpg | Brown_Spot | Brown_Spot (75.50%)
Đúng | DomNau-SinhHocChauA.jpg | Brown_Spot | Brown_Spot (96.24%)
Đúng | DomNau-Titaco.jpg | Brown_Spot | Brown_Spot (96.42%)
Sai | LaKhoe-Shutterst-2.jpg | Healthy_Rice_Leaf | Sheath_Blight (66.81%)
Đúng | LaKhoe-Shutterstock.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (98.51%)
Đúng | LaKhoe-VinsaShop.jpeg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (70.49%)
Đúng | LuaKhoe-Pxhere.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (95.34%)
Đúng | LuaKhoe-VanHoaVaDoiSong.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (96.98%)
Sai | DaoOn-BMFE.jpg | Leaf_Blast | Sheath_Blight (70.92%)
Sai | DaoOn-BaoDongThap.jpg | Leaf_Blast | Brown_Spot (87.69%)
Sai | DaoOn-BioVietNam.jpg | Leaf_Blast | Sheath_Blight (77.28%)
Sai | DaoOn-QuocVietArgi.jpg | Leaf_Blast | Brown_Spot (95.09%)
Sai | DaoOn-VNBio.jpg | Leaf_Blast | Sheath_Blight (59.56%)
Đúng | KhoVan-DongThapSenHong.png | Sheath_Blight | Sheath_Blight (92.76%)
Đúng | KhoVan-Plantix-2.jpg | Sheath_Blight | Sheath_Blight (85.08%)
Đúng | KhoVan-Plantix-3.jpg | Sheath_Blight | Sheath_Blight (99.78%)
Sai | KhoVan-Plantix.jpg | Sheath_Blight | Leaf_Blast (46.65%)
Đúng | KhoVan-TongKhoz.jpg | Sheath_Blight | Sheath_Blight (90.31%)

Confusion matrix:
[[0 1 2 0 2]
 [0 5 0 0 0]
 [0 0 4 0 1]
 [0 2 0 0 3]
 [0 0 0 1 4]]
 