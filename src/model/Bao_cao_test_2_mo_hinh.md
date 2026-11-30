Đang đánh giá: cnn
Found 25 files belonging to 5 classes.
2026-11-30 08:10:34.768934: I tensorflow/core/platform/cpu_feature_guard.cc:210] This TensorFlow binary is optimized to use available CPU instructions in performance-critical operations.
To enable the following instructions: SSE3 SSE4.1 SSE4.2 AVX AVX2 AVX512F AVX512_VNNI FMA, in other operations, rebuild TensorFlow with the appropriate compiler flags.
2026-11-30 08:10:35.148520: I tensorflow/core/framework/local_rendezvous.cc:407] Local rendezvous is aborting with status: OUT_OF_RANGE: End of sequence
Accuracy: 0.4800
Macro F1: 0.4698
Weighted F1: 0.4698

Lớp | Precision | Recall | F1 | Support
Bacterial_Leaf_Blight | 1.0000 | 0.2000 | 0.3333 | 5
Brown_Spot | 0.2857 | 0.4000 | 0.3333 | 5
Healthy_Rice_Leaf | 0.7500 | 0.6000 | 0.6667 | 5
Leaf_Blast | 0.5000 | 0.4000 | 0.4444 | 5
Sheath_Blight | 0.4444 | 0.8000 | 0.5714 | 5

Chi tiết từng ảnh:
Sai | BacLa-ChePhamSinhHocBio.jpg | Bacterial_Leaf_Blight | Sheath_Blight (96.40%)
Sai | BacLa-CongTyCoPhanHoaNongAnGiang.jpg | Bacterial_Leaf_Blight | Sheath_Blight (77.83%)
Đúng | BacLa-HopTriSummit.jpg | Bacterial_Leaf_Blight | Bacterial_Leaf_Blight (53.51%)
Sai | BacLa-PhanBonCaMau.png | Bacterial_Leaf_Blight | Sheath_Blight (90.86%)
Sai | BacLa-Sataka.jpg | Bacterial_Leaf_Blight | Sheath_Blight (72.92%)
Sai | DomNau-Agri.VN.jpg | Brown_Spot | Healthy_Rice_Leaf (53.27%)
Đúng | DomNau-BMFE.jpg | Brown_Spot | Brown_Spot (52.09%)
Sai | DomNau-Plantix.jpg | Brown_Spot | Sheath_Blight (83.03%)
Đúng | DomNau-SinhHocChauA.jpg | Brown_Spot | Brown_Spot (51.37%)
Sai | DomNau-Titaco.jpg | Brown_Spot | Leaf_Blast (60.32%)
Sai | LaKhoe-Shutterst-2.jpg | Healthy_Rice_Leaf | Brown_Spot (46.75%)
Đúng | LaKhoe-Shutterstock.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (97.47%)
Sai | LaKhoe-VinsaShop.jpeg | Healthy_Rice_Leaf | Brown_Spot (69.17%)
Đúng | LuaKhoe-Pxhere.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (82.42%)
Đúng | LuaKhoe-VanHoaVaDoiSong.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (83.16%)
Sai | DaoOn-BMFE.jpg | Leaf_Blast | Brown_Spot (57.76%)
Đúng | DaoOn-BaoDongThap.jpg | Leaf_Blast | Leaf_Blast (97.85%)
Đúng | DaoOn-BioVietNam.jpg | Leaf_Blast | Leaf_Blast (76.79%)
Sai | DaoOn-QuocVietArgi.jpg | Leaf_Blast | Brown_Spot (51.04%)
Sai | DaoOn-VNBio.jpg | Leaf_Blast | Brown_Spot (58.15%)
Đúng | KhoVan-DongThapSenHong.png | Sheath_Blight | Sheath_Blight (57.12%)
Đúng | KhoVan-Plantix-2.jpg | Sheath_Blight | Sheath_Blight (50.11%)
Đúng | KhoVan-Plantix-3.jpg | Sheath_Blight | Sheath_Blight (80.71%)
Đúng | KhoVan-Plantix.jpg | Sheath_Blight | Sheath_Blight (84.82%)
Sai | KhoVan-TongKhoz.jpg | Sheath_Blight | Leaf_Blast (72.72%)

