#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dữ liệu các bài học luyện gõ phím
"""

# Cấu trúc các bài học
LESSON_STRUCTURE = {
    "basic_row": {
        "name": "Hàng phím cơ sở",
        "description": "Luyện tập các phím cơ bản: asdfghjkl;",
        "difficulty": 1,
        "lessons": [
            {
                "id": "basic_1",
                "name": "Phím a và s",
                "text": "a s aa ss as sa ass saa aas ssa",
                "target_keys": ["a", "s"]
            },
            {
                "id": "basic_2", 
                "name": "Phím d và f",
                "text": "d f dd ff df fd dff fdd dfd fdf",
                "target_keys": ["d", "f"]
            },
            {
                "id": "basic_3",
                "name": "Phím g và h", 
                "text": "g h gg hh gh hg ghh hgg ghg hgh",
                "target_keys": ["g", "h"]
            },
            {
                "id": "basic_4",
                "name": "Phím j và k",
                "text": "j k jj kk jk kj jkk kjj jkj kjk",
                "target_keys": ["j", "k"]
            },
            {
                "id": "basic_5",
                "name": "Phím l và ;",
                "text": "l ; ll ;; l; ;l l;; ;ll l;l ;l;",
                "target_keys": ["l", ";"]
            },
            {
                "id": "basic_6",
                "name": "Tổng hợp hàng cơ sở",
                "text": "asd fgh jkl; asdf ghjk l; slag dash flag hall; jail; glass; dad;",
                "target_keys": ["a", "s", "d", "f", "g", "h", "j", "k", "l", ";"]
            }
        ]
    },
    
    "upper_row": {
        "name": "Hàng phím trên",
        "description": "Luyện tập các phím hàng trên: qwertyuiop",
        "difficulty": 2,
        "lessons": [
            {
                "id": "upper_1",
                "name": "Phím q và w",
                "text": "q w qq ww qw wq qww wqq qwq wqw",
                "target_keys": ["q", "w"]
            },
            {
                "id": "upper_2",
                "name": "Phím e và r",
                "text": "e r ee rr er re err ree ere rer",
                "target_keys": ["e", "r"]
            },
            {
                "id": "upper_3",
                "name": "Phím t và y",
                "text": "t y tt yy ty yt tyy ytt tyt yty",
                "target_keys": ["t", "y"]
            },
            {
                "id": "upper_4",
                "name": "Phím u và i",
                "text": "u i uu ii ui iu uii iuu uiu iui",
                "target_keys": ["u", "i"]
            },
            {
                "id": "upper_5",
                "name": "Phím o và p",
                "text": "o p oo pp op po opp poo opo pop",
                "target_keys": ["o", "p"]
            },
            {
                "id": "upper_6",
                "name": "Tổng hợp hàng trên",
                "text": "qwe rty uio p qwerty uiop queue writer type",
                "target_keys": ["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"]
            }
        ]
    },
    
    "lower_row": {
        "name": "Hàng phím dưới",
        "description": "Luyện tập các phím hàng dưới: zxcvbnm,./",
        "difficulty": 3,
        "lessons": [
            {
                "id": "lower_1",
                "name": "Phím z và x",
                "text": "z x zz xx zx xz zxx xzz zxz xzx",
                "target_keys": ["z", "x"]
            },
            {
                "id": "lower_2",
                "name": "Phím c và v",
                "text": "c v cc vv cv vc cvv vcc cvc vcv",
                "target_keys": ["c", "v"]
            },
            {
                "id": "lower_3",
                "name": "Phím b và n",
                "text": "b n bb nn bn nb bnn nbb bnb nbn",
                "target_keys": ["b", "n"]
            },
            {
                "id": "lower_4",
                "name": "Phím m và ,",
                "text": "m , mm ,, m, ,m m,, ,mm m,m ,m,",
                "target_keys": ["m", ","]
            },
            {
                "id": "lower_5",
                "name": "Phím . và /",
                "text": ". / .. // ./ /. .// /.. ./. /./",
                "target_keys": [".", "/"]
            },
            {
                "id": "lower_6",
                "name": "Tổng hợp hàng dưới",
                "text": "zxc vbn m,./ zx cv bn zxcv bnm, ./",
                "target_keys": ["z", "x", "c", "v", "b", "n", "m", ",", ".", "/"]
            }
        ]
    },
    
    "numbers": {
        "name": "Hàng số",
        "description": "Luyện tập các phím số: 1234567890",
        "difficulty": 4,
        "lessons": [
            {
                "id": "num_1",
                "name": "Số 1 và 2",
                "text": "1 2 11 22 12 21 122 211 121 212",
                "target_keys": ["1", "2"]
            },
            {
                "id": "num_2",
                "name": "Số 3 và 4",
                "text": "3 4 33 44 34 43 344 433 343 434",
                "target_keys": ["3", "4"]
            },
            {
                "id": "num_3",
                "name": "Số 5 và 6",
                "text": "5 6 55 66 56 65 566 655 565 656",
                "target_keys": ["5", "6"]
            },
            {
                "id": "num_4",
                "name": "Số 7 và 8",
                "text": "7 8 77 88 78 87 788 877 787 878",
                "target_keys": ["7", "8"]
            },
            {
                "id": "num_5",
                "name": "Số 9 và 0",
                "text": "9 0 99 00 90 09 900 099 909 090",
                "target_keys": ["9", "0"]
            },
            {
                "id": "num_6",
                "name": "Tổng hợp số",
                "text": "123 456 789 0 1234567890 phone: 0123456789",
                "target_keys": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
            }
        ]
    },
    
    "vietnamese_no_tone": {
        "name": "Luyện tập không dấu",
        "description": "Luyện tập gõ từ tiếng Việt không dấu",
        "difficulty": 5,
        "lessons": [
            {
                "id": "vn_1",
                "name": "Từ cơ bản",
                "text": "xin chao ban toi la hoc sinh toi dang hoc go phim ban co the giup toi khong",
                "target_keys": ["a", "b", "c", "d", "e", "g", "h", "i", "k", "l", "m", "n", "o", "p", "s", "t", "u", "x"]
            },
            {
                "id": "vn_2",
                "name": "Từ thường dùng",
                "text": "hom nay troi rat dep toi di hoc bang xe dap toi thich an com va uong nuoc",
                "target_keys": ["a", "b", "c", "d", "e", "g", "h", "i", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u", "v", "x", "y"]
            },
            {
                "id": "vn_3",
                "name": "Câu dài",
                "text": "viet nam la mot dat nuoc xinh dep co nhieu dan toc va van hoa phong phu",
                "target_keys": ["a", "c", "d", "e", "g", "h", "i", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u", "v", "x", "y"]
            },
            {
                "id": "vn_4",
                "name": "Đoạn văn",
                "text": "ban be la nhung nguoi quan trong trong cuoc song cua chung ta ho giup do ta trong luc kho khan va chia se niem vui cung ta",
                "target_keys": ["a", "b", "c", "d", "e", "g", "h", "i", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u", "v", "x", "y"]
            }
        ]
    },
    
    "vietnamese_with_tones": {
        "name": "Luyện tập có dấu",
        "description": "Luyện tập gõ tiếng Việt có dấu thanh và các ký tự đặc biệt",
        "difficulty": 6,
        "lessons": [
            {
                "id": "tone_1",
                "name": "Dấu sắc và huyền",
                "text": "lá là có cò vé vè dí dì múa mùa sý sỳ xác xàm tóc tòe",
                "target_keys": ["á", "à", "ó", "ò", "é", "è", "í", "ì", "ú", "ù", "ý", "ỳ"]
            },
            {
                "id": "tone_2", 
                "name": "Dấu hỏi và ngã",
                "text": "mả mã khỏ khõ vẻ vẽ thỉ thĩ mủ mũ lỷ lỹ nhảy cõng khẻ xẽm",
                "target_keys": ["ả", "ã", "ỏ", "õ", "ẻ", "ẽ", "ỉ", "ĩ", "ủ", "ũ", "ỷ", "ỹ"]
            },
            {
                "id": "tone_3",
                "name": "Dấu nặng",
                "text": "mạ lọ sẹ tịnh cụ kỵ xuạn nọc đẹp xịt bụi mạnh lạnh",
                "target_keys": ["ạ", "ọ", "ẹ", "ị", "ụ", "ỵ"]
            },
            {
                "id": "tone_4",
                "name": "Â, Ê, Ô",
                "text": "câm kêu tôi tấm bầm bếp cổng lễ rỗng cậu thệ lâm sêm nồi ấm ầm ết ôm",
                "target_keys": ["â", "ê", "ô", "ấ", "ầ", "ế", "ề", "ố", "ồ", "ẫ", "ễ", "ỗ", "ậ", "ệ", "ộ"]
            },
            {
                "id": "tone_5",
                "name": "Ă, Ư, Ơ",
                "text": "tăng hưng nơi băng đừng với cắt lằm mưng từng nở mặt bự tợp ăn ăm",
                "target_keys": ["ă", "ư", "ơ", "ắ", "ằ", "ứ", "ừ", "ớ", "ờ", "ẳ", "ữ", "ở", "ặ", "ự", "ợ"]
            },
            {
                "id": "tone_6",
                "name": "Từ có dấu cơ bản",
                "text": "mẹ bố anh chị em bạn thầy cô giáo học sinh trường lớp nhà",
                "target_keys": ["ẹ", "ố", "ị", "ạ", "ầy", "ô", "á", "ọ", "ờ", "ớ"]
            },
            {
                "id": "tone_7",
                "name": "Từ có dấu nâng cao",
                "text": "việc làm công nghệ phần mềm thiết kế kỹ thuật máy tính điện tử",
                "target_keys": ["ệ", "à", "ô", "ệ", "ầ", "ề", "ế", "ế", "ỹ", "ậ", "ế", "ử"]
            },
            {
                "id": "tone_8",
                "name": "Câu tiếng Việt có dấu",
                "text": "Xin chào bạn! Tôi là học sinh trường đại học. Hôm nay trời rất đẹp.",
                "target_keys": ["à", "ạ", "ô", "ọ", "ờ", "ạ", "ọ", "ờ", "ại", "ọ", "ô", "ờ", "ẹ"]
            },
            {
                "id": "tone_9",
                "name": "Đoạn văn có dấu",
                "text": "Việt Nam là một đất nước xinh đẹp với nhiều di tích lịch sử và văn hóa phong phú. Người dân Việt Nam rất thân thiện và hiếu khách.",
                "target_keys": ["ệ", "ậ", "ớ", "ắ", "ứ", "ẹ", "ệ", "ị", "ử", "ạ", "ó", "ú", "ệ", "ậ", "ế", "ệ", "ả"]
            },
            {
                "id": "tone_10",
                "name": "Tổng hợp tiếng Việt",
                "text": "Học tập chăm chỉ để thành công trong cuộc sống. Kỹ năng gõ phím tốt sẽ giúp ích rất nhiều cho công việc và học tập của bạn.",
                "target_keys": ["ọ", "ậ", "ă", "ỉ", "ề", "à", "ô", "ộ", "ố", "ỹ", "ă", "ộ", "í", "ế", "ạ", "ậ"]
            }
        ]
    }
}

# Văn bản cho luyện gõ nhanh
SPEED_TEXTS = [
    # Câu văn ngắn - Đời sống hàng ngày (30-50 từ)
    "Việt Nam là một đất nước xinh đẹp với bề dày lịch sử và văn hóa phong phú.",
    "Học tập là con đường dẫn đến thành công trong cuộc sống.",
    "Công nghệ thông tin đang phát triển mạnh mẽ và thay đổi thế giới.",
    "Gia đình là nơi ấm áp nhất mà mỗi người đều trân trọng.",
    "Thể thao giúp rèn luyện sức khỏe và tinh thần đồng đội.",
    "Sách là người bạn thân thiết giúp con người mở rộng tri thức và tâm hồn.",
    "Âm nhạc có sức mạnh kỳ diệu làm dịu lòng người và kết nối cảm xúc.",
    "Tình bạn chân thành là món quà vô giá trong cuộc đời mỗi con người.",
    "Thiên nhiên tươi đẹp với núi non sông nước là di sản quý báu cần bảo vệ.",
    "Mưa xuân nhẹ nhàng rơi trên những cánh hoa mai vàng rực rỡ.",
    
    # Giáo dục và tri thức
    "Giáo dục là nền tảng phát triển bền vững của đất nước và dân tộc.",
    "Khoa học và công nghệ đang thúc đẩy xã hội tiến bộ một cách nhanh chóng.",
    "Đọc sách mỗi ngày giúp phát triển tư duy và mở rộng hiểu biết về thế giới.",
    "Ngoại ngữ là chìa khóa mở ra cơ hội học tập và làm việc quốc tế.",
    "Sáng tạo và đổi mới là yếu tố quan trọng trong thời đại số hiện nay.",
    
    # Văn hóa và xã hội
    "Lễ hội truyền thống thể hiện bản sắc văn hóa đặc trưng của mỗi vùng miền.",
    "Tôn trọng và gìn giữ giá trị đạo đức tốt đẹp của tổ tiên là bổn phận.",
    "Nghệ thuật dân gian Việt Nam phong phú với ca trù, chèo, tuồng, cải lương.",
    "Ẩm thực Việt Nam đa dạng với phở, bún chả, bánh mì được thế giới yêu thích.",
    "Làng nghề truyền thống vẫn lưu giữ những bí quyết thủ công tinh xảo.",
    
    # Môi trường và thiên nhiên
    "Bảo vệ môi trường là trách nhiệm chung của mọi người dân trên trái đất.",
    "Rừng nhiệt đới là lá phổi xanh cung cấp oxy và điều hòa khí hậu.",
    "Biển xanh cát trắng Việt Nam thu hút hàng triệu du khách mỗi năm.",
    "Chim én bay về báo hiệu mùa xuân đã về trên khắp đất nước.",
    "Hoa sen thanh khiết nở giữa đầm sen là biểu tượng của tâm hồn Việt.",
    
    # Đoạn văn trung bình (dưới 250 ký tự)
    "Hà Nội ngàn năm văn hiến với những con phố cổ kính, hồ Hoàn Kiếm thơ mộng, và Văn Miếu Quốc Tử Giám lưu giữ nét đẹp truyền thống qua nhiều thế kỷ.",
    
    "Phố cổ Hội An với những ngôi nhà cổ màu vàng và chiếc đèn lồng đầy màu sắc đã trở thành di sản văn hóa thế giới, nơi giao thoa văn hóa Đông Tây.",
    
    "Vịnh Hạ Long với hàng nghìn hòn đảo đá vôi kỳ vĩ được UNESCO công nhận là di sản thiên nhiên thế giới, tạo nên cảnh quan tuyệt đẹp độc nhất vô nhị.",
    
    # Khoa học và công nghệ
    "Trí tuệ nhân tạo đang thay đổi cách chúng ta sống và làm việc, từ xe tự lái đến hệ thống chẩn đoán y tế thông minh với những ứng dụng vô cùng hữu ích.",
    
    "Internet vạn vật đang kết nối mọi thiết bị trong gia đình thông minh, từ tủ lạnh đến hệ thống an ninh, mang lại cuộc sống tiện nghi hơn.",
    
    # Đoạn văn vừa phải (dưới 250 ký tự)
    "Giáo dục Việt Nam đang đổi mới toàn diện để phát triển năng lực học sinh phù hợp thời đại, tập trung vào tư duy sáng tạo và kỹ năng hợp tác.",
    
    "Văn học Việt Nam có những tác phẩm bất hủ như Truyện Kiều của Nguyễn Du, Số đỏ của Vũ Trọng Phụng, Chí Phèo của Nam Cao thể hiện tâm hồn dân tộc.",
    
    "Kinh tế Việt Nam đổi mới từ nước nông nghiệp trở thành nền kinh tế năng động Đông Nam Á. Việc gia nhập WTO, ASEAN mở ra cơ hội hợp tác quốc tế.",
    
    # Thêm đoạn văn về du lịch và khoa học (dưới 250 ký tự)
    "Du lịch Việt Nam với Sa Pa, Đà Lạt, Nha Trang thu hút nhiều du khách quốc tế. Ngành du lịch mang lại nguồn thu quan trọng và quảng bá hình ảnh đất nước.",
    
    "Y học hiện đại kết hợp y học cổ truyền tạo ra phương pháp điều trị hiệu quả. Việt Nam với kho báu y học cổ truyền được ứng dụng trong chăm sóc sức khỏe.",
    
    "Nông nghiệp Việt Nam chuyển đổi theo hướng sản xuất hữu cơ, công nghệ cao. Gạo, cà phê, hạt tiêu Việt Nam được đánh giá cao trên thị trường quốc tế.",
]

# Văn bản cho trò chơi
GAME_TEXTS = [
    "Gõ nhanh để thắng! Tốc độ là chìa khóa thành công!",
    "Luyện tập mỗi ngày để tiến bộ! Kiên trì sẽ đạt mục tiêu!",
    "Học hỏi không bao giờ là muộn! Thành công từ nỗ lực!",
    "Mỗi ngày là cơ hội mới! Hãy tin vào bản thân!",
    "Công nghệ thay đổi thế giới! Hãy nắm bắt cơ hội!"
]

def get_lesson_by_id(lesson_id):
    """Lấy bài học theo ID"""
    for category, data in LESSON_STRUCTURE.items():
        for lesson in data["lessons"]:
            if lesson["id"] == lesson_id:
                return lesson
    return None

def get_category_by_id(category_id):
    """Lấy danh mục bài học theo ID"""
    return LESSON_STRUCTURE.get(category_id)

def get_all_categories():
    """Lấy danh sách tất cả danh mục"""
    return list(LESSON_STRUCTURE.keys())

def get_random_speed_text():
    """Lấy văn bản ngẫu nhiên cho luyện gõ nhanh"""
    import random
    return random.choice(SPEED_TEXTS)

def get_random_game_text():
    """Lấy văn bản ngẫu nhiên cho trò chơi"""
    import random
    return random.choice(GAME_TEXTS)