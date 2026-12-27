# Machine Learning với Python

Trong giai đoạn 2014–2018, trước khi gia nhập ENSAIT, Kim Phuc Tran biên tập và hoàn thiện bộ học liệu của mình. Riêng học phần *Python et machine learning* được ông biên soạn và giảng dạy tại Université Bretagne Sud trong năm học **2017–2018**, với 24 giờ bài tập có hướng dẫn (TD) cho sinh viên Licence 3. Tháng 12 năm 2026, ông hiệu đính lần cuối, cập nhật một số ví dụ và bài thực hành Python theo kiến thức hiện hành, rồi công bố học liệu. [Lịch sử học phần](../HISTORY.md)

Kim Phuc Tran giảng dạy tại UBS từ tháng 12 năm 2017 đến hết tháng 8 năm 2018. Các buổi bài tập tại đây tiếp nối quá trình xây dựng bài giảng mà ông bắt đầu năm 2009 với các môn toán kỹ thuật và điều khiển tự động ở Việt Nam. Tháng 9 năm 2018, ông bắt đầu công tác tại ENSAIT. [Quá trình giảng dạy, mục 1.2.1 (PDF)](https://hal.science/tel-05637341v1/document#page=23)

Bắt đầu bằng [bài nhập môn Python](../lectures/00-python.md). Hãy tự tính độ dày dự đoán của mẫu thứ tư rồi đối chiếu với [chương trình Python](../labs/00_python.py). [Giáo trình tiếng Anh](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@382225f52e386709d85d390bf407e257af7ce635/edition/Machine_Learning_UBS.pdf) có ví dụ và lời giải cho từng chương. [Slide tiếng Pháp](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@382225f52e386709d85d390bf407e257af7ce635/slides/Diaporama_FR.pdf) dùng để trình chiếu trên lớp.

[Tải giáo trình tiếng Anh (PDF)](https://github.com/kimphuctran/machine-learning-ubs/raw/382225f52e386709d85d390bf407e257af7ce635/edition/Machine_Learning_UBS.pdf) · [Tải slide tiếng Pháp (PDF)](https://github.com/kimphuctran/machine-learning-ubs/raw/382225f52e386709d85d390bf407e257af7ce635/slides/Diaporama_FR.pdf)

| Bài thực hành | Câu hỏi chính |
|---|---|
| [Hồi quy ridge](../labs/01_regression.py) | Khi nhiều đầu đo cho tín hiệu gần giống nhau, hệ số của từng đầu đo ổn định đến đâu? |
| [Phân loại](../labs/02_classification.py) | Đánh giá thế nào khi số quan sát giữa hai lớp chênh lệch? |
| [Rừng ngẫu nhiên và mạng nơ-ron](../labs/03_trees_and_networks.py) | Nên chọn mô hình nào để nhận dạng chữ số dựa trên kết quả xác thực? |
| [PCA và phân cụm](../labs/04_pca_clustering.py) | Các cụm học được phản ánh chế độ vận hành mô phỏng đến mức nào? |
| [Đồ án kiểm tra cuộn vải](../capstone/README.md) | Chọn cuộn nào để kiểm tra khi bỏ sót lỗi tốn gấp tám lần một cảnh báo nhầm? |

[Xem hướng dẫn cài đặt và lịch học gợi ý](../README.md). [Phiếu thực hành](../labs/README.md) ghi rõ số liệu đối chiếu để sinh viên tự kiểm tra.

## Từ giám sát quá trình đến quyết định công nghiệp

Năm 2016, thầy nghiên cứu ảnh hưởng của sai số đo khi theo dõi tỷ số chất lượng. Trong giai đoạn 2016–2017 tại Grenoble, thầy nghiên cứu giám sát phổ và nhận dạng hỏng hóc trên tuabin gió. Hai tình huống trong ấn bản 2026 cho phép sinh viên tự kiểm tra vì sao cảm biến lệch có thể trông giống một thay đổi của quá trình, và vì sao tín hiệu rung chuyển tần số khi tốc độ quay đổi. Phần HCLM dùng một bài toán kiểm tra cuộn vải để xem xét những quyết định đúng có thể bị mất khi đổi chính sách và người có thẩm quyền duyệt thay đổi. [Chương giám sát](../lectures/09-industrial-monitoring.md) · [Tình huống rung động](../cases/vibration.md) · [Kiểm định chính sách](../lectures/10-governed-updates.md)
