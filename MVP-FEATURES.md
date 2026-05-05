# Avada Shipping Label — MVP Features

> File này mô tả tất cả tính năng đang có trong bản MVP của app Avada Shipping Label, được viết để AI (và người mới) có thể đọc và hiểu nhanh app làm gì, hoạt động ra sao.

---

## Phần 1 — Tổng quan

### Avada Shipping Label là gì

Avada Shipping Label là một **Shopify app** giúp các merchant (chủ shop trên Shopify) **mua và in shipping label** (nhãn vận chuyển) cho đơn hàng của họ — tất cả làm trong 1 màn hình, không phải nhảy qua lại giữa nhiều tool.

Cụ thể, app làm được 3 việc chính:

1. **Lấy giá ship (rates)** từ nhiều hãng vận chuyển (USPS, UPS, FedEx, DHL) cùng lúc → so sánh → chọn dịch vụ hợp lý nhất.
2. **Mua label** từ hãng đã chọn → tự động đánh dấu đơn đã fulfilled trong Shopify, kèm tracking number.
3. **In hoặc tải label** ở format thermal 4×6 hoặc giấy A4/Letter để dán lên thùng hàng.

### Ai dùng

Merchant Shopify quy mô SMB (10–100 đơn/ngày), thường đang dùng Shippo, ShipStation, hoặc Pirate Ship nhưng muốn 1 tool gọn hơn nằm trong Shopify Admin.

### Vấn đề app giải quyết

- Hiện tại merchant phải mở **EasyPost / Shippo** ở tab khác để mua label, rồi quay lại Shopify để mark fulfilled — mất thời gian, dễ sai.
- Giá ship trong Shopify hiển thị **không khớp** với giá thật khi mua label → bị hớ tiền.
- Address bị lỗi (thiếu apartment, sai ZIP) làm carrier reject → phải sửa thủ công nhiều bước.

Avada gom tất cả vào 1 màn hình **Orders** trong Shopify Admin: fetch rates → buy → fulfill → print, mỗi bước 1 click.

### Kiến trúc cơ bản

- App chạy **embedded trong Shopify Admin** (Polaris UI).
- Backend kết nối đến **EasyPost** — đây là dịch vụ trung gian gom rate từ nhiều carrier (USPS/UPS/FedEx/DHL) qua 1 API key duy nhất. Merchant không cần ký hợp đồng riêng với từng hãng.
- Mọi đơn Shopify được sync về app dạng row trong bảng **Orders**.

### Thuật ngữ cần biết

| Thuật ngữ | Giải thích đơn giản |
|---|---|
| **Rate** | Giá ship của 1 dịch vụ cụ thể (vd: USPS Priority Mail giá $8.20). Một đơn có thể trả về nhiều rate từ nhiều carrier. |
| **Carrier** | Hãng vận chuyển (USPS, UPS, FedEx, DHL). |
| **Service** | Loại dịch vụ trong 1 carrier (vd: USPS có Ground, Priority, Express…). |
| **Label** | Nhãn vận chuyển — file PDF có barcode + địa chỉ, in ra dán lên thùng. |
| **Fulfillment** | Trong Shopify, "fulfilled" nghĩa là đơn đã được ship. App tự động chuyển trạng thái này sau khi mua label. |
| **Tracking number** | Mã do carrier cấp để khách track đơn hàng. |
| **Warehouse address (ship-from)** | Địa chỉ kho của merchant — nơi xuất hàng. |
| **Destination address (ship-to)** | Địa chỉ giao hàng — nơi khách nhận. |
| **Test mode / Production mode** | Test = mua label giả để thử (free), Production = mua label thật (mất tiền). |
| **EasyPost** | Bên thứ ba kết nối Avada với các carrier. Merchant cần 1 API key của EasyPost để app hoạt động. |
| **Saved package** | Box / phong bì / soft package mà merchant lưu sẵn (kèm dimensions + weight) để khỏi phải nhập lại mỗi lần mua label. |

---

## Phần 2 — Feature catalog

Mỗi feature ở dưới được mô tả theo 5 mục:

1. **Là gì** — mô tả ngắn
2. **Vào đâu để dùng** — đường dẫn trong app
3. **Để làm gì** — khi nào merchant dùng nó
4. **Cách hoạt động** — flow từng bước
5. **Lưu ý** — edge cases / lỗi thường gặp

