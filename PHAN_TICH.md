PHAN TICH VA THIET KE - BAI 11: KY NGHI K DEM RE NHAT

1. PHAN TICH INPUT/OUTPUT

1.1. window_totals(nightly, k)
Input: nightly la list so nguyen, moi phan tu la gia mot dem; k la so nguyen duong, so dem muon o.
Output: list tong gia cua cac cua so k dem lien tiep. Neu k > len(nightly), hoac nightly rong, tra []. Neu k <= 0, nem ValueError("số đêm phải lớn hơn 0"). Neu k = 1, ket qua chinh la bang gia; neu k = n, ket qua co mot tong duy nhat.

1.2. cheapest_stay(nightly, k)
Input: nightly va k giong tren.
Output: tuple (ngay_nhan_phong, tong_gia) co tong nho nhat. Neu nhieu cua so bang gia nho nhat, chon ngay co chi so nho nhat. Neu khong co cua so hop le do k > n, tra None. k <= 0 nem ValueError voi dung thong bao quy dinh. Ham su dung lai window_totals.

1.3. stays_within(nightly, k, budget)
Input: nightly, k va budget la so nguyen (ngan dong).
Output: list chi so ngay nhan phong tang dan, chi lay cua so co tong <= budget. Bang gia khong du k dem thi tra []; k <= 0 nem ValueError. Ham su dung lai window_totals.

1.4. stay_report(nightly, k, budget)
Input: nightly, k va budget nhu tren.
Output: neu k > n, tra mot dong "{k} đêm: bảng giá chỉ có {n} đêm"; truong hop hop le tra hai dong gom ky nghi re nhat va cac ngay vua ngan sach. Neu khong co ngay vua ngan sach, ghi "nhận ngày không có ngày nào". k <= 0 nem ValueError("số đêm phải lớn hơn 0").

2. QUY TRINH BON BUOC CUA LESSON 01

Buoc 1 - Tinh lai tu dau: voi moi ngay nhan phong d, cong nightly[d] den nightly[d+k-1]. Neu co n ngay va k dem, co n-k+1 cua so. Moi cua so can k-1 phep cong.

Buoc 2 - Phan viec lap lai: hai cua so lien tiep co chung k-1 dem. Khi chuyen tu ngay d sang d+1, chi bo dem nightly[d] va them dem nightly[d+k]. Cac dem con lai khong doi.

Buoc 3 - Loai bo phan lap: tinh tong cua so dau tien mot lan. Moi lan truot cap nhat total = total + nightly[i] - nightly[i-k]. Moi cua so sau chi can mot phep cong va mot phep tru.

Buoc 4 - Doi chieu: so sanh ket qua cua window_totals voi cach tinh truc tiep sum(nightly[d:d+k]) tren cac bo du lieu nho. Test ngau nhien 300 bo du lieu va cac test bien giup xac nhan tinh dung.

3. GIAI THUAT WINDOW_TOTALS

B1. Neu k <= 0, phat sinh ValueError voi thong bao quy dinh.
B2. Lay n = len(nightly). Neu k > n, tra danh sach rong.
B3. Tinh tong k phan tu dau bang sum(nightly[:k]); dua tong nay vao danh sach ket qua.
B4. Duyet i tu k den n-1.
B5. Moi buoc, bo gia dem i-k, them gia dem i: total = total + nightly[i] - nightly[i-k]. Them total vao ket qua.
B6. Tra danh sach tong.

Luu do dang chu:
BAT DAU -> kiem tra k <= 0? -- Co -> ValueError
                    | Khong
                    v
              k > n? -- Co -> tra [] -> KET THUC
                    | Khong
                    v
          tinh tong k dem dau, khoi tao ket qua
                    v
          con cua so tiep theo? -- Khong -> tra ket qua -> KET THUC
                    | Co
                    v
          cong dem moi, tru dem cu, luu tong
                    |
                    +------ quay lai kiem tra cua so tiep theo

4. BANG CHAY TAY VỚI k = 3