Confusion matrix:
[[1 0 0 0 4]
 [0 2 1 1 1]
 [0 2 3 0 0]
 [0 3 0 2 0]
 [0 0 0 1 4]]

Đang đánh giá: mobilenetv2
Found 25 files belonging to 5 classes.
2026-11-30 08:10:36.529002: I tensorflow/core/framework/local_rendezvous.cc:407] Local rendezvous is aborting with status: OUT_OF_RANGE: End of sequence
Accuracy: 0.5600
Macro F1: 0.4298
Weighted F1: 0.4298

Lớp | Precision | Recall | F1 | Support
Bacterial_Leaf_Blight | 0.0000 | 0.0000 | 0.0000 | 5
Brown_Spot | 0.7143 | 1.0000 | 0.8333 | 5
Healthy_Rice_Leaf | 0.6667 | 0.8000 | 0.7273 | 5
Leaf_Blast | 0.0000 | 0.0000 | 0.0000 | 5
Sheath_Blight | 0.4167 | 1.0000 | 0.5882 | 5

Chi tiết từng ảnh:
Sai | BacLa-ChePhamSinhHocBio.jpg | Bacterial_Leaf_Blight | Healthy_Rice_Leaf (93.00%)
Sai | BacLa-CongTyCoPhanHoaNongAnGiang.jpg | Bacterial_Leaf_Blight | Sheath_Blight (55.81%)
Sai | BacLa-HopTriSummit.jpg | Bacterial_Leaf_Blight | Sheath_Blight (86.78%)
Sai | BacLa-PhanBonCaMau.png | Bacterial_Leaf_Blight | Sheath_Blight (98.72%)
Sai | BacLa-Sataka.jpg | Bacterial_Leaf_Blight | Healthy_Rice_Leaf (43.26%)
Đúng | DomNau-Agri.VN.jpg | Brown_Spot | Brown_Spot (42.42%)
Đúng | DomNau-BMFE.jpg | Brown_Spot | Brown_Spot (70.32%)
Đúng | DomNau-Plantix.jpg | Brown_Spot | Brown_Spot (79.16%)
Đúng | DomNau-SinhHocChauA.jpg | Brown_Spot | Brown_Spot (93.61%)
Đúng | DomNau-Titaco.jpg | Brown_Spot | Brown_Spot (68.95%)
Sai | LaKhoe-Shutterst-2.jpg | Healthy_Rice_Leaf | Sheath_Blight (56.45%)
Đúng | LaKhoe-Shutterstock.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (99.68%)
Đúng | LaKhoe-VinsaShop.jpeg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (78.36%)
Đúng | LuaKhoe-Pxhere.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (97.80%)
Đúng | LuaKhoe-VanHoaVaDoiSong.jpg | Healthy_Rice_Leaf | Healthy_Rice_Leaf (98.28%)
Sai | DaoOn-BMFE.jpg | Leaf_Blast | Sheath_Blight (83.99%)
Sai | DaoOn-BaoDongThap.jpg | Leaf_Blast | Brown_Spot (75.19%)
Sai | DaoOn-BioVietNam.jpg | Leaf_Blast | Sheath_Blight (69.04%)
Sai | DaoOn-QuocVietArgi.jpg | Leaf_Blast | Brown_Spot (94.82%)
Sai | DaoOn-VNBio.jpg | Leaf_Blast | Sheath_Blight (79.51%)
Đúng | KhoVan-DongThapSenHong.png | Sheath_Blight | Sheath_Blight (97.59%)
Đúng | KhoVan-Plantix-2.jpg | Sheath_Blight | Sheath_Blight (97.66%)
Đúng | KhoVan-Plantix-3.jpg | Sheath_Blight | Sheath_Blight (99.57%)
Đúng | KhoVan-Plantix.jpg | Sheath_Blight | Sheath_Blight (49.59%)
Đúng | KhoVan-TongKhoz.jpg | Sheath_Blight | Sheath_Blight (91.73%)

Confusion matrix:
[[0 0 2 0 3]
 [0 5 0 0 0]
 [0 0 4 0 1]
 [0 2 0 0 3]
 [0 0 0 0 5]]