---

## Phần 3 — Nhóm features

### A. Onboarding

Nhóm này merchant chỉ làm **1 lần duy nhất** sau khi cài app. Xong onboarding là vào nhịp dùng hằng ngày ở nhóm B.

---

#### A.1. Install app

**Là gì** — Cài Avada Shipping Label vào store Shopify từ Shopify App Store.

**Vào đâu để dùng** — [Shopify App Store](https://apps.shopify.com/avada-shipping-labels) → click **Install**.

**Để làm gì** — Bước đầu tiên bắt buộc. Không cài thì không có app.

**Cách hoạt động**

1. Merchant mở listing app trên Shopify App Store, click **Install**.
2. Shopify hiện màn hình permissions — app cần quyền **đọc orders** và **update fulfillments**. Merchant click **Install app** để xác nhận.
3. Shopify redirect vào trong app — màn hình đầu tiên là form onboarding để nhập warehouse address.

**Lưu ý**
- Cài miễn phí, chỉ dùng permission Shopify chuẩn.
- Sau khi cài xong, lần đầu mở app sẽ thấy màn **Welcome** với form warehouse address — chưa làm xong cái này thì các feature khác chưa dùng được.

---

#### A.2. Set warehouse address (lần đầu)

**Là gì** — Nhập địa chỉ kho mà merchant ship hàng đi (ship-from address).

**Vào đâu để dùng** — Tự động hiện ra ngay sau khi cài app (màn Welcome). Sau này có thể edit ở **Settings → Warehouse address**.

**Để làm gì** — Carrier cần địa chỉ này để:
- Tính giá ship (origin → destination)
- Schedule pickup (xe carrier đến kho lấy hàng)
- In thông tin return address lên label (nếu thất lạc, bưu điện trả về kho)

**Cách hoạt động**

1. Merchant nhập **Full name**, **Company** (optional), **Phone** (phải có country code, vd `+1 555 123 4567`).
2. Chọn **Country / Region**, nhập **Address**, **City**, **State / Province**, **ZIP / Postal code**.
3. Click **Save and continue**. Button hiện **Saving…** rồi **Saved**, app redirect thẳng vào màn Orders.

**Lưu ý**
- Phone bắt buộc có country code, đặc biệt với UPS / FedEx / DHL — không có là carrier reject.
- USPS thì không cần phone, nhưng vẫn nên điền để đỡ rắc rối.
- Sau onboarding có thể edit lại ở Settings (xem feature C.1).

---

#### A.3. Connect carrier (EasyPost API key)

**Là gì** — Paste API key của EasyPost vào app để kết nối với hệ thống carrier.

**Vào đâu để dùng** — **Settings → API keys**.

**Để làm gì** — Không có key này thì app không fetch được rate, không mua được label. Đây là cầu nối giữa Avada và các hãng vận chuyển (qua EasyPost).

**Cách hoạt động**

1. Merchant đăng ký tài khoản free tại [easypost.com](https://www.easypost.com/signup) (chỉ cần email, không cần thẻ).
2. Trong dashboard EasyPost → **Account Settings → API keys**, copy 1 trong 2 key:
   - **Test key** (`EZTK…`) — free, mua label giả để thử.
   - **Production key** (`EZAK…`) — mua label thật, trừ tiền từ ví EasyPost.
3. Quay lại Avada → **Settings → API keys** → paste key vào ô **API key**. App tự nhận diện key thuộc Test hay Production và hiển thị dòng **Detected: Test mode** / **Detected: Production mode**.
4. Click **Connect**. App verify key với EasyPost trước khi save → nếu OK, hiện banner xanh **Connected** + ngày verify gần nhất.

**Lưu ý**
- Nên dùng **Test mode** lúc đầu để thử mọi thứ free, rồi mới swap sang Production.
- Nếu key sai hoặc hết hạn, banner đỏ **Couldn't connect to EasyPost** sẽ hiện ra → paste lại key mới.
- Mỗi lần fetch rate, app re-verify key → nếu key bị revoke ở phía EasyPost, merchant biết ngay.

---

#### A.4. Buy first label

**Là gì** — Merchant test full flow lần đầu bằng cách mua 1 label thử (Test mode).

**Vào đâu để dùng** — Sau khi xong A.1 → A.3, chuyển sang nhóm B (xem từ B.1).

**Để làm gì** — Để chắc chắn app hoạt động trước khi ship đơn thật.

**Cách hoạt động** — Đây là sự kết hợp của các feature B.1 (Fetch rates) → B.2 (Buy label) → B.3 (Print/Download).

**Lưu ý**
- Trong Test mode, mua label không mất tiền và label là sample (in được nhưng không ship được).
- Khi đã quen flow → swap sang Production mode (xem feature C.3) → bắt đầu ship đơn thật.

---

### B. Order management

Nhóm này merchant dùng **mỗi ngày** để xử lý đơn hàng. Mọi action đều bắt đầu từ màn **Orders**.

---

#### B.1. Fetch rates (Lấy & so sánh giá ship)

**Là gì** — Lấy giá ship live từ các carrier cho 1 đơn cụ thể.

**Vào đâu để dùng** — Màn **Orders** → click button **Get rates** ở cuối row đơn cần xử lý.

**Để làm gì** — Để biết các carrier đang cung cấp dịch vụ gì cho đơn này, giá bao nhiêu, dự kiến mấy ngày tới — rồi chọn cái phù hợp.

**Cách hoạt động**

1. Trên row đơn, đảm bảo dropdown **Package** đang chọn đúng box muốn dùng (default là saved package mặc định).
2. Click **Get rates** → hiện spinner.
3. App gọi EasyPost với 3 thông tin: warehouse address (ship-from), destination address (ship-to), package dimensions + weight. EasyPost trả về list các rate khả thi.
4. Dropdown **Shipping service** populate với danh sách rate — mỗi rate hiển thị: tên carrier, tên service, giá, dự kiến số ngày giao.
5. Merchant click dropdown → chọn 1 service → button bên phải đổi từ **Get rates** thành **Buy label**.

**Lưu ý**
- Rate **không pre-load** cho mọi đơn — chỉ fetch khi merchant click. Vì:
  - Tiết kiệm rate quota của EasyPost.
  - Tránh tải nặng cho nhiều đơn merchant không định ship.
- Cần đủ 3 thứ mới fetch được: address hợp lệ + package được chọn + API key đã connect. Thiếu cái nào app báo lỗi cái đó.
- Nếu dropdown trả về **No rates returned for this shipment** → có thể do destination ngoài service area, hoặc package vượt giới hạn kích thước/trọng lượng của carrier.
- Click **Get rates** lại để refresh nếu thấy giá cũ — không tốn phí gì.

---

#### B.2. Buy label (Mua label)

**Là gì** — Convert 1 rate đã chọn thành 1 label thật, đồng thời mark đơn Shopify là fulfilled.

**Vào đâu để dùng** — Màn **Orders** → button **Buy label** (chỉ xuất hiện sau khi đã fetch rate và chọn 1 service).

**Để làm gì** — Đây là action chính của app. 1 click = 1 label được mua + đơn được fulfill + tracking gửi cho khách.

**Cách hoạt động**

Khi click **Buy label**, app chạy 3 bước (4 nếu tính cả linking):

1. **Buy** — gọi EasyPost với rate ID đã chọn → EasyPost charge tiền, trả về label PDF + tracking number.
2. **Fulfillment** — gọi Shopify Fulfillment API → tạo fulfillment cho đơn, gắn carrier name + tracking number → Shopify tự gửi email confirmation cho khách (kèm link tracking).
3. **Link** — lưu link tới file label PDF lên đơn để sau in lại được.

Sau đó:
- Status badge của đơn flip thành **Fulfilled** (xanh).
- Banner xanh hiện trên cùng màn: **Order #1234 fulfilled — Label purchased and order marked as fulfilled in Shopify.**
- Action column trên row giờ có 2 icon: **Print** và **Download**.

**Lưu ý**
- Nếu mua nhiều label liên tiếp, banner gộp lại: **3 orders fulfilled — Labels purchased for orders #1234, #1235, #1236**.
- Trong Test mode mua không mất tiền, label là sample.
- Nếu bất kỳ bước nào fail → row chuyển sang **Review errors** (xem B.6).
- Email tracking gửi cho khách là email Shopify chuẩn, không cần config thêm.

---

#### B.3. Print or Download (In hoặc tải label)

**Là gì** — In label ra giấy hoặc tải file PDF về máy.

**Vào đâu để dùng** — Màn **Orders** → row có badge **Fulfilled** → 2 icon **Print** và **Download** ở action column.

**Để làm gì** — Sau khi mua label, merchant cần in nó ra để dán lên thùng (hoặc tải về để in sau, gửi qua email, lưu archive…).

**Cách hoạt động — Print**

1. Click icon **Print** (hình máy in) trên row.
2. Browser mở dialog Print với label PDF đã load sẵn.
3. Chọn máy in trong dialog → click **Print**. Xong.

**Cách hoạt động — Download**

1. Click icon **Download** (hình folder mũi tên xuống) trên row.
2. Browser tự download file PDF về thư mục Downloads mặc định.

**Lưu ý**
- Format label theo setting **Default label size** ở **Settings → Saved packages** (xem C.2): 4×6 thermal / 8.5×11 / Letter. Đổi setting → tất cả label in/download sau đó dùng size mới (cả đơn cũ cũng re-render khi click Print/Download).
- **4×6 inch** dành cho máy in nhãn nhiệt (Rollo, DYMO, Zebra) — nhanh, rẻ, không cần cắt giấy.
- **8.5×11 / Letter** dành cho máy in thường ở văn phòng.
- In/download không tính phí — label PDF được lưu sau lần mua đầu, in lại bao nhiêu lần cũng được.
- Label và packing slip là 2 file riêng. Label dán lên thùng, packing slip để bên trong cho khách.

---

#### B.4. Edit shipping address (Sửa địa chỉ giao)

**Là gì** — Sửa destination address ngay trên row đơn trước khi fetch rates.

**Vào đâu để dùng** — Màn **Orders** → click vào địa chỉ ở cột **Destination** trên row đơn cần sửa.

**Để làm gì** — Đôi khi đơn từ Shopify về có địa chỉ thiếu/sai (thiếu số phòng, sai ZIP, country sai field…). Carrier sẽ reject ở bước fetch rates nếu địa chỉ sai → merchant cần sửa trước.

**Cách hoạt động**

1. Click vào địa chỉ trong cột **Destination** → form expand inline ngay trên row đó.
2. Form chứa: tên khách, address line, city, state, ZIP, country. Merchant edit field nào cần sửa.
3. Click **Save** → toast confirm **Shipping address updated** → row collapse lại, hiện địa chỉ mới.

**Lưu ý**
- Chỉ sửa được **destination** (địa chỉ giao). **Ship-from** (warehouse) sửa ở Settings.
- Sửa lưu trong app, **không write back** sang Shopify order gốc.
- Sửa **trước** khi fetch rates — nếu sửa sau khi rate đã fetch thì phải re-fetch.
- Nếu save fail báo **Failed to update shipping address** → thường do network, retry là được.
- Nếu nhiều đơn cùng thiếu 1 field → fix ở Shopify checkout settings để khỏi sửa từng cái.

---

#### B.5. Filter, Search, Sort (Lọc / Tìm / Sắp xếp)

**Là gì** — Cắt list đơn theo trạng thái, tìm kiếm theo từ khoá, sắp xếp theo tiêu chí.

**Vào đâu để dùng** — Các control nằm phía trên bảng **Orders**.

**Để làm gì** — Khi có hàng trăm đơn, scroll tìm 1 đơn cụ thể rất mất thời gian. Combine 3 control để locate đơn trong vài giây.

**Cách hoạt động**

**Filter theo status**
1. Click chip **Status** trên thanh control.
2. Chọn **Ready to buy**, **Review errors**, hoặc **Fulfilled**. Chip hiện ra ví dụ **Status: Review errors**.
3. Click **×** trên chip để clear filter.

**Search**
1. Gõ vào ô **Search by order #, customer, or city...** — kết quả update ngay (có debounce ngắn).
2. Match theo order number, customer name, hoặc destination city.
3. Xoá chữ trong ô để khôi phục list đầy đủ.

**Sort**
1. Click button **Sort**.
2. Chọn field (**Order #**, **Order date**, **Destination**) + direction (Ascending / Descending / Newest first / Oldest first / A–Z / Z–A).
3. Bảng reorder ngay.

**Lưu ý**
- 3 control này **combine với nhau** — vd: filter **Review errors** + search "California" + sort **Oldest first** = đơn lỗi ở California cũ nhất.
- Bắt đầu mỗi session ship hằng ngày: nên filter **Status: Review errors** để clear blocker trước khi xử lý đơn mới.
- Search theo order number là chính xác nhất. Customer / city có thể match nhiều row.
- Sort **Oldest first** giúp ship theo thứ tự đặt — không sót đơn nào.

---

#### B.6. Review errors and Retry (Xem lỗi & thử lại)

**Là gì** — Khi 1 bước trong flow Buy label fail, row chuyển sang trạng thái lỗi và merchant có thể đọc lỗi + retry.

**Vào đâu để dùng** — Màn **Orders** → row có badge vàng **Review errors** + dòng đỏ ngay dưới badge ghi rõ step nào fail và message từ carrier/Shopify.

**Để làm gì** — Mua label có nhiều bước (fetch → buy → fulfill → link) — bất kỳ bước nào fail cũng làm row stuck. Tab này giúp merchant xem ngay đã fail ở đâu, fix gì, rồi retry.

**Cách hoạt động**

Có 5 loại error label app phân biệt:

| Error label | Ý nghĩa |
|---|---|
| **Could not fetch rates** | Request rate bị reject. Thường do address sai, package thiếu dimension, hoặc destination ngoài service area. |
| **Label purchase failed** | Rate ok nhưng buy fail — thường do hết tiền trong ví EasyPost hoặc carrier outage. |
| **Fulfillment failed** | Label đã mua nhưng Shopify Fulfillment API reject update. Retry là thường được. |
| **Label saved, link failed** | Label đã mua + Shopify đã fulfilled, chỉ là link PDF chưa save được. Label vẫn ship được — retry để re-link cho in được. |
| **Review error** | Catch-all generic — không khớp 4 case trên. |

Flow retry:

1. Filter list về **Status: Review errors** (xem B.5).
2. Đọc error đỏ trên row → biết step nào fail và lý do.
3. Fix nguyên nhân nếu cần:
   - Bad address → click destination → edit (B.4).
   - Missing dimensions → đổi package từ dropdown.
   - Hết tiền → top up ở EasyPost dashboard.
4. Click button **Retry** ở cuối row. App re-run từ bước fail. Nếu OK → badge clear, toast **Error cleared — rates fetched**.

**Lưu ý**
- Retry **an toàn** — không bao giờ double-charge. Bước buy chỉ chạy lại nếu bước trước chưa thành công.
- **Label saved, link failed** = label đã đi rồi, retry chỉ để re-link PDF cho in.
- Nếu retry fail liên tục cùng 1 lỗi → nguyên nhân gốc chưa fix, đọc kỹ message trước khi click tiếp.

---

### C. Configuration

Nhóm này là nơi merchant config setting toàn store. Set 1 lần xong, ít khi quay lại — chỉ khi đổi kho, thêm box mới, hoặc swap mode.

---

#### C.1. Warehouse address (Settings)

**Là gì** — Edit địa chỉ kho ship-from sau khi onboarding.

**Vào đâu để dùng** — **Settings → Warehouse address**.

**Để làm gì** — Khi merchant chuyển kho, thêm nhân sự, fix typo… tab này là single source of truth cho ship-from address.

**Cách hoạt động**

1. Mở **Settings → Warehouse address**.
2. Edit field cần sửa: **Company name**, **Contact name**, **Phone**, **Email**, **Address line 1/2**, **City**, **State**, **ZIP**, **Country**.
3. Click **Save** ở top-bar → toast **Settings saved**.

**Required fields:**
- **Address line 1**, **City**, **State**, **ZIP**, **Country** — luôn bắt buộc.
- **Phone** — bắt buộc với UPS/FedEx/DHL (USPS thì không).
- **Contact name** HOẶC **Company name** — phải có ít nhất 1.

Nếu thiếu field, banner cảnh báo hiện trên top: **2 required fields missing**.

**Lưu ý**
- Đổi address chỉ ảnh hưởng đến rate/label **mua sau đó**. Label đã mua giữ nguyên ship-from cũ.
- Field **Email** là email nhận noti của EasyPost, không phải email customer-facing.
- Nếu banner "X required fields missing" vẫn hiện sau khi save → check error text dưới từng input.

---

#### C.2. Saved packages (Hộp lưu sẵn)

**Là gì** — Lưu sẵn các loại box / phong bì / soft package merchant hay dùng (kèm dimensions + weight) để fetch rate nhanh hơn. Ngoài ra setting **Default label size** cũng nằm ở tab này.

**Vào đâu để dùng** — **Settings → Saved packages**.

**Để làm gì**
- Mỗi rate đều phụ thuộc dimensions + weight của package. Saved package = 1 click chọn package thay vì gõ lại form mỗi đơn.
- Default label size quyết định format khi in/download label (4×6 / 8.5×11 / Letter).

**Cách hoạt động**

**Set Default label size**
1. Mở **Settings → Saved packages**.
2. Section **Label format → Default label size**, chọn: **4×6 inch (Thermal printer)**, **8.5×11 inch (Standard printer)**, hoặc **Letter**.
3. Toast **Label format updated** confirm ngay.

**Add package**
1. Click **Add package** (hoặc **Add your first package** nếu list empty).
2. Modal mở: chọn **Package type** — **Box**, **Envelope**, **Soft package**.
3. Nhập **Package name** (để dễ nhận diện trong dropdown), **Length / Width / Height / Weight (empty)** — weight là của hộp rỗng, không phải hàng bên trong.
4. Optional: bật **Use as default package** để auto-select trên mọi đơn mới.
5. Click **Add package** → toast **Package saved**, package mới hiện trong list.

**Edit / Set as default / Delete**
1. Trong list packages, click menu actions (•••) trên row của package.
2. Chọn **Edit** / **Set as default** / **Delete**.
3. Confirm action → toast confirm.

**3 loại package**

| Type | Dùng cho |
|---|---|
| **Box** | Hộp cứng — hay dùng nhất. Có Length × Width × Height. |
| **Envelope** | Phong bì cho document hoặc đồ mỏng. |
| **Soft package** | Túi ni-lon / poly mailer — co giãn theo nội dung. |

**Lưu ý**
- Đặt box hay dùng nhất làm default → fetch rate luôn không cần mở dropdown.
- Weight phải là **rỗng** (empty box). Item weight lấy từ Shopify product, app cộng 2 số lại để tính rate.
- Thermal label (4×6) cho máy Rollo / DYMO / Zebra. Office printer dùng 8.5×11 hoặc Letter.

---

#### C.3. API keys (Settings)

**Là gì** — Quản lý API key EasyPost (connect / swap mode / remove / hide-show).

**Vào đâu để dùng** — **Settings → API keys**.

**Để làm gì** — Sau setup ban đầu (xem A.3), tab này dùng cho:
- Swap từ Test mode sang Production khi sẵn sàng ship thật.
- Đổi key khi key cũ bị revoke ở phía EasyPost.
- Remove key (vd: ngưng dùng app).

**Connection states**

| State | Hiển thị |
|---|---|
| **Connected (Test)** | Banner xanh, key dùng được, fetch rate sample, không charge tiền. |
| **Connected (Production)** | Banner xanh, key dùng được, fetch rate thật, mua label charge ví EasyPost. |
| **Couldn't connect to EasyPost** | Banner đỏ, key invalid hoặc bị revoke. Paste lại key mới. |
| **Not connected** | Không có banner, chỉ có ô input + button **Connect**. |

Status card cũng hiện **Last verified** — lần gần nhất app re-check key với EasyPost.

**Cách hoạt động — Swap sang Production**
1. Click **Remove key** trên status card.
2. Paste **Production key** (`EZAK…`) → help text đổi thành **Detected: Production mode**.
3. Click **Connect** → banner xanh **Connected to EasyPost (Production mode)**. Label tiếp theo charge tiền thật.

**Cách hoạt động — Remove key**
1. Click **Remove key** trên status card.
2. Toast **API key removed** → tab về state **Not connected**. Orders screen sẽ refuse fetch rate cho đến khi connect lại.

**Cách hoạt động — Show / Hide key**
1. Trên ô input, click **Show** để xem key, click **Hide** để mask lại.

**Lưu ý**
- Stay ở Test mode khi đang setup hoặc train nhân viên mới. Switch sang Production chỉ khi sẵn sàng ship.
- Banner đỏ **Couldn't connect** đột ngột = key bị revoke ở EasyPost → tạo key mới và re-connect.
- App re-verify key **mỗi lần fetch rate** → biết ngay nếu có vấn đề, không phải đợi vài ngày.
