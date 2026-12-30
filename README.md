# edwam-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
**ED-WAM: Execution-Aware Adaptive Denoising for World Action Models**
(arXiv:2612.46225, Hongbo Gao và cộng sự, nộp 29/12/2026). Chỉ đọc
abstract chính thức, không chạy hệ thống gốc. Thư viện chuẩn thuần,
11 test, benchmark 6 bảng.

## Abstract in gì

World action model sinh chuỗi hành động bằng khử nhiễu lặp, nhưng ngân
sách suy luận cố định không xét hành động sắp thực thi tiến hóa thế nào
trong lúc tinh chỉnh. ED-WAM tăng tốc Fast-WAM **không huấn luyện lại**
mạng gốc: trong các hành động lên lịch trước lần quan sát kế tiếp, nó so
hình học đầu cuối, lệnh gripper và pha hành động giữa các dự đoán gần
nhất; ngân sách tối thiểu theo pha ràng buộc khi nào sự đồng thuận này
được kích hoạt thoát sớm; một hiệu chỉnh dư nhẹ tái dùng lịch sử khử
nhiễu để xấp xỉ phần tinh chỉnh bị bỏ qua, hệ số fit offline, không thêm
lần đánh giá mạng hành động. Giữ nguyên điều kiện thị giác đầy đủ và
tiền tố lịch khử nhiễu gốc. So với Fast-WAM: tăng tốc trung bình toàn
policy **1,7x trên LIBERO** và **3,5x trên RoboTwin 2.0**, **không giảm
tỉ lệ thành công trung bình**. Abstract không in: độ trễ tuyệt đối, tỉ
lệ thành công tuyệt đối, số task/episode, ngân sách bước gốc/tối thiểu,
phần cứng, hay chi phí của hiệu chỉnh dư.

## Phát hiện chính

1. **Hai benchmark chênh nhau hơn gấp đôi.** 1,7x còn 58,82% thời gian
   (tiết kiệm 41,18%); 3,5x còn 28,57% (tiết kiệm 71,43%); tỉ lệ giữa
   hai con số là 35/17 ≈ 2,0588x. Abstract không giải thích vì sao
   RoboTwin thoát sớm được nhiều hơn LIBERO đến vậy — ngân sách bước
   gốc, phân bố pha hay độ dài horizon đều có thể là nguyên nhân, và
   không con số nào trong ba thứ đó được in.
2. **Trần Amdahl ép cấu trúc chi phí.** Tăng tốc toàn policy 3,5x đòi
   khử nhiễu chiếm ít nhất 71,43% thời gian toàn policy ngay cả khi
   khử nhiễu nhanh vô hạn; ở tỉ trọng 70% thì 3,5x bất khả thi, ở 80%
   phải cắt 89,29% thời gian khử nhiễu (chỉ chạy 10,71% số bước nếu
   chi phí mỗi bước hằng số). LIBERO 1,7x nhẹ hơn nhiều: tỉ trọng tối
   thiểu 41,18%. Giữ nguyên điều kiện thị giác đầy đủ là điểm mạnh
   thật, nhưng cũng nghĩa phần thị giác nằm trong phần không cắt được.
3. **"Trung bình" không rõ trung bình của cái gì.** Trung bình của các
   tỉ lệ và tỉ lệ của các trung bình khác nhau: đồ chơi hai task cho
   2,70x theo cách một và 2,2333x theo cách hai. Abstract không nói
   đơn vị trung bình là task, episode hay lần suy luận.
4. **"Không giảm trung bình" giấu được sụt giảm từng task.** Đồ chơi
   10 task, nửa tăng 4 điểm, nửa giảm 4 điểm: trung bình đổi 0 điểm.
   Không tỉ lệ tuyệt đối, không số episode thì cũng không đọc được lực
   thống kê: ở p=0,5, chênh lệch phát hiện được ~95% là 13,86 điểm với
   100 episode/nhóm, 4,38 điểm với 1.000 — "không giảm" có thể chỉ là
   "chưa đủ mẫu để thấy giảm".
5. **Không độ trễ tuyệt đối thì 3,5x chưa nói được tần số điều khiển.**
   Cùng 3,5x: nền 35 ms → 10 ms (100 Hz), nền 350 ms → 100 ms (10 Hz),
   nền 1.050 ms → 300 ms (3,33 Hz). Robot thật cần con số ms, không
   cần tỉ lệ.
6. **Hiệu chỉnh dư fit offline là điểm cần soi.** Hệ số fit trên dữ
   liệu nào, tách khỏi tập đánh giá ra sao, chi phí tính của chính
   hiệu chỉnh bao nhiêu — abstract không in, dù "không thêm lần đánh
   giá mạng" là khẳng định kiểm chứng được và đáng giá.

## Chạy

```bash
python3 -m unittest test_edwam_lab -v
python3 benchmark.py
```

## English summary

Exact-arithmetic (Fraction) audit of the abstract of arXiv:2612.46225.
ED-WAM reports 1.7x (LIBERO) and 3.5x (RoboTwin 2.0) mean whole-policy
speedups over Fast-WAM — a 2.0588x gap between benchmarks the abstract
does not explain. Amdahl: 3.5x whole-policy requires denoising to be at
least 71.43% of policy time, and at an 80% share it means executing only
10.71% of denoising steps. "Mean speedup" does not say mean of ratios or
ratio of means (toy: 2.70x vs 2.2333x), and "average success not
reduced" hides symmetric per-task drops and, without episode counts, has
unknown statistical power (13.86pp detectable at n=100, 4.38pp at
n=1000). No absolute latency is printed, so 3.5x is compatible with
100 Hz or 3.33 Hz control. Standard library only, 11 tests, 6 benchmark
tables.
