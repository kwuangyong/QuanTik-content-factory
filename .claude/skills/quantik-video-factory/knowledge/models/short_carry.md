# Đúng hướng nhưng sớm (bán khống bằng bảo hiểm CDS)

Mô hình giả lập, không phải mô hình của Michael Burry: nguồn công khai không công bố mô hình riêng của ông.

## Ý tưởng

Một nhóm khoản vay giả lập. Mỗi khoản có ba cờ đỏ độc lập (điểm tín dụng thấp, vay gần hết giá nhà, vay thế chấp lần hai). Khoản có từ hai cờ trở lên là "rủi ro" và vỡ nợ nhiều hơn vào năm thứ ba. Người mua bảo hiểm trả phí mỗi năm; khoản chi trả chỉ đến khi tỷ lệ vỡ nợ của nhóm vượt ngưỡng.

## Tham số

Phí 3% mỗi năm trên giá trị bảo hiểm, ngưỡng chi trả 10%–25% tỷ lệ vỡ nợ, 120 khoản vay, seed 5.

## Bài học

Đúng hướng vẫn có thể âm vốn trong lúc chờ, vì phí chạy mỗi năm trong khi khoản chi trả đến muộn.

## Giới hạn

Ví dụ minh họa cơ chế. Xác suất vỡ nợ và ngưỡng chi trả là giả định, không phải số liệu thị trường.

## video_defaults

```json
{
  "tag": "BÁN KHỐNG",
  "title": "Đúng hướng mà vốn vẫn âm: bán khống và câu chuyện Michael Burry",
  "hook": "Bạn bán khống đúng hướng. Hai năm sau, vốn còn hơn hay kém ban đầu?",
  "caption": "Đúng hướng mà vẫn âm vốn? Ví dụ giả lập về bán khống bằng bảo hiểm CDS, kể qua câu chuyện Michael Burry.",
  "hashtags": ["quant", "banKhong", "tuduyquant", "hocquant", "taichinh"],
  "thumb": {
    "tag": "Bán khống",
    "headline": [
      {"t": "BÁN KHỐNG ĐÚNG HƯỚNG", "size": 112},
      {"t": "VỐN VẪN ÂM", "size": 190},
      {"t": "[o]{loss_2y}[/o] SAU HAI NĂM", "size": 130}
    ],
    "pill": "Phí {cost} mỗi năm · code Python",
    "labels": [
      {"label": "Năm 2 · vốn còn", "value": "{capital_2}", "color": "orange"},
      {"label": "Năm 3 · vốn lên", "value": "{capital_3}", "color": "green"}
    ],
    "art": [
      {"sprite": "house", "size": 290, "x": 230, "y": 1385},
      {"sprite": "coin_stack", "size": 170, "x": 445, "y": 1385}
    ],
    "footer": "Dữ liệu mô phỏng • Không phải khuyến nghị"
  }
}
```