Bang gia: [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
Tong cua so dau (ngay 0): 800 + 800 + 950 = 2550.

Lan truot | Cua so moi | Dem them | Dem bot | Tong moi
1 | ngay 1: [800, 950, 1200] | 1200 | 800 | 2950
2 | ngay 2: [950, 1200, 1200] | 1200 | 800 | 3350
3 | ngay 3: [1200, 1200, 800] | 800 | 950 | 3200
4 | ngay 4: [1200, 800, 750] | 750 | 1200 | 2750
5 | ngay 5: [800, 750, 750] | 750 | 1200 | 2300
6 | ngay 6: [750, 750, 800] | 800 | 800 | 2300
7 | ngay 7: [750, 800, 950] | 950 | 950 | 2500
8 | ngay 8: [800, 950, 1300] | 1300 | 1200 | 3050
9 | ngay 9: [950, 1300, 1300] | 1300 | 750 | 3550
10 | ngay 10: [1300, 1300, 850] | 850 | 800 | 3450
11 | ngay 11: [1300, 850, 700] | 700 | 750 | 2850

5. BO DU LIEU THU VA KET QUA

Bo 1 - Du lieu chinh, k=3, budget=2500.
Mong doi: window_totals = [2550, 2950, 3350, 3200, 2750, 2300, 2300, 2500, 3050, 3550, 3450, 2850]; cheapest_stay = (5, 2300); stays_within = [5, 6, 7].
Ket qua chay: trung khop test_kich_ban_cua_de va test_tong_cac_ky_nghi.

Bo 2 - Du lieu chinh, k=3, budget=2000.
Mong doi: cheapest_stay = (5, 2300); stays_within = []; bao cao dong hai ghi "nhận ngày không có ngày nào".
Ket qua chay: trung khop test_kich_ban_cua_de.

Bo 3 - Bang gia [500, 300, 300, 500, 300, 300], k=2.
Mong doi: tong cua so [800, 600, 800, 800, 600]; re nhat bang gia 600 tai ngay 1 va 4, chon ngay 1.
Ket qua chay: test_bang_gia_thi_lay_ngay_som_nhat xac nhan (1, 600).

Bo 4 - Bang gia rong, k=1; va bang gia [700], k=2.
Mong doi: truong hop dau tra []; truong hop sau tra [] va None. Day la tinh huong bang gia khong co du so dem.
Ket qua chay: test_tong_cac_ky_nghi va test_bang_gia_thi_lay_ngay_som_nhat.

Bo 5 - k=0 va k=-1 tren bang gia chinh.
Mong doi: cac ham tinh tong va ham phu thuoc nem ValueError("số đêm phải lớn hơn 0").
Ket qua chay: test_so_dem_khong_hop_le.

Bo 6 - Bang gia chinh, k=14, budget=14000; sau do k=15.
Mong doi: k=14 co tong 13150 tai ngay 0 va vua ngan sach; k=15 tra None, [], va bao cao mot dong "15 đêm: bảng giá chỉ có 14 đêm".
Ket qua chay: test_kich_ban_cua_de.

Bo 7 - Du lieu lon 365000 dem, k=90000.
Mong doi: cheapest_stay hoan thanh trong 2 giay. Ket qua chay: test_365000_dem_trong_2_giay.

6. DO PHUC TAP

Dat n = len(nightly), so cua so m = n-k+1 khi k <= n.

Cach tinh lai tu dau: tinh moi cua so can O(k), tong cong O(m*k), bo nho O(m) neu luu tat ca tong.
Cua so truot: tinh cua so dau O(k), sau do m-1 lan cap nhat O(1), tong O(k+m) = O(n); bo nho O(m) de luu danh sach tong.

Voi n=365000, k=90000, m=275001:
- Cach tinh lai: 275001 * 90000 = 24.750.090.000 phep cong gia (xap xi 24,75 ty).
- Cua so truot: 89.999 phep cong de tinh cua so dau, sau do 275.000 lan truot, moi lan 1 phep cong va 1 phep tru. Tong 364.999 phep cong va 275.000 phep tru (xap xi 640 nghin phep toan so hoc).

7. KET LUAN

Cua so truot giam thoi gian tu O(n*k) xuong O(n), phu hop bang gia toi 365.000 dem. cheapest_stay duyet tu trai sang phai va chi cap nhat khi tong nho hon, nen neu bang gia thi ngay nhan phong som nhat duoc giu lai. stays_within giu thu tu tang dan nhờ enumerate. Cac ham phu thuoc deu tai su dung window_totals theo yeu cau.
